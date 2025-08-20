"""
backup.py - Automates local backups by compressing files or folders into .zip archives.

Author: Kenneth Delgado
Date: 2025-08-20
"""


def create_backup(source_path: str, output_dir: str) -> None:
    import datetime
    import os

    if not os.path.exists(source_path):
        raise FileNotFoundError(f"The source path '{source_path}' does not exists")

    if not os.path.exists(output_dir):
        os.makedirs(source_path)

    timestamp = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    backup_name = f"backup_{timestamp}.zip"

    backup_path = os.path.join(output_dir, backup_name)
