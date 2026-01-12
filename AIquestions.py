# -*- coding: utf-8 -*-

import requests
from dotenv import load_dotenv
import os

# загрузка .env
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
    """
    Достаём вопрос, варианты и правильный ответ
    """
    question = text.split("QUESTION:")[1].split("OPTIONS:")[0].strip()
    options_block = text.split("OPTIONS:")[1].split("ANSWER:")[0].strip()
    answer = text.split("ANSWER:")[1].strip()

    options = options_block.splitlines()

    return question, options, answer


def run_test():
    score = 0
    total = 5  
    asked_questions = []

    print("go\n")

    for i in range(1, total + 1):
        # защита от повторов
        raw = ask_ai(
            PROMPT +
            "\nНЕ повторяй эти вопросы:\n" +
            "\n".join(asked_questions)
        )

        question, options, correct = parse_ai(raw)
        asked_questions.append(question)

        print(f"{i}. {question}")
        for opt in options:
            print(opt)

        user_answer = input("Ваш ответ: ").strip()

        if user_answer == correct:
            print("✔ Верно")
            score += 1
        else:
            print(f"✘ Неверно. Правильный ответ: {correct}")

        print()

    print(f"Итоговый результат: {score} из {total}")


if __name__ == "__main__":
    run_test()
