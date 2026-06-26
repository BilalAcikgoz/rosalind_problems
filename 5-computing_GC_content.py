from Bio import SeqIO
from Bio.SeqUtils import gc_fraction

gc_rates = dict()
for rec in SeqIO.parse("datasets/rosalind_gc.txt", "fasta"):
    print("Başlık (ID):", rec.id)
    print("Dizi (Seq):", rec.seq)
    print("-" * 30)

    gc_rate = gc_fraction(rec.seq) * 100
    gc_rates[rec.id] = gc_rate
max_gc_rate = max(gc_rates.values())
best_id = max(gc_rates, key=gc_rates.get)
print("En yüksek GC oranı olan ID:", best_id)
print("En yüksek GC oranı: {:.6f}%".format(max_gc_rate))
