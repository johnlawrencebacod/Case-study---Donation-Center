Name = input ("Enter your name:  ")
Age = input ("Enter your age  ")
sequences_input = input("Enter DNA sequences: ").upper()
motif = input("Enter motif to search for: ").upper()

g_count = sequences_input.count("G")
c_count = sequences_input.count("C")
total_GC = g_count + c_count
GC_percentage = (total_GC / len(sequences_input)) * 100 if sequences_input else 0

# Find positions of the motif (1-based indexing)
positions = []
start = 0
while True:
    pos = sequences_input.find(motif, start)
    if pos == -1:
        break
    positions.append(pos + 1)  # 1-based position
    start = pos + 1

# Annotate the sequence by marking motif positions
annotated_sequence = sequences_input
for pos in positions:
    # Insert markers around the motif (e.g., [motif])
    start = pos - 1
    end = start + len(motif)
    annotated_sequence = annotated_sequence[:start] + "[" + annotated_sequence[start:end] + "]" + annotated_sequence[end:]

print("                              " )
print(f"Name: {Name}")
print(f"Age :    {Age}")
print(f"The DNA sequence is: {sequences_input}")
print(f"Your motif search is: {motif}")
print(f"The length is: {len(sequences_input)}")
print(f"The GC content % is: {GC_percentage:.2f}%")
print(f"Motif positions (1-based): {positions}")
print(f"Annotated sequence: {annotated_sequence}")
print("                             ")


