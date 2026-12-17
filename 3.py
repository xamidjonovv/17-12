ism = input("Ism kiriting: ").lower()
undosh_emas = "aeiouo‘'"
undoshlar = []

for harf in ism:
    if harf.isalpha() and harf not in undosh_emas:
        undoshlar.append(harf)
        if len(undoshlar) == 3:
            break

for u in undoshlar:
    print(u)
    