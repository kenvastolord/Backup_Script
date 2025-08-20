"""
backup.py - Automates local backups by compressing files or folders into .zip archives.

Author: Kenneth Delgado
Date: 2025-08-20
"""


def create_backup(source_path: str, output_dir: str) -> str:
    import datetime
    import os
    import zipfile

    try:
        if not os.path.exists(source_path):
            raise FileNotFoundError(f"The source path '{source_path}' does not exists")

        if not os.path.exists(output_dir):
            os.makedirs(output_dir)

        timestamp = datetime.datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
        backup_name = f"backup_{timestamp}.zip"

        backup_path = os.path.join(output_dir, backup_name)

        with zipfile.ZipFile(backup_path, "w", zipfile.ZIP_DEFLATED) as backup_zip:
            if os.path.isfile(source_path):
                backup_zip.write(source_path, arcname=os.path.basename(source_path))
            else:
                for foldername, _, filenames in os.walk(source_path):
                    for filename in filenames:
                        file_path = os.path.join(foldername, filename)
                        arcname = os.path.relpath(file_path, start=source_path)
                        backup_zip.write(file_path, arcname=arcname)
        return backup_path

    except PermissionError as e:
        print(f"Permission Error : {e}")
    except FileNotFoundError as e:
        print(f"File not found error: {e}")
    except Exception as e:
        print(f"An unexpected error occurred: {e}")
