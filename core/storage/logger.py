import logging
import sys
from pathlib import Path
from logging.handlers import RotatingFileHandler


LOG_DIR = Path("logs")
LOG_DIR.mkdir(exist_ok=True)


LOG_FILE = LOG_DIR / "transferer.log"
ERROR_FILE = LOG_DIR / "errors.log"


FORMAT = "%(asctime)s | %(levelname)s | %(message)s"


formatter = logging.Formatter(
    FORMAT,
    "%Y-%m-%d %H:%M:%S"
)


logger = logging.getLogger(
    "TelegramTransferer"
)

logger.setLevel(
    logging.DEBUG
)


if not logger.handlers:

    console = logging.StreamHandler(
        sys.stdout
    )

    console.setLevel(
        logging.INFO
    )

    console.setFormatter(
        formatter
    )


    file_handler = RotatingFileHandler(
        LOG_FILE,
        maxBytes=5 * 1024 * 1024,
        backupCount=3,
        encoding="utf-8"
    )

    file_handler.setLevel(
        logging.DEBUG
    )

    file_handler.setFormatter(
        formatter
    )


    error_handler = RotatingFileHandler(
        ERROR_FILE,
        maxBytes=5 * 1024 * 1024,
        backupCount=3,
        encoding="utf-8"
    )

    error_handler.setLevel(
        logging.ERROR
    )

    error_handler.setFormatter(
        formatter
    )


    logger.addHandler(
        console
    )

    logger.addHandler(
        file_handler
    )

    logger.addHandler(
        error_handler
    )


def write_log(message, level="INFO"):

    if level == "DEBUG":
        logger.debug(message)

    elif level == "WARNING":
        logger.warning(message)

    elif level == "ERROR":
        logger.error(message)

    else:
        logger.info(message)



def log_exception(error):

    logger.exception(
        error
    )


def get_logs(lines=100):
    try:
        if not LOG_FILE.exists():
            return []

        with open(
            LOG_FILE,
            "r",
            encoding="utf-8",
            errors="ignore"
        ) as f:
            data = f.readlines()

        return data[-lines:]

    except Exception:
        return []


def clear_logs():
    try:
        if LOG_FILE.exists():
            LOG_FILE.unlink()

        LOG_FILE.touch()

    except Exception:
        pass


def get_error_logs(lines=100):
    try:
        if not ERROR_FILE.exists():
            return []

        with open(
            ERROR_FILE,
            "r",
            encoding="utf-8",
            errors="ignore"
        ) as f:
            data = f.readlines()

        return data[-lines:]

    except Exception:
        return []


def get_transfer_count():
    try:
        if not LOG_FILE.exists():
            return 0

        with open(
            LOG_FILE,
            "r",
            encoding="utf-8",
            errors="ignore"
        ) as f:
            logs = f.readlines()

        count = 0

        for line in logs:
            text = line.lower()

            if (
                "sending" in text
                or "sent" in text
                or "transfer" in text
                or "forward" in text
            ):
                count += 1

        return count

    except Exception:
        return 0
