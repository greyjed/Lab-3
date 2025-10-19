n = int(input("Введіть кількість предметів: "))

t = 0  
for i in range(n):
    m = float(input(f"Введіть оцінку з предмета №{i + 1}: "))
    t += m  

a = t / n  
print("Середня оцінка:", a)
