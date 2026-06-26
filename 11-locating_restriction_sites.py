from Bio.Seq import Seq
from Bio import SeqIO

def restriction_sites_bul(seq):
    results = []
    for i in range(len(seq)):
        for lenght in range(4, 13):
            if i + lenght > len(seq):
                break
            subseq = seq[i:i+lenght]
            if subseq == subseq.reverse_complement():
                results.append((i + 1, lenght))
    return results

record = SeqIO.read("datasets/rosalind_revp.txt", "fasta-pearson")
dna = record.seq

for pos, lenght in restriction_sites_bul(dna):
    print(pos, lenght)