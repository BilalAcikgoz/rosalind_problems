from Bio import Seq

with open("datasets/rosalind_prot.txt") as f:
    mrna = f.read().strip()

protein = Seq.translate(mrna, to_stop=True)
print(protein)