import fitz


def extract_text_from_pdf(pdf_path):

    doc = fitz.open(pdf_path)

    pages = []

    for page_no in range(len(doc)):

        page = doc.load_page(page_no)

        text = page.get_text()

        pages.append(
            {
                "page_no": page_no + 1,
                "text": text
            }
        )

    doc.close()

    return pages