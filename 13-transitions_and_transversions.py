from Bio import SeqIO
from Bio.Seq import Seq

records = list(SeqIO.parse("datasets/rosalind_tran.txt", "fasta"))
dna1 = records[0].seq
dna2 = records[1].seq

transitions = 0
transversions = 0

for base1, base2 in zip(dna1, dna2):
    if base1 != base2:
        if (base1, base2) in [('A', 'G'), ('G', 'A'), ('C', 'T'), ('T', 'C')]:
            transitions += 1
        else:
            transversions += 1
    else:
        continue

print(f"Transitions: {transitions}")
print(f"Transversions: {transversions}")
print(f"Transition/Transversion Ratio: {transitions / transversions if transversions != 0 else 'undefined'}")