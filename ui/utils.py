from pathlib import Path


DATA_FOLDER = Path("data")


def save_uploaded_files(uploaded_files):

    DATA_FOLDER.mkdir(exist_ok=True)

    saved_files = []

    for uploaded_file in uploaded_files:

        file_path = DATA_FOLDER / uploaded_file.name

        with open(file_path, "wb") as f:
            f.write(uploaded_file.getbuffer())

        saved_files.append(file_path)

    return saved_files