from argparse import ArgumentParser, Namespace

from lib.utils.config import DefaultArguments, Protocol, Process


def parse_arguments(process) -> Namespace:
    parser = ArgumentParser(
        prog=process,
        description=f"{process.upper()} process for file transfer.",
    )

    group = parser.add_mutually_exclusive_group()
    group.add_argument(
        "-v",
        "--verbose",
        help="increase output verbosity",
        action="store_true",
    )
    group.add_argument(
        "-q", "--quiet", help="decrease output verbosity", action="store_true"
    )
    group.add_argument(
        "-t", "--test", help="no logger output", action="store_true"
    )

    if process == Process.SERVER:
        parser.add_argument(
            "-H",
            "--host",
            type=str,
            help="service IP address",
            metavar="ADDR",
            default=DefaultArguments.SERVER_HOST,
        )
        parser.add_argument(
            "-p",
            "--port",
            type=int,
            help="service port",
            default=DefaultArguments.SERVER_PORT,
        )
        parser.add_argument(
            "-s",
            "--storage",
            type=str,
            metavar="DIR_PATH",
            help="storage dir path.",
            default=DefaultArguments.SERVER_STORAGE,
        )
    else:
        parser.add_argument(
            "-H",
            "--host",
            metavar="ADDR",
            help="server IP address",
            default=DefaultArguments.SERVER_HOST,
        )
        parser.add_argument(
            "-p",
            "--port",
            type=int,
            help="server port",
            default=DefaultArguments.SERVER_PORT,
        )
        if process == Process.DOWNLOAD:
            parser.add_argument(
                "-d",
                "--dst",
                type=str,
                metavar="FILEPATH",
                help="destination file path",
            )
            parser.add_argument(
                "-n", "--name", type=str, metavar="FILENAME", help="file name"
            )
        elif process == Process.UPLOAD:
            parser.add_argument(
                "-s",
                "--src",
                type=str,
                metavar="FILEPATH",
                help="source file path",
            )
            parser.add_argument(
                "-n", "--name", type=str, metavar="FILENAME", help="file name"
            )

    parser.add_argument(
        "-P",
        "--protocol",
        choices=[Protocol.STOP_AND_WAIT, Protocol.TCP_SACK],
        default=DefaultArguments.PROTOCOL,
        help="Protocol Selection: STOP_AND_WAIT (snw) or TCP_SACK (sack)",
    )
    args = parser.parse_args()
    return args
