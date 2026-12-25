
import fitz


def extract_text_from_pdf(pdf_file):

    text = ""

    with fitz.open(stream=pdf_file.read(), filetype="pdf") as pdf:

        for page in pdf:

            text += page.get_text()

    return text
