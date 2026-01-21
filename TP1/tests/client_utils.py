import subprocess
import os
import filecmp

from storage_utils import clean_storage, get_sorted_files_by_size


# Server configurations
SERVER_HOST = "localhost"
SERVER_PORT = "8080"
SERVER_STORAGE = "storage/server"
PROTOCOL = "$1"

# Client configurations
CLIENT_STORAGE = "storage/client"


class Colors:
    BOLD_BLUE = "\033[1;94m"
    NO_COLOR = "\033[0m"
    GREEN = "\033[0;32m"
    RED = "\033[0;31m"


def printc(color, msg):
    print(f"{color}{msg}{Colors.NO_COLOR}")


def download_file(filename, protocol):
    print(f"\nDownloading {filename} using {protocol} protocol...")
    try:
        subprocess.run(
            [
                "python3",
                "src/download.py",
                "-H",
                SERVER_HOST,
                "-p",
                str(SERVER_PORT),
                "-d",
                CLIENT_STORAGE,
                "-n",
                filename,
                "-P",
                protocol,
                "-q",
            ],
            check=True,
        )
        printc(Colors.GREEN, f"Download of {filename} completed.")
    except subprocess.CalledProcessError as e:
        printc(Colors.RED, f"Error during download of {filename}: {e}")


def upload_file(filename, protocol):
    print(f"\nUploading {filename} using {protocol} protocol...")
    try:
        subprocess.run(
            [
                "python3",
                "src/upload.py",
                "-H",
                SERVER_HOST,
                "-p",
                str(SERVER_PORT),
                "-s",
                CLIENT_STORAGE,
                "-n",
                filename,
                "-P",
                protocol,
                "-q",
            ],
            check=True,
        )
        printc(Colors.GREEN, f"Upload of {filename} completed.")
    except subprocess.CalledProcessError as e:
        printc(Colors.RED, f"Error during upload of {filename}: {e}")


def start_clients(protocol):

    for filename in get_sorted_files_by_size(SERVER_STORAGE):
        server_file_path = os.path.join(SERVER_STORAGE, filename)
        client_file_path = os.path.join(CLIENT_STORAGE, filename)

        download_file(filename, protocol)
        if not compare_files(server_file_path, client_file_path):
            printc(
                Colors.RED,
                f"Error: {filename} download failed integrity check.",
            )
        else:
            printc(
                Colors.GREEN, f"{filename} download passed integrity check."
            )

    print("\ncleaning server storage...")
    clean_storage(SERVER_STORAGE)

    for filename in get_sorted_files_by_size(CLIENT_STORAGE):
        client_file_path = os.path.join(CLIENT_STORAGE, filename)
        server_file_path = os.path.join(SERVER_STORAGE, filename)

        upload_file(filename, protocol)

        if not compare_files(client_file_path, server_file_path):
            printc(
                Colors.RED, f"Error: {filename} upload failed integrity check."
            )
        else:
            printc(Colors.GREEN, f"{filename} upload passed integrity check.")

    print("\ncleaning storages...")
    clean_storage(CLIENT_STORAGE)
    clean_storage(SERVER_STORAGE)


def compare_files(file1, file2):
    return filecmp.cmp(file1, file2, shallow=False)


if __name__ == "__main__":
    start_clients("snw")
