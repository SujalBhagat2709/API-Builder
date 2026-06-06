from schema_reader import get_schema

def generate_api(file_path):

    columns = get_schema(
        file_path
    )

    code = """
from flask import Flask

app = Flask(__name__)

@app.route("/")
def home():

    return {
        "columns": %s
    }

if __name__ == "__main__":

    app.run(debug=True)
""" % columns

    with open(
        "generated_api.py",
        "w"
    ) as file:

        file.write(code)

    return "generated_api.py"


if __name__ == "__main__":

    file_path = input(
        "Enter CSV File Path: "
    )

    output = generate_api(
        file_path
    )

    print(
        f"\nGenerated: {output}"
    )
