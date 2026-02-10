import logging
import sys
from rich.logging import RichHandler

def get_logger(name: str) -> logging.Logger:
    """Get a configured logger with rich formatting"""
    
    logger = logging.getLogger(name)
    
    if not logger.handlers:
        logger.setLevel(logging.INFO)
        
        handler = RichHandler(
            rich_tracebacks=True,
            tracebacks_show_locals=True
        )
        
        formatter = logging.Formatter(
            "%(message)s",
            datefmt="[%X]"
        )
        
        handler.setFormatter(formatter)
        logger.addHandler(handler)
    
    return logger