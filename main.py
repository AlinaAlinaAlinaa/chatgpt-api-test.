import os
import requests
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("OPENAI_API_KEY")
API_URL = "https://api.openai.com/v1/chat/completions"

if not API_KEY:
    raise RuntimeError("OPENAI_API_KEY не задан")


def ask_chatgpt(prompt):
    headers = {
        "Content-Type": "application/json",
        "Authorization": f"Bearer {API_KEY}"
    }

    data = {
        "model": "gpt-4o-mini",
        "messages": [
            {"role": "user", "content": prompt}
        ]
    }

    response = requests.post(API_URL, headers=headers, json=data)
    result = response.json()

    if "error" in result:
        return f"Ошибка API: {result['error']['message']}"

    return result["choices"][0]["message"]["content"]


if __name__ == "__main__":
    print("Программа запущена ✅")
    user_input = input("Введите предложение: ")
    answer = ask_chatgpt(user_input)
    print("\nОтвет от API:\n", answer)