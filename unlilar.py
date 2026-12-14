gap = input("Gap kiriting: ").lower()
unlilar = {"a", "e", "i", "o", "u"}

topilgan = set()
for belgi in gap:
    if belgi in unlilar:
        topilgan.add(belgi)

ishlatilmagan = unlilar - topilgan

print("Har xil unlilar soni:", len(topilgan))
print("Ishlatilmagan unlilar:", *sorted(ishlatilmagan))
