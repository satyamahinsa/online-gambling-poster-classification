import tkinter as tk
from modules.ocr_engine import load_ocr
from modules.classifier import load_model
from modules.gui import App

def main():
    reader = load_ocr()
    tokenizer, model = load_model()

    root = tk.Tk()
    App(root, reader, tokenizer, model)
    root.mainloop()

if __name__ == "__main__":
    main()
