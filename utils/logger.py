import sys
import os
from loguru import logger
logger.remove() #remove default logger
logger.add(sys.stdout, level="DEBUG", format="<green>{time:YYYY-MM-DD HH:mm:ss} |"
           "<level>{level: <8}</level> | "
           "<cyan>{name}</cyan> | "
           "<level>{message}</level>", colorize=True) #add new logger with custom format and colorization

logger.add(os.path.join("logs", "test_log"),
           level="INFO",
           rotation="1 MB",
            retention="7 days",
            format="{time} | {level} | {name} | {message}") 
__all__ = ["logger"]