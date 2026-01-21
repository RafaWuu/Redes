import os
import sys

# Assuming the other utility functions are defined in these modules
from server_utils import start_server, stop_server
from client_utils import start_clients, Colors
from storage_utils import clean_storage, create_random_files


PORT = 8080
STOP_AND_WAIT = "STOP AND WAIT"
TCP_SACK = "TCP SACK"

SERVER_STORAGE = "storage/server"
CLIENT_STORAGE = "storage/client"


def create_directory(directory):
    os.makedirs(directory, exist_ok=True)
    os.chmod(directory, 0o777)


def run_protocol(protocol, description):
    print(
        f"\n----------{Colors.BOLD_BLUE}Testing {description} protocol{Colors.NO_COLOR}----------\n"
    )

    # Start the server with the specific protocol
    server_process = start_server(protocol)

    # Start the clients using the specific protocol
    start_clients(protocol)

    # Ensure the server is stopped
    stop_server(server_process)
    print(
        f"----------{Colors.BOLD_BLUE}{description} protocol tests completed{Colors.NO_COLOR}----------\n"
    )


def main(protocol):
    create_directory(SERVER_STORAGE)
    create_directory(CLIENT_STORAGE)

    clean_storage(SERVER_STORAGE)
    clean_storage(CLIENT_STORAGE)

    create_random_files(SERVER_STORAGE)

    if protocol == "snw":
        run_protocol("snw", STOP_AND_WAIT)
    elif protocol == "tcp":
        run_protocol("tcp", TCP_SACK)
    else:
        run_protocol("snw", STOP_AND_WAIT)
        run_protocol("tcp", TCP_SACK)


if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(f"Usage: {sys.argv[0]} <protocol>")
        sys.exit(1)

    protocol = sys.argv[1]
    main(protocol)
