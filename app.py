from flask import Flask, render_template, request

app = Flask(__name__)

def solve_gauss(matrix):
    size = 4
    steps = []
    solution_text = []

    A = [row[:] for row in matrix]

    steps.append([row[:] for row in A])
    solution_text.append("Initial Augmented Matrix")

    for i in range(size):

        pivot = A[i][i]
        if pivot == 0:
            return None, None, "Division by zero"

        for j in range(size + 1):
            A[i][j] /= pivot

        steps.append([row[:] for row in A])
        solution_text.append(f"R{i+1} / {pivot:.2f}")

        for j in range(size):
            if i != j:
                factor = A[j][i]
                for k in range(size + 1):
                    A[j][k] -= factor * A[i][k]

                steps.append([row[:] for row in A])
                solution_text.append(f"R{j+1} - ({factor:.2f})R{i+1}")

    result = [A[i][-1] for i in range(size)]
    return result, steps, solution_text, None


@app.route("/", methods=["GET", "POST"])
def index():

    result = None
    steps = []
    solution_text = []
    error = None

    if request.method == "POST":

        try:
            size = 4
            matrix = []

            for i in range(size):
                row = []
                for j in range(size + 1):
                    row.append(float(request.form[f"cell{i}{j}"]))
                matrix.append(row)

            result, steps, solution_text, error = solve_gauss(matrix)

        except Exception as e:
            error = str(e)

    return render_template(
        "index.html",
        result=result,
        steps=steps,
        solution_text=solution_text,
        error=error
    )