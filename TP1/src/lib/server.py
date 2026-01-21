import threading
from socket import socket, AF_INET, SOCK_DGRAM
from _socket import timeout

from .utils.config import Connection
from .client import Client
from threading import Thread


class Server(threading.Thread):
    def __init__(self, host, port, directory, logger, protocol):
        super().__init__()
        self.address = (host, port)
        self.protocol = protocol
        self.server_socket = socket(AF_INET, SOCK_DGRAM)
        self.directory = directory
        self.logger = logger
        self.clients = []
        self.alive = True
        self.server_socket.settimeout(Connection.CLIENT_LISTEN_TIMEOUT)
        logger.info(f"server is online at {self.address}")

    def run(self):
        self.server_socket.bind(self.address)

        while self.alive:
            try:
                message, client_address = self.server_socket.recvfrom(
                    Connection.BUFFER_SIZE
                )
                print(message)
                self.logger.debug("a new client arrived")
                self.handle_new_connection(message, client_address)
                self.check_alive_clients()

            except timeout:
                continue
            except Exception as e:
                if self.alive:
                    self.logger.error(f"error while server listening: {e}")
                break
        self.join_clients()

    def close(self):
        self.alive = False
        if self.server_socket:
            try:
                self.server_socket.close()
                self.logger.debug("closed server socket correctly")
            except Exception as e:
                self.logger.error(f"error closing socket: {e}")

    def handle_new_connection(self, message, client_address):
        client = Client(
            message,
            self.address[0],
            client_address,
            self.logger,
            self.protocol,
            self.directory,
        )
        client.start()
        self.clients.append(client)

    def check_alive_clients(self):
        alive_clients = []
        for client in self.clients:
            if client.is_alive():
                alive_clients.append(client)
            else:
                client.join()
        self.clients = alive_clients

    def join_clients(self):
        for client in self.clients:
            # we may need a client stop depending on we want the clients to finish what they're doing or not
            client.join()
