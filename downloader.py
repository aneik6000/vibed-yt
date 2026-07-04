import yt_dlp
from typing import Dict, Any
from utils import setup_logger

logger = setup_logger(__name__)

def create_ytdlp_options(output_path: str, download_playlist: bool) -> Dict[str, Any]:
        """Creates the configuration dictionary for yt-dlp.
        
        Args:
                output_path (str): The directory where files will be saved.
                download_playlist (bool): Whether to download full playlist or single video.
        
        Returns:
                Dict[str, Any]: The configuration options for yt-dlp.
        """
        outtmpl = f'{output_path}/%(title)s.%(ext)s'
        
        options = {
                'format': 'bestvideo+bestaudio/best',
                'outtmpl': outtmpl,
                'noplaylist': not download_playlist,
                'quiet': False,
                'no_warnings': False,
                'ignoreerrors': True,
        }
        
        return options

def download_media(url: str, options: Dict[str, Any]) -> bool:
        """Executes the download process using yt-dlp.
        
        Args:
                url (str): The YouTube URL to download.
                options (Dict[str, Any]): The yt-dlp configuration options.
        
        Returns:
                bool: True if download succeeds without unhandled exceptions, False otherwise.
        """
        try:
                logger.info(f"Starting download for: {url}")
                with yt_dlp.YoutubeDL(options) as ydl:
                        error_code = ydl.download([url])
                        
                if error_code == 0:
                        logger.info("Download completed successfully.")
                        return True
                else:
                        logger.warning("Download completed with some errors.")
                        return False
                        
        except yt_dlp.utils.DownloadError as e:
                logger.error(f"Failed to download due to: {e}")
                return False
        except Exception as e:
                logger.error(f"An unexpected error occurred: {e}")
                return False
