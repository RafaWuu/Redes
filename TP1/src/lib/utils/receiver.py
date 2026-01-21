import threading
import struct
from socket import socket, AF_INET, SOCK_DGRAM
from _socket import timeout
from .config import Connection


class Receiver(threading.Thread):
    def __init__(self, receiver_socket, partitions, logger):
        super().__init__()
        self.receiver_socket = receiver_socket
        self.partitions = partitions
        self.logger = logger

    def run(self):
        finished = False
        while len(self.partitions) > 0 and not finished:
            attempt = 0
            try:
                buffer, server_address = self.receiver_socket.recvfrom(
                    Connection.BUFFER_SIZE
                )
                answer = struct.unpack_from("!II", buffer)
                self.logger.debug(f"message received: {answer}")
                if answer[0] in self.partitions:
                    self.partitions.pop(answer[0])
            except timeout:
                attempt += 1
                if attempt > Connection.MAX_TRIES_CLIENT:
                    finished = True
