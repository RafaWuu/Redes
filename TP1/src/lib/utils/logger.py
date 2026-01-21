import logging

DEFAULT_LEVEL = logging.INFO


def get_logger(process="SERVER", quiet=True, verbose=False) -> logging.Logger:
    logging_level = DEFAULT_LEVEL
    logger = logging.getLogger(process)

    if quiet:
        logging_level = logging.INFO
    elif verbose:
        logging_level = logging.DEBUG

    logger.setLevel(logging_level)

    ch = logging.StreamHandler()
    ch.setFormatter(CustomFormatter())

    logger.addHandler(ch)
    return logger


class CustomFormatter(logging.Formatter):

    grey = "\x1b[38;20m"
    light_grey = "\x1b[37;20m"
    yellow = "\x1b[33;20m"
    light_blue = "\x1b[36;20m"
    green = "\x1b[32;20m"
    blue = "\x1b[34;20m"
    red = "\x1b[31;20m"
    bold_red = "\x1b[31;1m"
    reset = "\x1b[0m"

    format_source = "%(threadName)-10s | "
    message = "%(message)s "
    file_line_format = (
        "(" + light_blue + "%(filename)s:%(lineno)d" + reset + ")"
    )

    FORMATS = {
        logging.DEBUG: blue
        + format_source
        + reset
        + message
        + file_line_format,
        logging.INFO: green + format_source + reset + message,
        logging.WARNING: yellow
        + format_source
        + reset
        + message
        + file_line_format,
        logging.ERROR: red
        + format_source
        + reset
        + message
        + file_line_format,
        logging.CRITICAL: bold_red
        + format_source
        + reset
        + message
        + file_line_format,
    }

    def format(self, record):
        log_fmt = self.FORMATS.get(record.levelno)
        formatter = logging.Formatter(log_fmt)
        return formatter.format(record)
