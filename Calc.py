num1 = float(input("الرقم الأول: "))
op = input("العملية (+ - * /): ")
num2 = float(input("الرقم الثاني: "))

if op == "+":
    print(num1 + num2)
elif op == "-":
    print(num1 - num2)
elif op == "*":
    print(num1 * num2)
elif op == "/":
    if num2 == 0:
        print("ما تقدر تقسم على صفر")
    else:
        print(num1 / num2)
else:
    print("عملية غير صحيحة")