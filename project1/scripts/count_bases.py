fasta_file = "../data/test.fasta"

counts = {"A": 0, "T": 0, "G": 0, "C": 0}

with open(fasta_file, "r") as f:
    for line in f:
        if not line.startswith(">"):
            for base in line.strip():
                if base in counts:
                    counts[base] += 1

total_bases = sum(counts.values())
gc_content = (counts["G"] + counts["C"]) / total_bases * 100

print("Base counts:", counts)
print("Total bases:", total_bases)
print("GC content (%):", round(gc_content, 2))fasta_file = "../data/ecoli.fasta"

count = 0

with open(fasta_file, "r") as f:
    for line in f:
        if not line.startswith(">"):
            count += len(line.strip())

print("Number of bases:", count)
# This script counts the number of DNA bases in a FASTA file

fasta_file = "../data/ecoli.fasta"

count = 0

with open(fasta_file, "r") as f:
    for line in f:
        if not line.startswith(">"):
            count += len(line.strip())

print("Number of bases:", count)

