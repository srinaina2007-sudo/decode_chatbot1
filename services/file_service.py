import pandas as pd
from PIL import Image
import fitz  # PyMuPDF
from docx import Document


def read_pdf(file):

    text = ""

    pdf = fitz.open(stream=file.read(), filetype="pdf")

    for page in pdf:
        text += page.get_text()

    return text


def read_docx(file):

    document = Document(file)

    text = ""

    for paragraph in document.paragraphs:
        text += paragraph.text + "\n"

    return text


def read_txt(file):

    return file.read().decode("utf-8")


def read_csv(file):

    return pd.read_csv(file)


def read_excel(file):

    return pd.read_excel(file)


def read_image(file):

    return Image.open(file)