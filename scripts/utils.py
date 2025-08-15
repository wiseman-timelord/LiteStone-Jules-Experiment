import tkinter as tk
from tkinter import font
from PIL import Image, ImageTk, ImageGrab

def handle_paste(editor, event):
    """Handles pasting, checking for images on the clipboard."""
    try:
        clipboard_image = ImageGrab.grabclipboard()
        if isinstance(clipboard_image, Image.Image):
            tk_image = ImageTk.PhotoImage(clipboard_image)
            editor.photo_images.append(tk_image) # Keep reference

            if not hasattr(editor.text_area, 'image_map'):
                editor.text_area.image_map = {}

            image_name = editor.text_area.image_create(tk.INSERT, image=tk_image)
            editor.text_area.image_map[image_name] = clipboard_image

            return "break" # Prevents default paste behavior
    except Exception as e:
        print(f"Could not paste image: {e}")
        return

def change_font(editor, *args):
    """Changes the font of the selected text."""
    try:
        if editor.text_area.tag_ranges("sel"):
            new_font = font.Font(family=editor.font_family_var.get(), size=editor.font_size_var.get())
            font_tag = f"font_{new_font.actual('family')}_{new_font.actual('size')}".replace(' ', '_')
            editor.text_area.tag_configure(font_tag, font=new_font)
            for tag in editor.text_area.tag_names("sel.first"):
                if tag.startswith("font_"):
                    editor.text_area.tag_remove(tag, "sel.first", "sel.last")
            editor.text_area.tag_add(font_tag, "sel.first", "sel.last")
    except tk.TclError:
        pass

def increase_font_size(editor):
    """Increases the font size of the selected text."""
    current_size = editor.font_size_var.get()
    try:
        next_size = min(s for s in editor.font_sizes if s > current_size)
        editor.font_size_var.set(next_size)
    except (ValueError, StopIteration):
        pass

def decrease_font_size(editor):
    """Decreases the font size of the selected text."""
    current_size = editor.font_size_var.get()
    try:
        next_size = max(s for s in editor.font_sizes if s < current_size)
        editor.font_size_var.set(next_size)
    except (ValueError, StopIteration):
        pass

def align_left(editor):
    """Aligns selected text to the left."""
    set_alignment(editor, "left")

def align_center(editor):
    """Aligns selected text to the center."""
    set_alignment(editor, "center")

def align_right(editor):
    """Aligns selected text to the right."""
    set_alignment(editor, "right")

def set_alignment(editor, alignment):
    """Applies alignment to the selected paragraphs."""
    try:
        if editor.text_area.tag_ranges("sel"):
            editor.text_area.tag_remove("left", "sel.first", "sel.last")
            editor.text_area.tag_remove("center", "sel.first", "sel.last")
            editor.text_area.tag_remove("right", "sel.first", "sel.last")
            editor.text_area.tag_add(alignment, "sel.first", "sel.last")
    except tk.TclError:
        pass
