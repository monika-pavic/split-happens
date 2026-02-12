from __future__ import annotations

import logging
from logging.handlers import RotatingFileHandler
from pathlib import Path
from app.core.settings import AppConfig


def configure_logging(cfg: AppConfig) -> None:
    log_level = getattr(logging, cfg.LOG_LEVEL.value, logging.INFO)
    log_file = Path(cfg.LOG_FILE)
    log_file.parent.mkdir(parents=True, exist_ok=True)

    root_logger = logging.getLogger()
    root_logger.setLevel(log_level)

    # Prevent watchfiles auto-reload spam from filling backend.log.
    # Errors/warnings still show up.
    logging.getLogger("watchfiles").setLevel(logging.DEBUG)
    logging.getLogger("watchfiles.main").setLevel(logging.DEBUG)

    formatter = logging.Formatter(
        fmt="%(asctime)s %(levelname)s %(name)s %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S",
    )

    # Avoid duplicate handlers when app reloads.
    for handler in root_logger.handlers:
        if isinstance(handler, RotatingFileHandler) and getattr(handler, "baseFilename", None) == str(log_file):
            handler.setLevel(log_level)
            handler.setFormatter(formatter)
            return

    file_handler = RotatingFileHandler(
        filename=str(log_file),
        maxBytes=5 * 1024 * 1024,
        backupCount=5,
        encoding="utf-8",
    )
    file_handler.setLevel(log_level)
    file_handler.setFormatter(formatter)
    root_logger.addHandler(file_handler)
