n = int(input("Введіть номер елемента послідовності Фібоначчі: "))

a, b = 1, 1
for i in range(n - 2):
    a, b = b, a + b

result = a if n == 1 else b
print(result, "- елемент послідовності Фібоначчі")

