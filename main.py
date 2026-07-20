import argparse
import logging
import os
import re
from pathlib import Path
from urllib.parse import urlparse

import qrcode
from dotenv import load_dotenv


load_dotenv()

LOG_DIRECTORY = Path(os.getenv("LOG_DIRECTORY", "logs"))
QR_DIRECTORY = Path(os.getenv("QR_DIRECTORY", "qr_codes"))
DEFAULT_FILL_COLOR = os.getenv("FILL_COLOR", "black")
DEFAULT_BACK_COLOR = os.getenv("BACK_COLOR", "white")

LOG_DIRECTORY.mkdir(parents=True, exist_ok=True)
QR_DIRECTORY.mkdir(parents=True, exist_ok=True)

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s",
    handlers=[
        logging.FileHandler(LOG_DIRECTORY / "qr_generator.log"),
        logging.StreamHandler(),
    ],
)

logger = logging.getLogger(__name__)


def is_valid_url(url: str) -> bool:
    """Return True when the supplied value is a valid HTTP or HTTPS URL."""
    try:
        parsed_url = urlparse(url)
        return (
            parsed_url.scheme in {"http", "https"}
            and bool(parsed_url.netloc)
        )
    except ValueError:
        return False


def create_safe_filename(url: str) -> str:
    """Create a safe PNG filename based on the URL."""
    parsed_url = urlparse(url)

    filename = parsed_url.netloc + parsed_url.path
    filename = filename.strip("/")
    filename = re.sub(r"[^a-zA-Z0-9_-]+", "_", filename)

    if not filename:
        filename = "qr_code"

    return f"{filename}.png"


def generate_qr_code(
    url: str,
    output_directory: Path = QR_DIRECTORY,
    fill_color: str = DEFAULT_FILL_COLOR,
    back_color: str = DEFAULT_BACK_COLOR,
) -> Path:
    """Generate a QR code and return the path of the saved image."""
    if not is_valid_url(url):
        raise ValueError(
            "Invalid URL. The URL must begin with http:// or https://"
        )

    output_directory.mkdir(parents=True, exist_ok=True)

    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_L,
        box_size=10,
        border=4,
    )

    qr.add_data(url)
    qr.make(fit=True)

    image = qr.make_image(
        fill_color=fill_color,
        back_color=back_color,
    )

    output_path = output_directory / create_safe_filename(url)
    image.save(output_path)

    logger.info("QR code generated successfully.")
    logger.info("URL: %s", url)
    logger.info("Saved to: %s", output_path)

    return output_path


def parse_arguments() -> argparse.Namespace:
    """Parse command-line arguments."""
    parser = argparse.ArgumentParser(
        description="Generate a QR code for a website URL."
    )

    parser.add_argument(
        "--url",
        required=True,
        help="Website URL used to generate the QR code.",
    )

    parser.add_argument(
        "--fill-color",
        default=DEFAULT_FILL_COLOR,
        help="Foreground color of the QR code.",
    )

    parser.add_argument(
        "--back-color",
        default=DEFAULT_BACK_COLOR,
        help="Background color of the QR code.",
    )

    return parser.parse_args()


def main() -> None:
    """Run the QR Code Generator application."""
    args = parse_arguments()

    try:
        output_path = generate_qr_code(
            url=args.url,
            fill_color=args.fill_color,
            back_color=args.back_color,
        )

        print(f"QR code successfully generated: {output_path}")

    except ValueError as error:
        logger.error("%s", error)
        raise SystemExit(1) from error

    except OSError as error:
        logger.error("Unable to save the QR code: %s", error)
        raise SystemExit(1) from error


if __name__ == "__main__":
    main()