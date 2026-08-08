"""
=========================================================
main.py

Main Entry Point

Author  : Mani
Project : AI Verilog Error Detector
=========================================================
"""

import os
import sys

# -------------------------------------------------------
# Add project root to Python path
# -------------------------------------------------------

CURRENT_DIR = os.path.dirname(os.path.abspath(__file__))
PROJECT_ROOT = os.path.abspath(os.path.join(CURRENT_DIR, ".."))

if PROJECT_ROOT not in sys.path:
    sys.path.insert(0, PROJECT_ROOT)

# -------------------------------------------------------
# Import GUI
# -------------------------------------------------------

try:
    from gui.app import AI_Verilog_GUI

except Exception as error:

    print("\nUnable to start GUI\n")
    print(error)

    sys.exit(1)

# -------------------------------------------------------
# Main Function
# -------------------------------------------------------

def main():

    app = AI_Verilog_GUI()

    app.mainloop()

# -------------------------------------------------------

if __name__ == "__main__":

    main()
