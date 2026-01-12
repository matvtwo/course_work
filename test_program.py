# -*- coding: utf-8 -*-

import json

def load_questions():
    with open("questions.json", "r", encoding="utf-8") as f:
        return json.load(f)


def run_test():
    questions = load_questions()
    score = 0

    print("Тест по дисциплине «Технологии программирования»\n")

    for i, q in enumerate(questions, 1):
        print(f"{i}. {q['question']}")
        for opt in q["options"]:
            print(opt)

        user = input("Ваш ответ: ").strip()

        if user == q["answer"]:
            print("✔ Верно\n")
            score += 1
        else:
            print(f"✘ Неверно. Правильный ответ: {q['answer']}\n")

    print(f"Результат: {score} из {len(questions)}")


if __name__ == "__main__":
    run_test()
