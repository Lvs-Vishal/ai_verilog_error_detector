"""
=========================================================
file_utility.py

File Utility Functions

Author  : Mani
Project : AI Verilog Error Detector
=========================================================
"""

import os
import shutil
from pathlib import Path


class FileUtility:
    """
    Utility class for file and directory operations.
    """

    # -------------------------------------------------

    @staticmethod
    def file_exists(file_path):
        """
        Check whether file exists.
        """
        return os.path.isfile(file_path)

    # -------------------------------------------------

    @staticmethod
    def folder_exists(folder_path):
        """
        Check whether folder exists.
        """
        return os.path.isdir(folder_path)

    # -------------------------------------------------

    @staticmethod
    def create_folder(folder_path):
        """
        Create folder if it does not exist.
        """
        os.makedirs(folder_path, exist_ok=True)

    # -------------------------------------------------

    @staticmethod
    def delete_file(file_path):
        """
        Delete a file.
        """
        if os.path.isfile(file_path):
            os.remove(file_path)

    # -------------------------------------------------

    @staticmethod
    def delete_folder(folder_path):
        """
        Delete a folder.
        """
        if os.path.isdir(folder_path):
            shutil.rmtree(folder_path)

    # -------------------------------------------------

    @staticmethod
    def copy_file(source, destination):
        """
        Copy a file.
        """
        shutil.copy2(source, destination)

    # -------------------------------------------------

    @staticmethod
    def move_file(source, destination):
        """
        Move a file.
        """
        shutil.move(source, destination)

    # -------------------------------------------------

    @staticmethod
    def rename_file(old_name, new_name):
        """
        Rename file.
        """
        os.rename(old_name, new_name)

    # -------------------------------------------------

    @staticmethod
    def get_filename(file_path):
        """
        Return filename.
        """
        return os.path.basename(file_path)

    # -------------------------------------------------

    @staticmethod
    def get_extension(file_path):
        """
        Return file extension.
        """
        return Path(file_path).suffix

    # -------------------------------------------------

    @staticmethod
    def get_directory(file_path):
        """
        Return directory path.
        """
        return os.path.dirname(file_path)

    # -------------------------------------------------

    @staticmethod
    def list_verilog_files(folder):
        """
        Return all Verilog files.
        """
        verilog_files = []

        for root, _, files in os.walk(folder):

            for file in files:

                if file.lower().endswith(".v"):

                    verilog_files.append(
                        os.path.join(root, file)
                    )

        return verilog_files

    # -------------------------------------------------

    @staticmethod
    def read_text(file_path):
        """
        Read text file.
        """
        with open(file_path, "r", encoding="utf-8") as file:

            return file.read()

    # -------------------------------------------------

    @staticmethod
    def write_text(file_path, text):
        """
        Write text to file.
        """
        with open(file_path, "w", encoding="utf-8") as file:

            file.write(text)

    # -------------------------------------------------

    @staticmethod
    def append_text(file_path, text):
        """
        Append text to file.
        """
        with open(file_path, "a", encoding="utf-8") as file:

            file.write(text)

    # -------------------------------------------------

    @staticmethod
    def file_size(file_path):
        """
        Return file size in bytes.
        """
        return os.path.getsize(file_path)

    # -------------------------------------------------

    @staticmethod
    def absolute_path(file_path):
        """
        Return absolute path.
        """
        return os.path.abspath(file_path)

    # -------------------------------------------------

    @staticmethod
    def is_verilog(file_path):
        """
        Check whether file is Verilog.
        """
        return file_path.lower().endswith(".v")


# =========================================================
# Test
# =========================================================

if __name__ == "__main__":

    project = os.getcwd()

    print("=" * 50)

    print("Current Project")

    print(project)

    print("=" * 50)

    files = FileUtility.list_verilog_files(project)

    print("\nVerilog Files Found\n")

    for file in files:

        print(file)

    print("\nTotal :", len(files))
