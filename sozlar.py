gap1 = input("1-gap: ").lower().split()
gap2 = input("2-gap: ").lower().split()

farqli_sozlar = set(gap1) ^ set(gap2)
natija = sorted(farqli_sozlar)

print(*natija)
