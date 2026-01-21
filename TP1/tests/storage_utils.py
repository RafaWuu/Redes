import os

KEEP = ".gitkeep"


def create_directory(directory):
    os.makedirs(directory, exist_ok=True)
    os.chmod(directory, 0o777)


def clean_storage(directory):
    if not os.path.isdir(directory):
        raise ValueError(f"{directory} is not a valid directory")

    for filename in os.listdir(directory):
        file_path = os.path.join(directory, filename)
        try:
            if os.path.isfile(file_path) and filename != KEEP:
                os.remove(file_path)
        except Exception as e:
            print(f"Error removing file {file_path}: {e}")


def create_random_files(directory, file_sizes=None):
    if file_sizes is None:
        file_sizes = {
            "1KB": 1024,
            "1MB": 1024 * 1024,
            "10MB": 10 * 1024 * 1024,
            "50MB": 50 * 1024 * 1024,
            "100MB": 100 * 1024 * 1024,
        }

    for name, size in file_sizes.items():
        file_path = os.path.join(directory, f"test_{name}")
        with open(file_path, "wb") as f:
            # Write random bytes to the file
            f.write(os.urandom(size))
        print(f"- {name} file created at {file_path}.")


def get_sorted_files_by_size(directory):
    files_with_size = [
        (filename, os.path.getsize(os.path.join(directory, filename)))
        for filename in os.listdir(directory)
        if filename != KEEP
    ]
    sorted_files = sorted(files_with_size, key=lambda x: x[1])
    return [filename for filename, size in sorted_files]


if __name__ == "__main__":
    create_directory("example_storage")
    clean_storage("example_storage")
    create_random_files("example_storage")
