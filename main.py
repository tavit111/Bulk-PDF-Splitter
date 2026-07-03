import os
from pypdf import PdfReader, PdfWriter


PDF_PATH = "input.pdf"  # input pdf
OUTPUT_DIR = "./results/"  # Leave empty "" to use same directory as pdf
FILE_NAMES_PATH = "names.txt"  # Text file with names (one per line)
PAGES_PER_CHUNK = 2  # Number of pages per split



def load_names(file_path):
    if not os.path.exists(file_path):
        return []
    with open(file_path, "r", encoding="utf-8") as f:
        return [line.strip() for line in f if line.strip()]


def get_output_dir(pdf_path, output_dir):
    if output_dir:
        return output_dir
    return os.path.dirname(os.path.abspath(pdf_path))


def generate_fallback_name(index):
    return f"{index:04d}.pdf"


def split_pdf():
    reader = PdfReader(PDF_PATH)
    total_pages = len(reader.pages)

    names_list = load_names(FILE_NAMES_PATH)
    output_dir = get_output_dir(PDF_PATH, OUTPUT_DIR)

    os.makedirs(output_dir, exist_ok=True)

    chunk_index = 0
    name_index = 0

    for start in range(0, total_pages, PAGES_PER_CHUNK):
        writer = PdfWriter()

        end = min(start + PAGES_PER_CHUNK, total_pages)

        for i in range(start, end):
            writer.add_page(reader.pages[i])

        # Determine filename
        if name_index < len(names_list):
            filename = names_list[name_index] + ".pdf"
        else:
            filename = generate_fallback_name(chunk_index + 1)
            chunk_index += 1

        output_path = os.path.join(output_dir, filename)

        with open(output_path, "wb") as f:
            writer.write(f)

        print(f"Created: {output_path}")

        name_index += 1


if __name__ == "__main__":
    split_pdf()
