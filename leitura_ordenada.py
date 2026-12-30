names = []

with open("dados/names.txt", "r", encoding="utf-8") as file:
    # print(file.read())
    # outra forma é usando for
    for line in file:
        names.append(line.rstrip())
        
for name in sorted(names, reverse=True):
    print(f"Bem vindo, {name}")
    