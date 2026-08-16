# Домашняя работа 2.1 Войт Василий

# Задание:
# Нужно найти самое большое число из четырёх введённых пользователем чисел

# Ввод чисел и преобразование типа str в int
number1 = int(input("Введите число 1:"))
number2 = int(input("Введите число 2:"))
number3 = int(input("Введите число 3:"))
number4 = int(input("Введите число 4:"))

if number1 == number2 == number3 == number4: # если все числа равны, то наибольшего числа нет
    print(f"Числа равны.")
else:
    if number1 > number2: # сравниваем a и b число и присваиваем его в новую переменную max_ab
        max_12 = number1
    else:
        max_12 = number2

    if number3 > number4: # сравниваем c и d число и присваиваем его в новую переменную max_cd
        max_34 = number3
    else:
        max_34 = number4

    if max_12 > max_34: # сравниваем большие числа из групп ab и cd
        result = max_12 # наибольшее из двух является ответом
    else:
        result = max_34

    print(f"Наибольшее число: [{result}]") # Вывод ответа