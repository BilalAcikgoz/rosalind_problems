from Bio import SeqIO
from Bio.Align import MultipleSeqAlignment
import numpy as np

# Read the sequences
records = list(SeqIO.parse("datasets/rosalind_cons.txt", "fasta"))
msa = MultipleSeqAlignment(records)

# Translate to numpy array
arr = np.array(msa)

# Profile Matrix
profile = {}
for baz in "ACGT":
    profile[baz] = np.sum(arr == baz, axis=0)

# Consensus String
consensus = ""
for i in range(arr.shape[1]):
    maximum = max("ACGT", key=lambda x: profile[x][i])
    consensus += maximum

# output
print(consensus)
for baz in "ACGT":
    print(f"{baz}: {' '.join(map(str, profile[baz]))}")
