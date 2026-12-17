import logging
from pathlib import Path


class Log:
    @staticmethod
    def log_generator():
        log_file = Path("logs/test_log.log")
        log_file.parent.mkdir(parents=True, exist_ok=True)
        logging.basicConfig(
            filename=str(log_file),
            format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S",
            force=True,
        )
        logger = logging.getLogger()
        logger.setLevel(logging.INFO)
        return logger

    