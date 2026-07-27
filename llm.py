from ollama import Client

client = Client(host="http://localhost:11434")

def generate_answer(question, pages):

    context = ""

    for page_no, text, distance in pages:

        context += f"\nPage {page_no}\n{text}\n"

    prompt = f"""
You are a helpful assistant.

Answer ONLY using the provided context.

If the answer is not present, say:
"I could not find the answer in the document."

Context:
{context}

Question:
{question}

Answer:
"""

    response = client.generate(
        model="qwen3.5:2b",
        prompt=prompt
    )

    return response["response"]