import os

from ollama import Client

from database import get_connection
from extract_pdf import extract_text_from_pdf


client = Client(
    host="http://localhost:11434"
)


def extract_embed_ingest(pdf_path: str):

    pages = extract_text_from_pdf(pdf_path)

    file_name = os.path.basename(pdf_path)

    conn = get_connection()
    cursor = conn.cursor()

    try:

        for page in pages:

            response = client.embed(
                model="embeddinggemma:300m",
                input=page["text"]
            )

            embedding = response["embeddings"][0]

            cursor.execute(
                """
                INSERT INTO documents
                (page_no, content, embedding, file_name)
                VALUES (%s,%s,%s,%s)
                """,
                (
                    page["page_no"],
                    page["text"],
                    embedding,
                    file_name
                )
            )

        conn.commit()

    finally:

        cursor.close()
        conn.close()

    return {
        "file_name": file_name,
        "pages": len(pages)
    }