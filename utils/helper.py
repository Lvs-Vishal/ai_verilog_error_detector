"""
=========================================================
helper.py

General Helper Functions

Author  : Mani
Project : AI Verilog Error Detector
=========================================================
"""

import os
import time
from datetime import datetime


class Helper:
    """
    Common helper functions used throughout the project.
    """

    # -----------------------------------------------------

    @staticmethod
    def get_timestamp():
        """
        Returns current timestamp.
        """

        return datetime.now().strftime("%Y-%m-%d %H:%M:%S")

    # -----------------------------------------------------

    @staticmethod
    def current_time():
        """
        Returns current time in seconds.
        """

        return time.time()

    # -----------------------------------------------------

    @staticmethod
    def execution_time(start_time):
        """
        Returns elapsed execution time.
        """

        return round(time.time() - start_time, 4)

    # -----------------------------------------------------

    @staticmethod
    def banner(title):

        print("\n" + "=" * 60)
        print(title)
        print("=" * 60)

    # -----------------------------------------------------

    @staticmethod
    def separator():

        print("-" * 60)

    # -----------------------------------------------------

    @staticmethod
    def success(message):

        print(f"[SUCCESS] {message}")

    # -----------------------------------------------------

    @staticmethod
    def warning(message):

        print(f"[WARNING] {message}")

    # -----------------------------------------------------

    @staticmethod
    def error(message):

        print(f"[ERROR] {message}")

    # -----------------------------------------------------

    @staticmethod
    def info(message):

        print(f"[INFO] {message}")

    # -----------------------------------------------------

    @staticmethod
    def percentage(part, total):

        if total == 0:
            return 0.0

        return round((part / total) * 100, 2)

    # -----------------------------------------------------

    @staticmethod
    def safe_divide(a, b):

        if b == 0:
            return 0

        return a / b

    # -----------------------------------------------------

    @staticmethod
    def ensure_directory(folder):

        os.makedirs(folder, exist_ok=True)

    # -----------------------------------------------------

    @staticmethod
    def format_confidence(value):

        return f"{value:.2f}%"

    # -----------------------------------------------------

    @staticmethod
    def file_name(path):

        return os.path.basename(path)

    # -----------------------------------------------------

    @staticmethod
    def remove_extension(filename):

        return os.path.splitext(filename)[0]

    # -----------------------------------------------------

    @staticmethod
    def pause():

        input("\nPress Enter to continue...")


# =========================================================
# Testing
# =========================================================

if __name__ == "__main__":

    Helper.banner("Helper Module Test")

    start = Helper.current_time()

    Helper.info("Running helper functions")

    time.sleep(1)

    Helper.success("Operation completed")

    Helper.separator()

    print("Current Timestamp :", Helper.get_timestamp())

    print("Execution Time    :", Helper.execution_time(start), "seconds")

    print("Percentage        :", Helper.percentage(35, 40))

    print("Safe Divide       :", Helper.safe_divide(20, 5))

    print("Filename          :", Helper.file_name("dataset/correct/and_gate.v"))

    print("Without Extension :", Helper.remove_extension("and_gate.v"))
