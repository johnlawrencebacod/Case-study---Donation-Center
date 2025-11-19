Name = input ("Enter your name:  ")
Age = input ("Enter your age  ")
Person1_input = input("Enter Person1 DNA: ").upper()
Person2_input = input("Enter Person2 DNA: ").upper()



DNA= (Person1_input ,  Person2_input)
Sequence = DNA.count(DNA)


total_GC =  DNA
percentage = (total_GC / len(Sequence) )* 100 if DNA else 0


# Find positions of the motif (1-based indexing)
positions = []
start = 0
while True:
    pos = DNA.find(motif, start)
    if pos == -1:
        break
    positions.append(pos + 1)  # 1-based position
    start = pos + 1

# Annotate the sequence by marking motif positions
annotated_sequence = (Person1_input, Person1_input)
for pos in positions:
    # Insert markers around the motif (e.g., [motif])
    start = pos - 1
    end = start + len(person2_input)
    annotated_sequence = annotated_sequence[:start] + "[" + annotated_sequence[start:end] + "]" + annotated_sequence[end:]

print("                              " )
print(f"Name: {Name}")
print(f"Age :    {Age}")
print(f"Person 1: { Person1_input}")
print(f"Person 2: { Person2_input}")
print(f"Your motif search is: {motif}")
print(f"The length is: {len(DNA)}")
print(f"The GC content % is: {percentage:.2f}%")
print(f"Motif positions (1-based): {positions}")
print(f"Annotated sequence: {annotated_sequence}")
print("                             ")


if    Person2_input == Person2_input   :
        print("The DNA of two individuals is match")
else:
                    print("The DNA of two INdividuals does not match")
