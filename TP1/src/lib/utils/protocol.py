from socket import *
import struct
import time
import random
from typing import Dict

from .config import Packets, Connection, Protocol
from .receiver import Receiver
from .timeout_calculator import TimeoutCalculator


class GeneralProtocol:
    def __init__(self, target_address, protocol, logger, base_timeout):
        self.target_address = target_address
        self.transfer_protocol = protocol
        self.logger = logger
        self.my_socket = socket(AF_INET, SOCK_DGRAM)
        self.pkt_number = Packets.INITIAL_PACKET
        self.socket_timeout = base_timeout
        self.base_timeout = base_timeout
        self.timeout_calculator = TimeoutCalculator(self.logger)

    def ciclo_aux(self, request, pkt_number, max_tries):
        tries = 0
        ack_received = False
        answer = None
        while not ack_received:
            t1 = time.time()
            try:
                self.my_socket.sendto(request, self.target_address)
                buffer, self.target_address = self.my_socket.recvfrom(
                    Connection.BUFFER_SIZE
                )
                answer = struct.unpack_from("!II", buffer)
                self.logger.debug(f"message received: {answer}")
                if pkt_number == answer[0]:
                    t2 = time.time()
                    self.timeout_calculator.update_timeout(
                        t2 - t1, self.my_socket
                    )
                    ack_received = True
                    self.pkt_number += 1
            except timeout as e:
                t2 = time.time()
                self.timeout_calculator.update_timeout(t2 - t1, self.my_socket)
                tries += 1
                self.logger.debug(f"{e}")
                self.logger.debug("Socket timed out")
                if tries >= max_tries:
                    self.my_socket.close()
                    raise RuntimeError(
                        "Server connection could not be established"
                    )

        return answer

    def send_2_int_message(self, message, max_tries):
        request = struct.pack("!II", message[0], message[1])
        self.ciclo_aux(request, message[0], max_tries)

    def send_array(self, message):
        message_format = f"!III{len(message[3])}s"
        request = struct.pack(
            message_format, message[0], message[1], message[2], message[3]
        )
        answer = self.ciclo_aux(
            request, message[0], Connection.MAX_TRIES_CLIENT
        )
        return answer

    def partition_file(self, file) -> Dict:
        partitions = {}
        chunk = file.read(Packets.MAX_CHUNK_LEN)
        index = self.pkt_number
        while chunk:
            partitions[index] = chunk
            index += 1
            chunk = file.read(Packets.MAX_CHUNK_LEN)
        return partitions

    def send_file_snw(self, file):
        partitions = self.partition_file(file)
        while self.pkt_number in partitions:
            part_to_send = partitions.get(self.pkt_number)
            message = (
                self.pkt_number,
                Packets.DATA,
                len(part_to_send),
                part_to_send,
            )
            self.logger.debug(f"sending fragment: {message[0]}")
            self.send_array(message)
        message = (
            self.pkt_number,
            Packets.DATA,
            Packets.END_OF_FILE,
            "".encode(),
        )
        self.send_array(message)

    def send_file_tcp(self, file):
        partitions = self.partition_file(file)
        parts_not_send = partitions.copy()
        receiver = Receiver(self.my_socket, partitions, self.logger)
        receiver.start()
        times_copied = 0
        while len(partitions) != 0:
            times_copied += 1
            self.logger.info(
                f"This is my #{times_copied} time transfering the file"
            )
            for key, value in parts_not_send.items():
                if self.pkt_number < key:
                    self.pkt_number = key
                message = (
                    key,
                    Packets.DATA,
                    len(value),
                    value,
                )
                self.logger.debug(f"sending packet {message[0]}")
                message_format = f"!III{len(message[3])}s"
                request = struct.pack(
                    message_format,
                    message[0],
                    message[1],
                    message[2],
                    message[3],
                )
                self.my_socket.sendto(request, self.target_address)
                if random.random() < Connection.CHANCE_OF_SLEEPING:
                    time.sleep(
                        0.001
                    )  # this is for the receiver to catch up with ack
            time.sleep(Connection.CLIENT_LISTEN_TIMEOUT)
            parts_not_send = partitions.copy()
        receiver.join()
        self.pkt_number += 1
        message = (
            self.pkt_number,
            Packets.DATA,
            Packets.END_OF_FILE,
            "".encode(),
        )
        self.send_array(message)

    def recv_buffer(self):
        received_message = False
        tries = 0
        buffer = []
        while not received_message:
            try:
                buffer, self.target_address = self.my_socket.recvfrom(
                    Connection.BUFFER_SIZE
                )
                received_message = True
            except timeout:
                tries += 1
                if tries >= Connection.MAX_TRIES_SERVER:
                    raise RuntimeError("Client left the channel")
        return buffer

    def save_file(self, file_buffer, first_pkt_number, file):
        index = first_pkt_number
        self.logger.debug("Remaking file")
        while index in file_buffer:
            file.write(file_buffer.get(index))
            index += 1
        self.logger.debug("File was remade")
        return True


class ClientProtocol(GeneralProtocol):
    def __init__(self, server_address, protocol, logger):
        GeneralProtocol.__init__(
            self, server_address, protocol, logger, Connection.MAX_TRIES_CLIENT
        )
        self.my_socket.settimeout(Connection.CLIENT_LISTEN_TIMEOUT)
        self.logger = logger

    def upload_file(self, file_name, file):
        self.my_socket.settimeout(Connection.CLIENT_CHECK_SERVER_TIMEOUT)
        self.check_server()
        self.my_socket.settimeout(Connection.CLIENT_LISTEN_TIMEOUT)
        self.request_upload(file_name)
        if self.transfer_protocol == Protocol.STOP_AND_WAIT:
            self.send_file_snw(file)
        else:
            self.send_file_tcp(file)

    def download_file(self, file_name, file):
        self.my_socket.settimeout(Connection.CLIENT_CHECK_SERVER_TIMEOUT)
        self.check_server()
        self.my_socket.settimeout(Connection.CLIENT_LISTEN_TIMEOUT)
        buffer = self.request_download(file_name)
        self.receive_file(buffer, file)

    def check_server(self):
        message = (self.pkt_number, Packets.OK)
        self.logger.debug(f"message sent: {message}")
        self.send_2_int_message(message, Connection.CLIENT_MAX_TRIES_CHECKS)

    def request_upload(self, file_name):
        name = file_name.encode("utf-8")
        self.logger.debug(f"name is {name} and len is {len(name)}")
        message = (self.pkt_number, Packets.UPLOAD_REQUEST, len(name), name)
        answer = self.send_array(message)
        if answer[1] != Packets.OK:
            raise RuntimeError("Server denied request for upload")

    def request_download(self, file_name):
        name = file_name.encode("utf-8")
        self.logger.debug(f"name is {name} and len is {len(name)}")
        message = (self.pkt_number, Packets.DOWNLOAD_REQUEST, len(name), name)
        request = struct.pack(
            f"!III{len(name)}s", message[0], message[1], message[2], name
        )
        tries = 0
        ack_received = False
        answer = None
        while not ack_received:
            try:
                self.my_socket.sendto(request, self.target_address)
                buffer, self.target_address = self.my_socket.recvfrom(
                    Connection.BUFFER_SIZE
                )
                if len(buffer) < Packets.OFFSET_FOR_BYTES:
                    raise RuntimeError("File doesn't exist on the server")
                self.logger.debug("Client received first file fragment")
                return buffer
            except timeout:
                tries += 1
        if answer[1] != Packets.OK:
            raise RuntimeError("Server denied request for upload")

    def receive_file(self, buffer, file):
        file_buffer = {}
        first_pkt_number = self.pkt_number + 1
        file_received = False
        while not file_received:
            codes = struct.unpack_from("!III", buffer)
            if codes[1] == Packets.DATA:
                if codes[2] != Packets.END_OF_FILE:
                    byte_stream = struct.unpack_from(
                        f"{codes[2]}s", buffer, Packets.OFFSET_FOR_BYTES
                    )
                    self.logger.debug(f"Received packet number {codes[0]}")
                    file_buffer[codes[0]] = byte_stream[0]
                    message = struct.pack("!II", codes[0], Packets.OK)
                    self.my_socket.sendto(message, self.target_address)
                else:
                    file_received = True
            else:
                self.logger.debug(
                    "Client sent something it shouldn't have sent"
                )
                self.my_socket.close()
                return False
            buffer = self.recv_buffer()
        return self.save_file(file_buffer, first_pkt_number, file)


class ServerProtocol(GeneralProtocol):
    def __init__(self, server_address, logger, client_address, protocol):
        GeneralProtocol.__init__(
            self,
            client_address,
            protocol,
            logger,
            Connection.SERVER_LISTEN_TIMEOUT,
        )
        self.my_socket = socket(AF_INET, SOCK_DGRAM)
        self.my_socket.bind(server_address)
        self.logger = logger
        self.my_socket.settimeout(Connection.SERVER_LISTEN_TIMEOUT)
        self.pkt_number = Packets.INITIAL_PACKET
        self.target_address = client_address

    def send_message(self, buffer):
        self.my_socket.sendto(buffer, self.target_address)

    def recv_request(self):
        tries = 0
        message_received = False
        message = []
        while not message_received:
            try:
                request, client_address = self.my_socket.recvfrom(
                    Connection.BUFFER_SIZE
                )
                recv_tuple = struct.unpack_from("!III", request)
                buffer = struct.unpack_from(
                    f"!{recv_tuple[2]}s", request, Packets.OFFSET_FOR_BYTES
                )
                message = (
                    recv_tuple[0],
                    recv_tuple[1],
                    buffer[0].decode("utf-8"),
                )
                self.logger.debug(f"request: {request}, message: {message}")
                message_received = True
                self.pkt_number = recv_tuple[0]
                return message
            except timeout:
                tries += 1
                if tries >= Connection.MAX_TRIES_SERVER:
                    raise RuntimeError("Client left the channel")

    def send_response(self, response):
        buffer = struct.pack("!II", response[0], response[1])
        self.my_socket.sendto(buffer, self.target_address)

    def send_and_wait_ack(self, message):
        try:
            self.pkt_number += 1
            self.send_2_int_message(message, Connection.MAX_TRIES_SERVER)
        except ConnectionResetError as e:
            self.logger.debug(f"{e}")

    def receive_file(self, file):
        file_buffer = {}
        first_pkt_number = self.pkt_number + 1
        file_received = False
        while not file_received:
            buffer = self.recv_buffer()
            codes = struct.unpack_from("!III", buffer)
            if (
                codes[1] == Packets.UPLOAD_REQUEST
                and codes[1] < first_pkt_number
            ):
                self.send_response((codes[0], Packets.OK))
            else:
                if codes[1] == Packets.DATA:
                    self.pkt_number = codes[0]
                    if codes[2] != 0:
                        byte_stream = struct.unpack_from(
                            f"{codes[2]}s", buffer, Packets.OFFSET_FOR_BYTES
                        )
                        self.logger.debug(f"Received packet number {codes[0]}")
                        file_buffer[codes[0]] = byte_stream[0]
                        message = struct.pack("!II", codes[0], Packets.OK)
                        self.my_socket.sendto(message, self.target_address)
                    else:
                        file_received = True
                else:
                    self.logger.debug(
                        "Client sent something it shouldn't have sent"
                    )
                    self.my_socket.close()
                    return False
        return self.save_file(file_buffer, first_pkt_number, file)

    def confirm_file(self):
        while True:
            self.send_response((self.pkt_number, Packets.OK))
            self.recv_buffer()

    def send_file(self, file):
        self.logger.debug("Server starts to send file")
        self.pkt_number += 1
        if self.transfer_protocol == Protocol.STOP_AND_WAIT:
            self.send_file_snw(file)
        else:
            self.send_file_tcp(file)
