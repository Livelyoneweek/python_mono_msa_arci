import logging
import sys
from pythonjsonlogger import jsonlogger


def setup_logging():
    logger = logging.getLogger("api")
    logger.setLevel(logging.INFO)

    handler = logging.StreamHandler()

    formatter = jsonlogger.JsonFormatter(
        "%(timestamp)s %(level)s %(service)s %(message)s "
        "%(trace_id)s %(path)s %(method)s %(status)s %(duration_ms)s %(client_ip)s"
    )

    handler.setFormatter(formatter)
    logger.addHandler(handler)
