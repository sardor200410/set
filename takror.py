n = int(input("n = "))
s = []

for i in range(n):
    x = int(input())
    s.append(x)

if len(s) != len(set(s)):
    print("Takrorlanuvchi sonlar  bor")
    takrorlanganlar = set()
    for x in s:
        if s.count(x) > 1:
            takrorlanganlar.add(x)
    print("Takrorlangan sonlar:", *takrorlanganlar)
else:
    print("Takrorlanuvchi son yo'q")
