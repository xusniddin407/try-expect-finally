ism = input("Ismingizni kiriting: ")

with open("ism.txt", "w") as file:
    file.write(ism)

    with open("ism.txt", "r") as file:
        matn = file.read()

print(matn)

with open("matn.txt", "r") as file:
    matn = file.read()

sozlar = matn.split()

for soz in sozlar:
    if len(soz) > 5:
        print(soz)