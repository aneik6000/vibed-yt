import argparse
import sys
from utils import setup_logger, is_valid_youtube_url, is_playlist_url
from downloader import create_ytdlp_options, download_media

logger = setup_logger(__name__)

def parse_arguments() -> argparse.Namespace:
        """Parses command line arguments for the CLI tool.
        
        Returns:
                argparse.Namespace: The parsed command line arguments.
        """
        parser = argparse.ArgumentParser(
                description="A robust CLI tool for downloading YouTube videos and playlists."
        )
        parser.add_argument(
                "url",
                type=str,
                help="The YouTube video or playlist URL."
        )
        parser.add_argument(
                "-p", "--playlist",
                action="store_true",
                help="Download the entire playlist if the URL belongs to one."
        )
        parser.add_argument(
                "-o", "--dir",
                type=str,
                default=".",
                help="Output directory for downloaded files. Defaults to current directory."
        )
        return parser.parse_args()

def main() -> None:
        """Main execution flow for the CLI tool."""
        args = parse_arguments()
        
        url = args.url
        if not is_valid_youtube_url(url):
                logger.error("The provided URL is not a valid YouTube URL.")
                sys.exit(1)
                
        is_playlist = args.playlist
        
        if is_playlist_url(url) and not is_playlist:
                logger.warning(
                        "URL appears to be a playlist, but --playlist flag was not used. "
                        "Only the single video will be downloaded."
                )
                
        logger.info(f"Preparing to download: {url}")
        
        options = create_ytdlp_options(args.dir, is_playlist)
        success = download_media(url, options)
        
        if success:
                logger.info("Task finished successfully.")
        else:
                logger.error("Task failed. Please check the logs.")
                sys.exit(1)

if __name__ == "__main__":
        main()
