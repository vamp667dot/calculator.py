
button_values = [
    ["AC","+/-","%","/"],
    ["7","8","9","*"],
    ["4","5","6","-"],
    ["1","2","3","+"],
    ["0",".","root","="]
]

bottom_symbols = ["/","*","-","+","="]
top_symbols = ["AC","+/-","%"]

print("Доступные кнопки калькулятора:")
for row in button_values:
    print(" ".join(row))

print("\n--- НАЧАЛО РАБОТЫ ---")
operation = input("Выберите операцию из списка верхних или нижних символов: ")
num1 = float(input("Введите первое число: "))
num2 = float(input("Введите второе число: "))

# Считаем
if operation == "+":
    print("Результат:", num1 + num2)
elif operation == "-":
    print("Результат:", num1 - num2)
elif operation == "*":
    print("Результат:", num1 * num2)
elif operation == "/":
    if num2 == 0:
        print("Ошибка: деление на ноль!")
    else:
        print("Результат:", num1 / num2)
else:
    print("Вы выбрали операцию, которую мы пока не запрограммировали!")
