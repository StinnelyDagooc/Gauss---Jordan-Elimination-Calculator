from flask import Flask, render_template, request
import numpy as np

app = Flask(__name__)

@app.route('/', methods=['GET', 'POST'])
def index():

    size = 4
    result = None
    steps = []
    solution_text = []
    error = None

    if request.method == 'POST':

        try:
            matrix = []

            for i in range(size):
                row = []

                for j in range(size + 1):
                    value = float(request.form[f'cell{i}{j}'])
                    row.append(value)

                matrix.append(row)

            A = np.array(matrix, dtype=float)

            steps.append(A.copy())
            solution_text.append("Initial Augmented Matrix")

            for i in range(size):

                pivot = A[i][i]

                if pivot == 0:
                    error = "Error: Division by zero detected."
                    break

                A[i] = A[i] / pivot

                steps.append(A.copy())
                solution_text.append(f"R{i+1} = R{i+1} / {pivot:.2f}")

                for j in range(size):

                    if i != j:
                        factor = A[j][i]
                        A[j] = A[j] - factor * A[i]

                        steps.append(A.copy())
                        solution_text.append(
                            f"R{j+1} = R{j+1} - ({factor:.2f})R{i+1}"
                        )

            result = A[:, -1]

        except Exception as e:
            error = str(e)

    return render_template(
        'index.html',
        result=result,
        steps=steps,
        solution_text=solution_text,
        error=error
    )