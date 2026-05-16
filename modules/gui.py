import tkinter as tk
from tkinter import filedialog
from PIL import Image, ImageTk
from modules.text_preprocessing import clean_text
from modules.classifier import classify_text
from modules.ocr_engine import extract_text


# define the main gui application
class App:
    def __init__(self, root, reader, tokenizer, model):
        self.root = root
        self.reader = reader
        self.tokenizer = tokenizer
        self.model = model

        self._setup_window()
        self._build_header()
        self._build_image_frame()
        self._build_upload_button()
        self._build_result_section()

    # configure the main application window
    def _setup_window(self):
        self.root.title("Deteksi Poster Iklan Judi Online")
        self.root.geometry("800x600")
        self.root.configure(bg="#FFFFFF")

    # add the title section at the top
    def _build_header(self):
        header_frame = tk.Frame(
            self.root,
            bg="#FFFFFF",
            height=50,
            highlightbackground="#E5E7EB",
            highlightthickness=2
        )
        header_frame.pack(fill="x")

        tk.Label(
            header_frame,
            text="Deteksi Poster Iklan Judi Online",
            font=("Segoe UI", 14, "bold"),
            bg="#FFFFFF",
            fg="#000000"
        ).pack(pady=10)

    # prepare the frame for displaying images
    def _build_image_frame(self):
        frame_img = tk.Frame(
            self.root,
            width=350,
            height=250,
            bg="#FFFFFF",
            highlightbackground="#D1D5DB",
            highlightthickness=2
        )
        frame_img.pack(pady=8)
        frame_img.pack_propagate(False)

        # place an image label inside the frame
        self.img_label = tk.Label(
            frame_img,
            bg="#F9FAFB"
        )
        self.img_label.pack(
            expand=True,
            padx=1,
            pady=1
        )

    # generate the upload button section
    def _build_upload_button(self):
        btn_frame = tk.Frame(
            self.root,
            bg="#FFFFFF",
            highlightbackground="#D1D5DB",
            highlightthickness=2
        )
        btn_frame.pack(pady=12)

        tk.Button(
            btn_frame,
            text="Upload Gambar",
            command=self.upload_image,
            font=("Segoe UI", 10, "bold"),
            bg="#FFFFFF",
            fg="#000000",
            activebackground="#F3F4F6",
            bd=0,
            padx=18,
            pady=6
        ).pack()

    # build the section for ocr and classification results
    def _build_result_section(self):
        bottom_frame = tk.Frame(self.root, bg="#FFFFFF")
        bottom_frame.pack(pady=20)

        # display the ocr result title
        tk.Label(
            bottom_frame,
            text="Hasil Ekstraksi Teks (OCR)",
            font=("Segoe UI", 11, "bold"),
            bg="#FFFFFF",
            fg="#000000"
        ).grid(row=0, column=0, pady=(0, 6))

        # create a container for the extracted text
        ocr_frame = tk.Frame(
            bottom_frame,
            bg="#FFFFFF",
            width=300,
            height=100,
            highlightbackground="#D1D5DB",
            highlightthickness=2
        )
        ocr_frame.grid(row=1, column=0, padx=20)
        ocr_frame.pack_propagate(False)

        # add a textbox to show ocr text
        self.ocr_text_box = tk.Text(
            ocr_frame,
            wrap="word",
            width=30,
            height=5,
            font=("Segoe UI", 10),
            bg="#F9FAFB",
            fg="#000000",
            bd=0,
            padx=8,
            pady=8
        )
        self.ocr_text_box.config(state="disabled")
        self.ocr_text_box.pack(fill="both", expand=True)

        # display the classification result title
        tk.Label(
            bottom_frame,
            text="Hasil Klasifikasi",
            font=("Segoe UI", 11, "bold"),
            bg="#FFFFFF",
            fg="#000000"
        ).grid(row=0, column=1, pady=(0, 6))

        # create a container for the classification result
        result_frame = tk.Frame(
            bottom_frame,
            bg="#FFFFFF",
            width=300,
            height=100,
            highlightbackground="#D1D5DB",
            highlightthickness=2
        )
        result_frame.grid(row=1, column=1, padx=20)
        result_frame.pack_propagate(False)

        # create a textbox to present the prediction
        self.result_box = tk.Text(
            result_frame,
            width=25,
            height=1,
            font=("Segoe UI", 11, "bold"),
            fg="#2563EB",
            bg="#F9FAFB",
            bd=0,
            padx=8,
            pady=35,
            wrap="word"
        )
        self.result_box.tag_configure("center", justify="center")
        self.result_box.tag_configure("judol", foreground="#DC2626")
        self.result_box.tag_configure("non_judol", foreground="#16A34A")
        self.result_box.config(state="disabled")
        self.result_box.pack(fill="both", expand=True)

    # handle image upload and analysis process
    def upload_image(self):
        file_path = filedialog.askopenfilename(
            filetypes=[("Image Files", "*.jpg *.jpeg *.png")]
        )

        if not file_path:
            return

        print("\n=================================================")
        print("PROSES ANALISIS POSTER")
        print("=================================================")
        print(f"File Gambar : {file_path}")

        # define the maximum display size for the image
        max_w, max_h = 280, 220

        img = Image.open(file_path)
        img.thumbnail((max_w, max_h), Image.LANCZOS)

        img_tk = ImageTk.PhotoImage(img)

        # render the selected image in the interface
        self.img_label.config(image=img_tk)
        self.img_label.image = img_tk

        # extract text content from the uploaded image
        raw_text = extract_text(self.reader, file_path)

        # perform text cleaning and normalization
        processed_text = clean_text(raw_text)

        # update the ocr textbox with processed text
        self.ocr_text_box.config(state="normal")
        self.ocr_text_box.delete(1.0, tk.END)
        self.ocr_text_box.insert(tk.END, processed_text)
        self.ocr_text_box.config(state="disabled")

        # predict the class of the processed text
        result, logits, probs = classify_text(
            self.tokenizer,
            self.model,
            processed_text
        )

        confidence = probs.max().item()

        # display analysis details in the terminal
        print("\n=================================================")
        print("HASIL ANALISIS POSTER")
        print("=================================================")

        print("\n[1] Raw OCR Text")
        print(raw_text)

        print("\n[2] Cleaned Text")
        print(processed_text)

        print("\n[3] Logits Model")
        print(logits)

        print("\n[4] Probabilitas (Softmax)")
        print(probs)

        print(f"\n[5] Confidence Score : {confidence:.4f}")

        print("\n[6] Final Prediction")
        print(result)

        print("=================================================\n")

        self.result_box.config(state="normal")
        self.result_box.delete(1.0, tk.END)

        if "✅ IKLAN JUDI ONLINE" in result.upper():
            tag = ("center", "judol")
        else:
            tag = ("center", "non_judol")

        self.result_box.insert(tk.END, result, tag)
        self.result_box.config(state="disabled")