from Bio.Seq import Seq

data_path = "datasets/rosalind_rna.txt"

dna = Seq(open(data_path).read().strip())
m_rna = dna.transcribe()

print(m_rna)