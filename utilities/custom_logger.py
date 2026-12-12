import logging


class Log:
    @staticmethod
    def log_generator():
        logging.basicConfig(
            filename="logs/test_log.log",
            format="%(asctime)s - %(name)s - %(levelname)s - %(message)s",
            datefmt="%Y-%m-%d %H:%M:%S",
            force=True,
        )
        logger = logging.getLogger()
        logger.setLevel(logging.INFO)
        return logger

    