import easyocr

# create an EasyOCR reader instance with Indonesian and English languages
def load_ocr():
    return easyocr.Reader(['id', 'en'], gpu=True)

# extract text from an image using EasyOCR
def extract_text(reader, image_path):
    # perform OCR using EasyOCR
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

    # process results to get combined text
    texts = []
    for (_, text, _) in result:
        texts.append(text)

    combined_text = " ".join(texts)
    return combined_text
