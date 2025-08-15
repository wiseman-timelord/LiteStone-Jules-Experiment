import tkinter as tk
from tkinter import font, filedialog, messagebox
import argparse
import json
import os
import zipfile
import tempfile
import shutil
from PIL import Image, ImageTk, ImageGrab

# To store the OS platform
OS_PLATFORM = None

class TextEditor:
    def __init__(self, root):
        self.root = root
        self.root.title("LiteStone Tree Document Editor")
        self.current_filepath = None
        self.photo_images = [] # To hold references to image objects

        # Load configuration
        config = self.load_configuration()
        width = config.get("window_width", 800)
        height = config.get("window_height", 600)
        self.root.geometry(f"{width}x{height}")

        # Setup the UI by calling the external module
        from scripts import ui
        ui.setup_ui(self, config)

    def load_configuration(self):
        config_path = os.path.join('data', 'configuration.json')
        if os.path.exists(config_path):
            with open(config_path, 'r') as f:
                return json.load(f)
        return {}


def main():
    global OS_PLATFORM
    parser = argparse.ArgumentParser(description="Tree Document Editor")
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument('-windows', action='store_true', help='Run on Windows')
    group.add_argument('-linux', action='store_true', help='Run on Linux')
    args = parser.parse_args()

    OS_PLATFORM = 'windows' if args.windows else 'linux'

    root = tk.Tk()
    app = TextEditor(root)
    root.mainloop()

if __name__ == "__main__":
    main()
