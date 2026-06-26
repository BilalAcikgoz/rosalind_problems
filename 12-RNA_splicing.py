from Bio import SeqIO
from Bio.Seq import Seq

records = list(SeqIO.parse("datasets/rosalind_splc.txt", "fasta"))

main_seq = records[0].seq
introns = [record.seq for record in records[1:]]
mrna = str(main_seq)

for intron in introns:
    mrna = mrna.replace(str(intron), "")
    mrna_seq = mrna.replace("T", "U")  # Convert DNA to RNA by replacing T with U
    protein_seq = str(Seq(mrna_seq).translate(to_stop=True))  # Translate mRNA to protein sequence

print("Protein sequence:", protein_seq)