import argparse
import subprocess
from pathlib import Path


def main():
    parser = argparse.ArgumentParser(
        description="Konversi file audio lokal ke MP3 yang kompatibel."
    )
    parser.add_argument("input", help="Path ke file audio sumber")
    parser.add_argument(
        "-o", "--output",
        help="Path file MP3 tujuan (default: nama_asal_compatible.mp3)",
    )
    args = parser.parse_args()

    source = Path(args.input)
    if not source.is_file():
        parser.error(f"File tidak ditemukan: {source}")

    destination = (
        Path(args.output)
        if args.output
        else source.with_name(f"{source.stem}_compatible.mp3")
    )

    command = [
        "ffmpeg", "-n", "-i", str(source),
        "-vn", "-codec:a", "libmp3lame",
        "-b:a", "192k", "-ar", "44100", "-ac", "2",
        str(destination),
    ]

    try:
        subprocess.run(command, check=True)
    except FileNotFoundError:
        parser.error("FFmpeg belum terpasang atau tidak ditemukan di PATH.")
    except subprocess.CalledProcessError:
        parser.error("Konversi gagal; periksa format dan file sumber.")

    print(f"Berhasil: {destination}")


if __name__ == "__main__":
    main()
