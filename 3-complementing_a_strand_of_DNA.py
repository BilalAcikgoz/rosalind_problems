from Bio.Seq import Seq

data_path = "datasets/rosalind_revc.txt"

dna = Seq(open(data_path).read().strip())
reverse_complement = dna.reverse_complement()
print(reverse_complement)