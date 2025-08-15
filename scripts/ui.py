import tkinter as tk
from tkinter import font

from . import utils
from . import file_io

def setup_ui(editor, config):
    """Creates and configures the entire UI for the editor."""

    # Toolbar
    editor.toolbar = tk.Frame(editor.root, borderwidth=1, relief=tk.RAISED)
    editor.toolbar.pack(side=tk.TOP, fill=tk.X)

    # Main text area
    editor.text_area = tk.Text(
        editor.root,
        wrap=tk.WORD,
        undo=True,
        font=(config.get("default_font_family", "Arial"), config.get("default_font_size", 12))
    )
    editor.text_area.pack(expand=True, fill=tk.BOTH)

    # Scrollbar
    editor.scrollbar = tk.Scrollbar(editor.text_area)
    editor.text_area.config(yscrollcommand=editor.scrollbar.set)
    editor.scrollbar.config(command=editor.text_area.yview)
    editor.scrollbar.pack(side=tk.RIGHT, fill=tk.Y)

    # Configure alignment tags
    editor.text_area.tag_configure("left", justify='left')
    editor.text_area.tag_configure("center", justify='center')
    editor.text_area.tag_configure("right", justify='right')

    # Bind paste event
    editor.text_area.bind("<<Paste>>", lambda event: utils.handle_paste(editor, event))

    # Now, setup the toolbar buttons
    setup_toolbar(editor, config)


def setup_toolbar(editor, config):
    """Populates the toolbar with buttons and controls."""

    # Load and Save buttons
    editor.load_button = tk.Button(editor.toolbar, text="Load", command=lambda: file_io.load_file(editor))
    editor.load_button.pack(side=tk.LEFT, padx=2, pady=2)
    editor.save_button = tk.Button(editor.toolbar, text="Save", command=lambda: file_io.save_file(editor))
    editor.save_button.pack(side=tk.LEFT, padx=2, pady=2)

    # Font controls
    editor.font_families = sorted(font.families())
    editor.font_family_var = tk.StringVar(editor.root)
    default_font = config.get("default_font_family", "Arial")
    if default_font not in editor.font_families:
        default_font = "Arial"
    editor.font_family_var.set(default_font)
    editor.font_menu = tk.OptionMenu(editor.toolbar, editor.font_family_var, *editor.font_families, command=lambda *args: utils.change_font(editor, *args))
    editor.font_menu.pack(side=tk.LEFT, padx=2, pady=2)

    editor.font_sizes = [8, 10, 11, 12, 14, 16, 18, 24, 36]
    editor.font_size_var = tk.IntVar(editor.root)
    editor.font_size_var.set(config.get("default_font_size", 12))
    editor.font_size_menu = tk.OptionMenu(editor.toolbar, editor.font_size_var, *editor.font_sizes, command=lambda *args: utils.change_font(editor, *args))
    editor.font_size_menu.pack(side=tk.LEFT, padx=2, pady=2)

    editor.font_decrease_button = tk.Button(editor.toolbar, text="-", command=lambda: utils.decrease_font_size(editor))
    editor.font_decrease_button.pack(side=tk.LEFT, padx=2, pady=2)
    editor.font_increase_button = tk.Button(editor.toolbar, text="+", command=lambda: utils.increase_font_size(editor))
    editor.font_increase_button.pack(side=tk.LEFT, padx=2, pady=2)

    # Separator
    separator = tk.Frame(editor.toolbar, height=20, width=1, bg="grey")
    separator.pack(side=tk.LEFT, padx=5, fill='y')

    # Alignment buttons
    editor.align_left_button = tk.Button(editor.toolbar, text="Left", command=lambda: utils.align_left(editor))
    editor.align_left_button.pack(side=tk.LEFT, padx=2, pady=2)
    editor.align_center_button = tk.Button(editor.toolbar, text="Center", command=lambda: utils.align_center(editor))
    editor.align_center_button.pack(side=tk.LEFT, padx=2, pady=2)
    editor.align_right_button = tk.Button(editor.toolbar, text="Right", command=lambda: utils.align_right(editor))
    editor.align_right_button.pack(side=tk.LEFT, padx=2, pady=2)
