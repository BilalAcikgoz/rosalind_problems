from Bio.Seq import Seq
from Bio import SeqIO

def orf_bul(seq):
    proteins = set()
    for i in range(len(seq) - 2):
        if seq[i:i+3] == "ATG":
            res = seq[i:]
            res = res[:len(res) - len(res) % 3]
            protein = res.translate(to_stop=True)
            if "*" in res.translate():
                protein = res.translate(to_stop=True)
                if len(protein) > 0:
                    proteins.add(str(protein))
    return proteins

record = SeqIO.read("datasets/rosalind_orf.txt", "fasta-pearson")
dna = record.seq

all = orf_bul(dna) | orf_bul(dna.reverse_complement())

for p in all:
    print(p)