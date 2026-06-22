codon_table = {
    "AUG": "Met",
    "UUU": "Phe", "UUC": "Phe",
    "UUA": "Leu", "UUG": "Leu",
    "GCU": "Ala", "GCC": "Ala", "GCA": "Ala", "GCG": "Ala",
    "AAA": "Lys", "AAG": "Lys"
}
stop_codons = ["UAA", "UAG", "UGA"]
dna = input("Enter DNA sequence: ").upper()
mrna = dna.replace("T", "U")
print("mRNA Sequence:", mrna)
start_found = False
amino_acids = []
translated_codons = []
for i in range(0, len(mrna) - 2, 3):
    codon = mrna[i:i+3]
    if not start_found:
        if codon == "AUG":
            start_found = True
            translated_codons.append(codon)
            amino_acids.append("Met")
    else:
        if codon in stop_codons:
            break
        translated_codons.append(codon)
        if codon in codon_table:
            amino_acids.append(codon_table[codon])
        else:
            amino_acids.append("Unknown")
print("Translated Codons:", translated_codons)
print("Amino Acids:", amino_acids)
