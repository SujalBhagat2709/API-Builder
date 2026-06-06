import pandas as pd

def get_schema(file_path):

    data = pd.read_csv(file_path)

    return list(data.columns)


if __name__ == "__main__":

    file_path = input(
        "Enter CSV File Path: "
    )

    columns = get_schema(
        file_path
    )

    print(
        "\nDetected Columns:"
    )

    for column in columns:

        print(
            f"- {column}"
        )
