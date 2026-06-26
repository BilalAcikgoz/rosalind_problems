from Bio.Seq import Seq

with open("datasets/rosalind_subs.txt", "r") as f:
    s = Seq(f.readline().strip())
    t = Seq(f.readline().strip())

positions = []
for i in range(len(s) - len(t) + 1):
    if s[i:i + len(t)] == t:
        positions.append(i + 1)

print(*positions)