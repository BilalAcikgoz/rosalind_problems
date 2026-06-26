with open("datasets/rosalind_hamm.txt") as f:
    lines = f.readlines()

s = lines[0].strip()
t = lines[1].strip()

sayac = 0

for i in range(len(s)):
    if s[i] != t[i]:
        sayac += 1

print(sayac)

