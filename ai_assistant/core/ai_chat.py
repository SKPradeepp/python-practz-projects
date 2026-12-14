import ollama


def ask_ai(prompt):
    try:
        response = ollama.chat(
            model="llama3.2",
            messages=[
                {
                    "role": "user",
                    "content": prompt,
                }
            ],
        )
        return response["message"]["content"]

    except Exception as e:
        return f"Sorry, I couldn't connect to Ollama: {e}"
