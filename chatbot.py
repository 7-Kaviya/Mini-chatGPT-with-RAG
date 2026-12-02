
import ollama

MODEL_NAME = "llama3.2:3b"


def get_response(messages, context=None):

    system_message = """
    You are a helpful AI assistant.

    If document context is provided, answer using that context.
    If the answer is not present in the context, clearly say
    that the uploaded document does not contain the answer.

    Do not invent information from the document.
    """

    chat_messages = [
        {
            "role": "system",
            "content": system_message
        }
    ]

    if context:
        context_text = ""

        for item in context:
            context_text += (
                f"\nSource: {item['source']}, "
                f"Page: {item['page']}\n"
                f"{item['text']}\n"
            )

        chat_messages.append({
            "role": "system",
            "content": "Retrieved document context:\n" + context_text
        })

    chat_messages.extend(messages)

    try:
        response = ollama.chat(
            model=MODEL_NAME,
            messages=chat_messages,
            stream=True
        )

        for chunk in response:
            content = chunk["message"]["content"]

            if content:
                yield content

    except Exception as e:
        yield f"Error connecting to Ollama: {e}"
