from lib.utils.cli import parse_arguments
from lib.utils.config import Process
from lib.utils.logger import get_logger
from lib.utils.protocol import ClientProtocol


def main():
    args = parse_arguments(Process.UPLOAD)
    logger = get_logger(Process.UPLOAD, verbose=args.verbose, quiet=args.quiet)
    logger.info(f"Starting UPLOAD client on {args.port}")
    try:
        file = open(args.src + "/" + args.name, "rb")
        server_address = (args.host, args.port)
        protocol = ClientProtocol(server_address, args.protocol, logger)
        protocol.upload_file(args.name, file)
        logger.info("File was uploaded successfully")
    except FileNotFoundError as e:
        logger.debug(f"{e}")
        logger.warning("file could not be found")
    except RuntimeError as e:
        logger.warning(e)


if __name__ == "__main__":
    main()
