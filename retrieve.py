from ollama import Client

from database import get_connection


client = Client(host="http://localhost:11434")


def retrieve_pages(question: str, file_name: str, top_k: int = 4):

    response = client.embed(
        model="embeddinggemma:300m",
        input=question
    )

    question_embedding = response["embeddings"][0]

    conn = get_connection()
    cursor = conn.cursor()

    try:

        cursor.execute(
            """
            SELECT
                page_no,
                content,
                embedding <=> %s::vector AS distance
            FROM documents
            WHERE file_name=%s
            ORDER BY embedding <=> %s::vector
            LIMIT %s
            """,
            (
                question_embedding,
                file_name,
                question_embedding,
                top_k
            )
        )

        rows = cursor.fetchall()

    finally:

        cursor.close()
        conn.close()

    return rows