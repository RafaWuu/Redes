import threading
from pathlib import Path
from socket import socket, AF_INET, SOCK_DGRAM

from .utils.config import Packets
from .utils.protocol import ServerProtocol


class Client(threading.Thread):
    def __init__(
        self, message, host, client_address, logger, protocol, directory
    ):
        super().__init__()
        self.message = message
        self.logger = logger
        self.directory = Path(directory).resolve()
        server_address = (host, 0)
        self.protocol = ServerProtocol(
            server_address, self.logger, client_address, protocol
        )
        self.logger.debug("cliente construido")

    def run(self):
        try:
            self.protocol.send_message(self.message)
            request = self.protocol.recv_request()
            self.process_request(request)
        except RuntimeError as e:
            self.logger.debug(f"{e} or client left the channel")
        self.logger.debug("thread terminado")

    def process_request(self, request):
        self.logger.debug(f"{request}")
        response = (request[0], Packets.DENIED_REQUEST)
        match request[1]:
            case Packets.UPLOAD_REQUEST:
                path = self.directory / request[2]
                if not Path(path).is_file():
                    file = open(f"{path}", "wb")
                    response = (request[0], Packets.OK)
                    self.protocol.send_response(response)
                    result = self.protocol.receive_file(file)
                    file.close()
                    self.protocol.confirm_file()
                    if not result:
                        path.unlink(True)
                else:
                    self.logger.warning(
                        f"Client tried to upload file {request[2]} that already exists"
                    )
                    self.protocol.send_and_wait_ack(response)
            case Packets.DOWNLOAD_REQUEST:
                path = self.directory / request[2]
                try:
                    file = open(f"{path}", "rb")
                    self.protocol.send_file(file)
                    file.close()
                except FileNotFoundError:
                    self.protocol.send_and_wait_ack(response)
                except ConnectionResetError:
                    self.logger.debug("Client left the channel")
            case _:
                self.logger.debug("Client sent unknown request")
                response = (request[0], Packets.BAD_REQUEST)
                self.protocol.send_and_wait_ack(response)
