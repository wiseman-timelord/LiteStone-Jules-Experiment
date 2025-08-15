import os
import json
import zipfile
import tempfile
import shutil
import tkinter as tk
from tkinter import filedialog, messagebox, font
from PIL import Image, ImageTk

def save_file(editor):
    """Saves the current document, including text, formatting, and images."""
    filepath = filedialog.asksaveasfilename(
        defaultextension=".tde",
        filetypes=[("Tree Document Editor", "*.tde"), ("All Files", "*.*")]
    )
    if not filepath:
        return

    temp_dir = tempfile.mkdtemp()
    images_dir = os.path.join(temp_dir, "images")
    os.makedirs(images_dir)

    try:
        content = editor.text_area.dump("1.0", "end-1c")
        processed_content = []
        image_counter = 1
        image_name_to_pil_map = getattr(editor.text_area, "image_map", {})

        for key, value, index in content:
            if key == "image":
                tk_image_name = editor.text_area.image_cget(index, "name")
                if tk_image_name in image_name_to_pil_map:
                    pil_image = image_name_to_pil_map[tk_image_name]
                    image_filename = f"image{image_counter}.jpg"
                    image_path = os.path.join(images_dir, image_filename)

                    # Convert to RGB if it's RGBA to avoid issues with JPEG saving
                    if pil_image.mode == 'RGBA':
                        pil_image = pil_image.convert('RGB')

                    pil_image.save(image_path, "jpeg", quality=10, progressive=True)
                    processed_content.append(("image", image_filename, index))
                    image_counter += 1
                else:
                    print(f"Warning: Could not find image data for {tk_image_name}")
            else:
                processed_content.append((key, value, index))

        doc_path = os.path.join(temp_dir, "document.json")
        with open(doc_path, "w") as f:
            json.dump(processed_content, f)

        with zipfile.ZipFile(filepath, 'w') as zf:
            zf.write(doc_path, "document.json")
            if image_counter > 1:
                for root, _, files in os.walk(images_dir):
                    for file in files:
                        zf.write(os.path.join(root, file), os.path.join("images", file))

        editor.current_filepath = filepath
        editor.root.title(f"LiteStone Tree Document Editor - {os.path.basename(filepath)}")
        messagebox.showinfo("Save", "File saved successfully!")

    except Exception as e:
        messagebox.showerror("Error", f"Failed to save file: {e}")
    finally:
        shutil.rmtree(temp_dir)

def load_file(editor):
    """Loads a document from a .tde file."""
    filepath = filedialog.askopenfilename(
        filetypes=[("Tree Document Editor", "*.tde"), ("All Files", "*.*")]
    )
    if not filepath:
        return

    temp_dir = tempfile.mkdtemp()
    try:
        with zipfile.ZipFile(filepath, 'r') as zf:
            zf.extractall(temp_dir)

        doc_path = os.path.join(temp_dir, "document.json")
        with open(doc_path, 'r') as f:
            content = json.load(f)

        editor.text_area.delete("1.0", tk.END)
        editor.photo_images.clear()
        if hasattr(editor.text_area, "image_map"):
            editor.text_area.image_map.clear()

        for key, value, index in content:
            if key == "text":
                editor.text_area.insert(index, value)
            elif key == "tagon":
                tag_name = value
                if tag_name.startswith("font_"):
                    try:
                        parts = tag_name.split('_')
                        family = " ".join(parts[1:-1])
                        size = int(parts[-1])
                        f = font.Font(family=family, size=size)
                        editor.text_area.tag_configure(tag_name, font=f)
                    except Exception as e:
                        print(f"Could not parse font tag '{tag_name}': {e}")
                editor.text_area.tag_add(tag_name, index)
            elif key == "tagoff":
                editor.text_area.tag_remove(value, index)
            elif key == "image":
                image_path = os.path.join(temp_dir, "images", value)
                if os.path.exists(image_path):
                    pil_image = Image.open(image_path)
                    tk_image = ImageTk.PhotoImage(pil_image)
                    editor.photo_images.append(tk_image)
                    editor.text_area.image_create(index, image=tk_image)

        editor.current_filepath = filepath
        editor.root.title(f"LiteStone Tree Document Editor - {os.path.basename(filepath)}")

    except Exception as e:
        messagebox.showerror("Error", f"Failed to load file: {e}")
    finally:
        shutil.rmtree(temp_dir)
