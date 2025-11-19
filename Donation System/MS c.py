Name = input ("Enter your name:  ")
Age = input ("Enter your age  ")
Person1_input = input("Enter Person1 DNA: ").upper()
Person2_input = input("Enter Person2 DNA: ").upper()

Person1_dna = (Person1_input) 
Person2_dna = (Person2_input)  


# Combine DNA strings for GC calculation
combined_dna = Person1_input + Person2_input
# Count G and C in combined DNA
g_count = combined_dna.count("G")
c_count = combined_dna.count("C")
total_gc_count = g_count + c_count
# Calculate GC percentage
total_bases = len(combined_dna)
gc_percentage = (total_gc_count / total_bases * 100) if total_bases > 0 else 0



positions = []
start = 0
while True:
    pos = Person1_input.find(Person2_input, start)
    if pos == -1:
        break
    positions.append(pos + 1)  # 1-based position
    start = pos + 1

# Annotate the sequence by marking motif positions
annotated_sequence = Person1_input
for pos in positions:

    start_idx = pos - 1
    end_idx = start_idx + len(Person2_input)
  
    annotated_sequence = (
    annotated_sequence[:start_idx] + "[" + annotated_sequence[start_idx:end_idx] + "]" + annotated_sequence[end_idx:] )

print("                              " )
print(f"Name: {Name}")
print(f"Age :    {Age}")
print("                            ")
print("Person1 DNA : ", Person1_dna)
print("Person2 DNA : ", Person2_dna)
print("                              ")
print(f"You are searching for : {Person2_input}")
print(f"The length is: {len(Person1_input)}")
print(f"The GC content % is: {gc_percentage:.2f}%")
print(f"Match positions (1-based): {positions}")
print(f"annotated sequence: {annotated_sequence}")
print("                             ")


if Person1_dna == Person2_dna:
  print("THE DNA MATCHES")
else:
  print("TEH DNA DOES NOT MATCH")
