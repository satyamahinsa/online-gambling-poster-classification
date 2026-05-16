# An Integrated EasyOCR–XLM-RoBERTa Framework for Detecting Online Gambling Advertisements in Digital Poster Images

## Overview
This project is a GUI-based application designed to classify digital advertising poster images into two categories: online gambling advertisements and non-online gambling advertisements. The system specifically focuses on multilingual promotional content written in both Indonesian and English.

The application implements an end-to-end processing pipeline to ensure a structured and efficient classification workflow. The pipeline begins with text extraction from poster images using EasyOCR, followed by text preprocessing through cleaning and normalization techniques to improve text quality and consistency. Finally, the standardized text is classified using the XLM-RoBERTa model to determine whether the poster contains online gambling promotional content.

By integrating Optical Character Recognition (OCR) and Natural Language Processing (NLP), the system is capable of analyzing complex visual advertisements containing mixed languages, diverse typography, and varying text structures commonly found in digital promotional posters.


---

## Features
- **User-Friendly GUI**  
  Provides an intuitive graphical user interface that allows users to easily upload and classify digital poster images.

- **Multilingual OCR Processing**
  - Automatic multilingual text extraction from digital poster images
  - OCR-based text recognition using EasyOCR
  - Support for Indonesian and English mixed-language text

- **Text Preprocessing Pipeline**
  - Text cleaning and normalization
  - Unicode normalization and case folding
  - Removal of URLs, symbols, and unnecessary characters
  - Whitespace and token normalization

- **XLM-RoBERTa Classification**
  - Multilingual semantic text classification
  - Classification of online gambling and non-online gambling posters
  - Context-aware text understanding using Transformer architecture

---

## Technologies Used

### Programming Language

- Python

### Libraries and Frameworks

- EasyOCR
- Transformers
- PyTorch
- Scikit-learn
- Pandas
- NumPy
- Optuna

---

## Project Structure

```text
online-gambling-poster-classification/
│
├── models/
│   └── best_xlm_roberta_optuna_20.pt
│
├── modules/
│   ├── __init__.py
│   ├── classifier.py
|   ├── config.py
|   ├── gui.py
|   ├── ocr_engine.py
|   └── text_preprocessing.py
│
├── ocr/
│   └── text_extraction.py
│
├── sample_data/
│   ├── iklan_judi_online/
│   └── iklan_non_judi_online/
│
├── implementation_easyocr.py
├── main.py
├── README.md
└── requirements.txt
```

| File / Folder | Description |
|---|---|
| `models/` | Contains trained XLM-RoBERTa model files used for poster text classification. |
| `best_xlm_roberta_optuna_20.pt` | Fine-tuned XLM-RoBERTa model checkpoint used for classification inference. |
| `modules/` | Contains the core application modules and processing components. |
| `__init__.py` | Initializes the `modules` package for Python module imports. |
| `classifier.py` | Handles text classification using the XLM-RoBERTa model. |
| `config.py` | Stores application configuration settings and constants. |
| `gui.py` | Implements the graphical user interface (GUI) of the application. |
| `ocr_engine.py` | Manages OCR processing using EasyOCR for text extraction from images. |
| `text_preprocessing.py` | Performs text cleaning and normalization before classification. |
| `sample_data/` | Contains sample poster images used for testing and demonstration. |
| `implementation_easyocr.py` | Script for implementing and testing EasyOCR extraction workflow. |
| `main.py` | Main entry point used to run the application. |
| `README.md` | Project documentation and usage instructions. |
| `requirements.txt` | List of required Python dependencies and libraries. |

---

## Experimental Results

### OCR Evaluation using Character Error Rate (CER)

| Category | Before Preprocessing | After Preprocessing |
|---|---|---|
| Online Gambling | 31.13% | 16.52% |
| Non-Online Gambling | 26.55% | 11.00% |

The cleaning and normalization stage significantly improved text quality extracted from OCR.

### Classification Performance

| Metric | Score |
|---|---|
| Accuracy | 96.20% |
| Precision | 95.29% |
| Recall | 97.20% |
| F1-Score | 96.24% |

The experimental results demonstrate that the integration of EasyOCR and XLM-RoBERTa is highly effective for detecting online gambling promotional content from digital advertising posters.

---

# How to Run the Application

Follow the steps below to set up and run the application on your local machine.

## Prerequisites

Make sure the following software is installed before running the project:

- Python 3.10 or higher
- Git

---

## Step 1: Clone the Repository

Clone this repository to your local machine using the following command:

```bash
git clone https://github.com/satyamahinsa/online-gambling-poster-classification.git
cd online-gambling-poster-classification
```

---

## Step 2: Install Dependencies

Install all required Python libraries using the `requirements.txt` file.

It is highly recommended to use a virtual environment to avoid dependency conflicts.

### Create and Activate Virtual Environment

#### Windows

```bash
python -m venv venv
venv\Scripts\activate
```

#### Linux / macOS

```bash
python3 -m venv venv
source venv/bin/activate
```

---

### Install Required Packages

```bash
pip install -r requirements.txt
```

---

## Step 3: Prepare the Model Files

Ensure the trained XLM-RoBERTa model file is placed inside the `models/` directory.

The trained model can be downloaded from the following Google Drive link:

- https://drive.google.com/file/d/1A0gBWDH3tGuBa2HuuOPq9fTS9mgV1aTE/view?usp=sharing

The project uses the following trained model checkpoint:

- `best_xlm_roberta_optuna_20.pt`

After downloading the model file, place it inside the `models/` directory so the structure looks like this:

```text
models/
└── best_xlm_roberta_optuna_20.pt
```

---

## Step 4: Run the Application

Once the setup process is complete, run the application using the following command:

```bash
python main.py
```

---

## Application Workflow

After launching the application:

1. Upload a digital poster image through the GUI interface.
2. The system automatically performs:
   - Image preprocessing
   - Text extraction using EasyOCR
   - Text cleaning and normalization
   - Classification using XLM-RoBERTa
3. The final classification result will be displayed on the interface.

---

## Sample Data

Example poster images are available in the `sample_data/` directory:

```text
sample_data/
├── iklan_judi_online/
└── iklan_non_judi_online/
```

These folders can be used to test the application directly.

---

# Notes

- The application supports multilingual text content in:
  - Indonesian
  - English

- Ensure all required dependencies and model files are properly installed before running the application.

- GPU acceleration is optional but recommended for faster inference performance.

---

## Screenshots
Below are several previews of the application interface along with examples of the classification results generated by the system

### Application Main Interface
![Application Main Interface](./img/1.png)

### Classification Result
![Online Gambling Classification Result](./img/2.png)
![Non-Online Gambling Classification Result](./img/3.png)