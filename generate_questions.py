# -*- coding: utf-8 -*-

import json
import requests
from dotenv import load_dotenv
import os
import time

load_dotenv()

API_KEY = os.environ["DEEPSEEK_API_KEY"]
BASE_URL = os.environ["DEEPSEEK_BASE_URL"]

HEADERS = {
    "Authorization": f"Bearer {API_KEY}",
    "Content-Type": "application/json"
}

PROMPT = """
Сгенерируй ОДИН тестовый вопрос по дисциплине
"Технологии программирования".

Формат СТРОГО такой:

QUESTION:
<текст вопроса>

OPTIONS:
1) ...
2) ...
3) ...
4) ...

ANSWER:
<номер правильного варианта>

НЕ добавляй никакого другого текста.
"""

def ask_ai(prompt: str) -> str:
    response = requests.post(
        f"{BASE_URL}/chat/completions",
        headers=HEADERS,
        json={
            "model": "deepseek-chat",
            "messages": [{"role": "user", "content": prompt}],
            "temperature": 0.7
        }
    )
    response.raise_for_status()
    return response.json()["choices"][0]["message"]["content"]


def parse_ai(text: str):
    q = text.split("QUESTION:")[1].split("OPTIONS:")[0].strip()
    opts_block = text.split("OPTIONS:")[1].split("ANSWER:")[0].strip()
    ans = text.split("ANSWER:")[1].strip()

    opts = opts_block.splitlines()
    return q, opts, ans


def generate(count=50):
    data = []
    used = []

    for i in range(count):
        raw = ask_ai(
            PROMPT + "\nНЕ повторяй вопросы:\n" + "\n".join(used)
        )
        q, opts, ans = parse_ai(raw)

        used.append(q)

        data.append({
            "question": q,
            "options": opts,
            "answer": ans
        })

        print(f"✔ {i + 1} / {count}")
        time.sleep(0.5)  # чтобы не душить API

    with open("questions.json", "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

    print("\nquestions.json создан")


if __name__ == "__main__":
    generate()
