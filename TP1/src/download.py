from lib.utils.cli import parse_arguments
from lib.utils.config import Process
from lib.utils.logger import get_logger
from lib.utils.protocol import ClientProtocol


def main():
    args = parse_arguments(Process.DOWNLOAD)
    logger = get_logger(
        Process.DOWNLOAD, verbose=args.verbose, quiet=args.quiet
    )
    logger.info(f"Starting DOWNLOAD client on {args.port}")
    try:
        file = open(args.dst + "/" + args.name, "wb")
        server_address = (args.host, args.port)
        protocol = ClientProtocol(server_address, args.protocol, logger)
        protocol.download_file(args.name, file)
        logger.info("File was downloaded successfully")
    except FileNotFoundError:
        logger.warning("Server does not have file")
    except RuntimeError as e:
        logger.warning(e)


if __name__ == "__main__":
    main()
