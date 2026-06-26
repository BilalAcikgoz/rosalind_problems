from Bio.Seq import Seq

data_path = "datasets/rosalind_dna.txt"
dna = Seq(open(data_path).read().strip())

print(dna.count("A"), dna.count("C"), dna.count("G"), dna.count("T"))