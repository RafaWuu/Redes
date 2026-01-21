from enum import Enum


class Constant(Enum):
    def __get__(self, instance, owner):
        return self.value


class Protocol(Constant):
    STOP_AND_WAIT: str = "snw"
    TCP_SACK: str = "tcp"


class DefaultArguments(Constant):
    SERVER_HOST: str = "localhost"
    SERVER_PORT: int = 8000
    SERVER_STORAGE: str = "storage/server"
    CLIENT_DEST_PATH: str = "storage/client"
    CLIENT_SRC_PATH: str = "storage/client"
    PROTOCOL: str = Protocol.STOP_AND_WAIT


class Connection(Constant):
    CLIENT_CHECK_SERVER_TIMEOUT: float = 5
    CLIENT_LISTEN_TIMEOUT: float = 0.05
    SERVER_LISTEN_TIMEOUT: float = 0.05
    BUFFER_SIZE: int = 4096
    CLIENT_MAX_TRIES_CHECKS: int = 12
    MAX_TRIES_CLIENT: int = 500
    MAX_TRIES_SERVER: int = 500
    MIN_TIME_OUT: float = 0.001
    MAX_TIME_OUT: float = 0.05
    CHANCE_OF_SLEEPING: float = 0.1


class Process(Constant):
    SERVER: str = "server"
    DOWNLOAD: str = "download"
    UPLOAD: str = "upload"


class Packets(Constant):
    OK: int = 1
    UPLOAD_REQUEST: int = 2
    DOWNLOAD_REQUEST: int = 4
    MAX_FILE_NAME_LEN: int = 100
    MAX_CHUNK_LEN: int = 1024
    DATA: int = 3
    OFFSET_FOR_BYTES: int = 12
    DENIED_REQUEST: int = 0
    INITIAL_PACKET: int = 1
    BAD_REQUEST: int = 400
    END_OF_FILE: int = 0


class Statistics:
    MIN_AMOUNT_OF_MEASUREMENTS: int = 50
    AMOUNT_OF_STD_DEV: int = 4
    NEW_MEASURE_WEIGHT: float = 0.125
    NEW_STD_DEV_WEIGHT: float = 0.25
