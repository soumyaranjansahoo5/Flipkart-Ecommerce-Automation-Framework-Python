"""
logger.py – Configures a rotating file + coloured console logger
for the Flipkart automation framework.

Usage:
    from utils.logger import get_logger
    log = get_logger(__name__)
    log.info("Step executed")
"""

import logging
import os
from logging.handlers import RotatingFileHandler
from config.config import LOG_DIR, LOG_FILE, LOG_LEVEL

# Create log directory if needed
os.makedirs(LOG_DIR, exist_ok=True)

_CONSOLE_FMT = "%(asctime)s %(levelname)-8s %(name)-25s │ %(message)s"
_FILE_FMT    = "%(asctime)s %(levelname)-8s [%(name)s:%(lineno)d] %(message)s"
_DATE_FMT    = "%H:%M:%S"


def _build_logger() -> logging.Logger:
    root = logging.getLogger("flipkart")
    root.setLevel(getattr(logging, LOG_LEVEL.upper(), logging.INFO))

    if root.handlers:          # avoid duplicate handlers on re-import
        return root

    # Console handler
    ch = logging.StreamHandler()
    ch.setLevel(logging.INFO)
    ch.setFormatter(logging.Formatter(_CONSOLE_FMT, datefmt=_DATE_FMT))
    root.addHandler(ch)

    # Rotating file handler (5 MB × 5 backups)
    fh = RotatingFileHandler(
        LOG_FILE, maxBytes=5 * 1024 * 1024, backupCount=5, encoding="utf-8"
    )
    fh.setLevel(logging.DEBUG)
    fh.setFormatter(logging.Formatter(_FILE_FMT, datefmt="%Y-%m-%d %H:%M:%S"))
    root.addHandler(fh)

    return root


_root_logger = _build_logger()


def get_logger(name: str = "flipkart") -> logging.Logger:
    """
    Return a child logger namespaced under 'flipkart'.

    Args:
        name: Usually __name__ of the calling module.

    Returns:
        logging.Logger
    """
    return _root_logger.getChild(name)
