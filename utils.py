import re
import logging
from typing import Optional

def setup_logger(name: str) -> logging.Logger:
        """Sets up and returns a customized logger.
        
        Args:
                name (str): The name of the logger.
        
        Returns:
                logging.Logger: Configured logger instance.
        """
        logger = logging.getLogger(name)
        if not logger.handlers:
                handler = logging.StreamHandler()
                formatter = logging.Formatter(
                        '%(asctime)s - %(name)s - %(levelname)s - %(message)s'
                )
                handler.setFormatter(formatter)
                logger.addHandler(handler)
                logger.setLevel(logging.INFO)
        return logger

def is_valid_youtube_url(url: str) -> bool:
        """Validates if the provided string is a valid YouTube URL.
        
        Args:
                url (str): The URL string to validate.
        
        Returns:
                bool: True if valid YouTube URL, False otherwise.
        """
        pattern = r'^(https?\:\/\/)?(www\.youtube\.com|youtu\.?be)\/.+$'
        return bool(re.match(pattern, url))

def is_playlist_url(url: str) -> bool:
        """Checks if the given YouTube URL is a playlist.
        
        Args:
                url (str): The YouTube URL.
        
        Returns:
                bool: True if it is a playlist URL, False otherwise.
        """
        return 'list=' in url
