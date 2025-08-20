import argparse

from .backup import create_backup


def main():
    parser = argparse.ArgumentParser(
        description="Backup files or directories into a timestamped ZIP file."
    )
    parser.add_argument("source", help="Path to the file or directory to back up")
    parser.add_argument(
        "destination", help="Directory where the backup zip will be saved"
    )

    args = parser.parse_args()

    backup_file = create_backup(args.source, args.destination)
    if backup_file:
        print(f"Backup created successfully: {backup_file}")


if __name__ == "__main__":
    main()
