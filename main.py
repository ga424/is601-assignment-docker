import argparse
import logging
import os
from datetime import datetime
from pathlib import Path

import qrcode


def configure_logging(log_dir: Path) -> Path:
    log_dir.mkdir(parents=True, exist_ok=True)
    log_file = log_dir / "app.log"

    logging.basicConfig(
        level=logging.INFO,
        format="%(asctime)s | %(levelname)s | %(message)s",
        handlers=[
            logging.FileHandler(log_file, encoding="utf-8"),
            logging.StreamHandler(),
        ],
    )
    return log_file


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description="Generate a QR code image from a URL")
    parser.add_argument(
        "--url",
        default=os.getenv("QR_URL", "http://github.com/ga424"),
        help="URL to encode in the QR code",
    )
    parser.add_argument(
        "--output-dir",
        default=os.getenv("QR_OUTPUT_DIR", "qr_codes"),
        help="Directory where the QR image will be saved",
    )
    parser.add_argument(
        "--filename",
        default=os.getenv("QR_FILENAME", ""),
        help="Optional output filename (defaults to timestamped name)",
    )
    parser.add_argument(
        "--error-correction",
        choices=["L", "M", "Q", "H"],
        default=os.getenv("QR_ERROR_CORRECTION", "M"),
        help="QR error correction level",
    )
    return parser.parse_args()


def build_qr_code(url: str, error_correction: str):
    level_map = {
        "L": qrcode.constants.ERROR_CORRECT_L,
        "M": qrcode.constants.ERROR_CORRECT_M,
        "Q": qrcode.constants.ERROR_CORRECT_Q,
        "H": qrcode.constants.ERROR_CORRECT_H,
    }

    qr = qrcode.QRCode(
        version=1,
        error_correction=level_map[error_correction],
        box_size=10,
        border=4,
    )
    qr.add_data(url)
    qr.make(fit=True)
    return qr.make_image(fill_color="black", back_color="white")


def main() -> None:
    args = parse_args()

    log_dir = Path("logs")
    log_file = configure_logging(log_dir)

    output_dir = Path(args.output_dir)
    output_dir.mkdir(parents=True, exist_ok=True)

    filename = args.filename.strip() or f"qr_{datetime.now().strftime('%Y%m%d_%H%M%S')}.png"
    output_path = output_dir / filename

    logging.info("Generating QR code for URL: %s", args.url)
    image = build_qr_code(args.url, args.error_correction)
    image.save(output_path)
    logging.info("QR code saved to: %s", output_path.resolve())
    logging.info("Log file location: %s", log_file.resolve())

    print(f"Generated QR code: {output_path.resolve()}")


if __name__ == "__main__":
    main()
