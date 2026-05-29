print("📊 Калькулятор ИМТ")
weight = float(input("Введите вес (кг): "))
height = float(input("Введите рост (м): "))

bmi = weight / (height ** 2)

print(f"\nВаш ИМТ: {bmi:.1f}")

if bmi < 18.5:
    print("Категория: Недостаточная масса тела")
elif bmi < 25:
    print("Категория: Норма")
elif bmi < 30:
    print("Категория: Избыточная масса тела (предожирение)")
else:
    print("Категория: Ожирение")
