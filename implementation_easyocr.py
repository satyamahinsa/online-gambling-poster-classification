import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk
import easyocr
import numpy as np
import cv2
import os

# initialize EasyOCR reader with Indonesian and English languages
reader = easyocr.Reader(['id', 'en'], gpu=True)

saved_bbox_only = None
saved_bbox_text = None

# extract text from an image using EasyOCR and return results, text list, combined text, average confidence, and total text count
def extract_text_easyocr(image_path):
    result = reader.readtext(
        image_path,
        canvas_size=2560,
        detail=1,
        min_size=50,
        contrast_ths=0.05,
        adjust_contrast=0.7,
        text_threshold=0.5,
        decoder='greedy',
    )

    texts = []
    confidences = []

    for (bbox, text, conf) in result:
        texts.append(text)
        confidences.append(conf)

    combined_text = " ".join(texts)
    avg_confidence = sum(confidences) / len(confidences) if confidences else 0.0

    return result, texts, combined_text, avg_confidence, len(texts)

# function to display an image in a Tkinter label widget with resizing to fit within specified dimensions
def show_image(img_rgb, label_widget, max_w=260, max_h=190):
    img_pil = Image.fromarray(img_rgb)
    img_pil.thumbnail((max_w, max_h))
    tk_img = ImageTk.PhotoImage(img_pil)
    label_widget.config(image=tk_img)
    label_widget.image = tk_img

# function to handle file opening, perform OCR, and update the GUI with results
def open_file():
    global saved_bbox_only, saved_bbox_text

    filepath = filedialog.askopenfilename(
        filetypes=[("Image Files", "*.jpg;*.jpeg;*.png")]
    )
    if not filepath:
        return

    img = cv2.imread(filepath)
    img_rgb = cv2.cvtColor(img, cv2.COLOR_BGR2RGB)

    results, text_list, combined_text, avg_conf, total_text = extract_text_easyocr(filepath)

    img_bbox_only = img_rgb.copy()
    img_bbox_text = img_rgb.copy()

    for (bbox, text, conf) in results:
        pts = np.array(bbox, dtype=np.int32)
        x_min = pts[:, 0].min()
        y_min = pts[:, 1].min()

        cv2.polylines(img_bbox_only, [pts], True, (57, 255, 20), 2)
        cv2.polylines(img_bbox_text, [pts], True, (57, 255, 20), 2)

        font = cv2.FONT_HERSHEY_SIMPLEX
        font_scale = 0.5
        thickness = 2

        (text_width, text_height), baseline = cv2.getTextSize(
            text, font, font_scale, thickness
        )

        text_x = x_min
        text_y = y_min - 10
        img_h, img_w, _ = img_bbox_text.shape

        if text_y - text_height < 0:
            text_y = y_min + text_height + 10

        if text_x + text_width > img_w:
            text_x = img_w - text_width - 5

        if text_x < 0:
            text_x = 5

        if text_y > img_h:
            text_y = img_h - 5

        cv2.putText(img_bbox_text, text,
                    (text_x, text_y),
                    font,
                    font_scale,
                    (0, 0, 0),
                    4)

        cv2.putText(img_bbox_text, text,
                    (text_x, text_y),
                    font,
                    font_scale,
                    (255, 255, 255),
                    thickness)

    saved_bbox_only = img_bbox_only
    saved_bbox_text = img_bbox_text

    show_image(img_rgb, label_original)
    show_image(img_bbox_only, label_bbox)
    show_image(img_bbox_text, label_result)

    # update the text output with OCR results
    text_output.config(state="normal")
    text_output.delete("1.0", tk.END)

    text_output.insert(tk.END, "Jumlah Teks Terdeteksi : ", "title")
    text_output.insert(tk.END, f"{total_text}\n")

    text_output.insert(tk.END, "Rata-rata Confidence  : ", "title")
    text_output.insert(tk.END, f"{avg_conf:.2f}\n\n")

    text_output.insert(tk.END, "Daftar Teks Hasil OCR:\n", "title")
    text_output.insert(tk.END, f"{text_list}\n")

    text_output.insert(tk.END, "Hasil Ekstraksi:\n", "title")
    text_output.insert(tk.END, combined_text)

    text_output.config(state="disabled")

# function to save the detected bounding box image and the text recognition image to a user-selected directory
def save_images():
    global saved_bbox_only, saved_bbox_text

    if saved_bbox_only is None or saved_bbox_text is None:
        messagebox.showwarning("Peringatan", "Belum ada gambar untuk disimpan.")
        return

    directory = filedialog.askdirectory()
    if not directory:
        return

    bbox_only_bgr = cv2.cvtColor(saved_bbox_only, cv2.COLOR_RGB2BGR)
    bbox_text_bgr = cv2.cvtColor(saved_bbox_text, cv2.COLOR_RGB2BGR)

    cv2.imwrite(os.path.join(directory, "hasil_deteksi_bbox.jpg"), bbox_only_bgr)
    cv2.imwrite(os.path.join(directory, "hasil_pengenalan_teks.jpg"), bbox_text_bgr)

    messagebox.showinfo("Sukses", "Gambar berhasil disimpan.")

# initialize the main application window and set up the GUI layout with sections for displaying images and OCR results, as well as buttons for uploading images and saving results
root = tk.Tk()
root.title("Visualisasi Deteksi dan Pengenalan Teks EasyOCR")
root.geometry("1100x550")
root.configure(bg="#FFFFFF")
root.resizable(False, False)

# create header section with title
header_frame = tk.Frame(
    root,
    bg="#FFFFFF",
    height=50,
    highlightbackground="#E5E7EB",
    highlightthickness=2
)
header_frame.pack(fill="x")

tk.Label(
    header_frame,
    text="Visualisasi Deteksi dan Pengenalan Teks Menggunakan EasyOCR",
    font=("Segoe UI", 13, "bold"),
    bg="#FFFFFF"
).pack(pady=10)

# create horizontal frame to hold the original image, bounding box image, and text recognition image
frame_horizontal = tk.Frame(root, bg="#FFFFFF")
frame_horizontal.pack(pady=15)

# function to create a labeled image frame for displaying images in the GUI
def create_image_frame(parent, title):
    frame = tk.Frame(
        parent,
        width=280,
        height=230,
        bg="#FFFFFF",
        highlightbackground="#D1D5DB",
        highlightthickness=2
    )
    frame.pack(side="left", padx=10)
    frame.pack_propagate(False)

    tk.Label(
        frame,
        text=title,
        font=("Segoe UI", 10, "bold"),
        bg="#FFFFFF"
    ).pack(pady=5)

    label = tk.Label(frame, bg="#F9FAFB")
    label.pack(expand=True, fill="both", padx=4, pady=4)

    return label

label_original = create_image_frame(frame_horizontal, "Gambar Asli")
label_bbox = create_image_frame(frame_horizontal, "Deteksi Teks")
label_result = create_image_frame(frame_horizontal, "Pengenalan Teks")

# create result section for displaying OCR results in a text widget
result_section = tk.Frame(root, bg="#FFFFFF")
result_section.pack(pady=10)

tk.Label(
    result_section,
    text="Ringkasan Hasil OCR",
    font=("Segoe UI", 11, "bold"),
    bg="#FFFFFF"
).pack(pady=(0, 6))

result_frame = tk.Frame(
    result_section,
    bg="#FFFFFF",
    width=850,
    height=130,
    highlightbackground="#D1D5DB",
    highlightthickness=2
)
result_frame.pack()
result_frame.pack_propagate(False)

text_output = tk.Text(
    result_frame,
    font=("Segoe UI", 10),
    bg="#F9FAFB",
    fg="#000000",
    bd=0,
    padx=10,
    pady=10,
    wrap="word"
)

text_output.tag_configure("title", font=("Segoe UI", 10, "bold"))
text_output.config(state="disabled")
text_output.pack(fill="both", expand=True)

# create button section for uploading images and saving results
btn_frame = tk.Frame(
    root,
    bg="#FFFFFF",
    highlightbackground="#D1D5DB",
    highlightthickness=2
)
btn_frame.pack(pady=12)

tk.Button(
    btn_frame,
    text="Upload Gambar",
    command=open_file,
    font=("Segoe UI", 10, "bold"),
    bg="#FFFFFF",
    bd=0,
    padx=18,
    pady=6
).pack(side="left", padx=10)

tk.Button(
    btn_frame,
    text="Simpan Hasil",
    command=save_images,
    font=("Segoe UI", 10, "bold"),
    bg="#FFFFFF",
    bd=0,
    padx=18,
    pady=6
).pack(side="left", padx=10)

# start the Tkinter event loop to run the application
root.mainloop()