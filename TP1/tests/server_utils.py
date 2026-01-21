import subprocess
import os
import signal
import time


SERVER_HOST = "localhost"
SERVER_PORT = "8080"
SERVER_STORAGE = "storage/server"


def start_server(protocol) -> subprocess.Popen:
    print(
        f"Starting server with protocol {protocol} on {SERVER_HOST}:{SERVER_PORT}..."
    )
    try:
        server_process = subprocess.Popen(
            [
                "python3",
                "src/start-server.py",
                "-H",
                SERVER_HOST,
                "-p",
                str(SERVER_PORT),
                "-s",
                SERVER_STORAGE,
                "-P",
                protocol,
                "-q",
            ],
            stdout=subprocess.DEVNULL,
            stderr=subprocess.DEVNULL,
        )
        time.sleep(2)  # Give some time for the server to start
        print("Server started successfully.")
        return server_process
    except Exception as e:
        print(f"Error starting server: {e}")
        return None


def stop_server(server_process):
    if server_process:
        print("Stopping server...")
        try:
            server_process.terminate()
            server_process.wait()
            print("Server stopped successfully.")
        except Exception as e:
            print(f"Error stopping server: {e}")
    else:
        print("No server process found to stop.")


if __name__ == "__main__":
    server_proc = start_server("snw")
    time.sleep(10)
    stop_server(server_proc)
