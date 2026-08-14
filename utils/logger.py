"""
=========================================================
logger.py

Logging Utility

Author  : Mani
Project : AI Verilog Error Detector
=========================================================
"""

import os
import logging
from datetime import datetime


class Logger:

    def __init__(self, log_folder="logs"):

        self.log_folder = log_folder

        os.makedirs(self.log_folder, exist_ok=True)

        log_name = datetime.now().strftime(
            "AI_Verilog_%Y%m%d_%H%M%S.log"
        )

        self.log_file = os.path.join(
            self.log_folder,
            log_name
        )

        self.logger = logging.getLogger("AI_Verilog_Error_Detector")

        self.logger.setLevel(logging.DEBUG)

        if not self.logger.handlers:

            formatter = logging.Formatter(

                "%(asctime)s | %(levelname)-8s | %(message)s",

                "%Y-%m-%d %H:%M:%S"

            )

            file_handler = logging.FileHandler(
                self.log_file,
                encoding="utf-8"
            )

            file_handler.setLevel(logging.DEBUG)

            file_handler.setFormatter(formatter)

            console_handler = logging.StreamHandler()

            console_handler.setLevel(logging.INFO)

            console_handler.setFormatter(formatter)

            self.logger.addHandler(file_handler)

            self.logger.addHandler(console_handler)

    # -------------------------------------------------

    def info(self, message):

        self.logger.info(message)

    # -------------------------------------------------

    def warning(self, message):

        self.logger.warning(message)

    # -------------------------------------------------

    def error(self, message):

        self.logger.error(message)

    # -------------------------------------------------

    def debug(self, message):

        self.logger.debug(message)

    # -------------------------------------------------

    def critical(self, message):

        self.logger.critical(message)

    # -------------------------------------------------

    def exception(self, message):

        self.logger.exception(message)

    # -------------------------------------------------

    def get_log_file(self):

        return self.log_file


# =========================================================
# Global Logger Object
# =========================================================

logger = Logger()


# =========================================================
# Test
# =========================================================

if __name__ == "__main__":

    logger.info("AI Verilog Error Detector Started")

    logger.debug("Debug Message")

    logger.warning("Warning Message")

    logger.error("Error Message")

    logger.critical("Critical Message")

    print("\nLog File Created:\n")

    print(logger.get_log_file())
