import logging

logging.basicConfig(level=logging.INFO)

logger = logging.getLogger("multi-agent")


def log_event(message):

    logger.info(message)