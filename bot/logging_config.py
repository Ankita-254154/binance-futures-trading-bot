import logging
import sys
from logging.handlers import RotatingFileHandler

def setup_logger(name="trading_bot", log_file="trading_bot.log", level=logging.INFO):
    """
    Sets up a logger with both console and file handlers.
    """
    # Create a custom logger
    logger = logging.getLogger(name)
    logger.setLevel(level)

    # Avoid adding handlers multiple times if the logger is already configured
    if logger.handlers:
        return logger

    # Create handlers
    c_handler = logging.StreamHandler(sys.stdout)
    f_handler = RotatingFileHandler(log_file, maxBytes=5*1024*1024, backupCount=2)

    c_handler.setLevel(level)
    f_handler.setLevel(level)

    # Create formatters and add it to handlers
    # JSON-like format or just structured text for easy parsing
    log_format = logging.Formatter('%(asctime)s - %(name)s - %(levelname)s - %(message)s')
    c_handler.setFormatter(log_format)
    f_handler.setFormatter(log_format)

    # Add handlers to the logger
    logger.addHandler(c_handler)
    logger.addHandler(f_handler)

    return logger
