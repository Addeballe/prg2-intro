pizza = []
loop = 1
while loop < 4:
    ing = input("Vad vill du ha på pizzan?")
    pizza.append(ing)
    loop += 1

print("Pizzan inehåller dessa ingridienser:")
for i in pizza:
    print(i)