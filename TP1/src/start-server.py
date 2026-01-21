import signal
import sys

from lib.server import Server
from lib.utils.cli import parse_arguments
from lib.utils.config import Process
from lib.utils.logger import get_logger


def signal_handler(sig, frame, server):
    shutdown(server)
    sys.exit(0)


def shutdown(server):
    server.close()
    server.join()


def main():
    args = parse_arguments(Process.SERVER)
    logger = get_logger(Process.SERVER, verbose=args.verbose, quiet=args.quiet)
    server = Server(args.host, args.port, args.storage, logger, args.protocol)
    server.start()
    signal.signal(
        signal.SIGINT, lambda sig, frame: signal_handler(sig, frame, server)
    )
    while input() != "q":
        continue
    shutdown(server)


if __name__ == "__main__":
    main()
