son = int(input("Bitta raqam kiriting: "))
juft_sonlar = []

for i in range(1, son):
    if i % 2 == 0:
        juft_sonlar.append(i)
        if len(juft_sonlar) == 3:
            break

for j in juft_sonlar:
    print(j)