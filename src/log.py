# logger

import logging
import sys

_FORMAT = "%(levelname)-5s|%(filename)s:%(lineno)d in %(funcName)s | %(message)s"
_DATE_FORMAT = "%H:%M:%S"

_CONFIGURED = False


def setup_logging(level: str = "INFO") -> None:
    # 初始化logger
    global _CONFIGURED
    if _CONFIGURED:
        return

    handler = logging.StreamHandler(sys.stderr)
    handler.setFormatter(logging.Formatter(_FORMAT, datefmt=_DATE_FORMAT))

    root = logging.getLogger()
    root.setLevel(level)
    root.addHandler(handler)
    _CONFIGURED = True


def get_logger(name: str | None = None) -> logging.Logger:
    """获取 logger，首次调用自动初始化。"""
    setup_logging()
    return logging.getLogger(name)


# 默认 logger，可直接 from src.log import logger
logger = get_logger("app")
