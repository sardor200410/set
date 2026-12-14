n1 = int(input("1-guruh talabalar soni: "))
guruh1 = set()
for i in range(n1):
    guruh1.add(input())

n2 = int(input("2-guruh talabalar soni: "))
guruh2 = set()
for i in range(n2):
    guruh2.add(input())

ikkala_guruh = guruh1 & guruh2
faqat_birinchi = guruh1 - guruh2
jami_noyob = len(guruh1 | guruh2)

print("Ikkala guruhda:", *ikkala_guruh)
print("Faqat 1-guruhda:", *faqat_birinchi)
print("Jami noyob talabalar:", jami_noyob)
