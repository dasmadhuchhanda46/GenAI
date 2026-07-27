from ollama import Client
client = Client(host="http://localhost:11434")
response = client.generate(
    model = "qwen3.5:2b",
    prompt = "Hi"
)
print(response['response'])