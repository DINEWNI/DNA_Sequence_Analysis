import csv
with open('synthetic_dna_dataset.csv',mode='r') as file:
    reader = csv.DictReader(file)
    for row in reader:
        dna = row['Sequence']
        a_count = dna.count('A')
        t_count = dna.count('T')
        c_count = dna.count('C')
        g_count = dna.count('G')
        print(f"Nucleotide Counts -> A: {a_count}, T: {t_count}, C: {c_count}, G: {g_count}")