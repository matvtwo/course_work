questions=[["Что такое переменная? а)Отведенное место в памяти б)Меняет",'а'],["Что такое буква",'']]
def Run():
    print("go")
    for question in questions:
        print(question[0])
        a=input("Введите ответ: ")
        if(a==question[1]):
            print("Абсолютно точно! ответ:" + question[1])
        else:
            print("Неверно, правильный ответ: " + question[1])
    
Run()