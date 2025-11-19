import random

# Function to generate a random DNA sequence of given length
def generate_dna(length):
    bases = ['A', 'T', 'C', 'G']
    return ''.join(random.choice(bases) for _ in range(length))

# Function to simulate alleles at a locus (two random bases)
def generate_allele():
    return random.choice(['A', 'T', 'C', 'G']), random.choice(['A', 'T', 'C', 'G'])

# Simulate a paternity test
def dna_paternity_test(num_loci=10, locus_length=5):
    print("Simulating DNA Paternity Test...")
    
    # Generate DNA for child and parents
    child_dna = [generate_allele() for _ in range(num_loci)]
    parent1_dna = [generate_allele() for _ in range(num_loci)]
    parent2_dna = [generate_allele() for _ in range(num_loci)]
    
    # For paternity, assume parent1 is the alleged father, parent2 is mother or other
    # In a real test, we'd check inheritance patterns, but here we simplify to matches
    
    matches_parent1 = 0
    matches_parent2 = 0
    
    for i in range(num_loci):
        child_alleles = set(child_dna[i])
        p1_alleles = set(parent1_dna[i])
        p2_alleles = set(parent2_dna[i])
        
        # Check if child's alleles could come from parent (simplified: at least one match)
        if child_alleles & p1_alleles:
            matches_parent1 += 1
        if child_alleles & p2_alleles:
            matches_parent2 += 1
    
    # Calculate percentages
    percent_p1 = (matches_parent1 / num_loci) * 100
    percent_p2 = (matches_parent2 / num_loci) * 100
    
    print(f"\nChild's DNA loci: {[child_dna[i] for i in range(num_loci)]}")
    print(f"Parent 1's DNA loci: {[parent1_dna[i] for i in range(num_loci)]}")
    print(f"Parent 2's DNA loci: {[parent2_dna[i] for i in range(num_loci)]}")
    
    print(f"\nMatch with Parent 1: {percent_p1:.1f}%")
    print(f"Match with Parent 2: {percent_p2:.1f}%")
    
    if percent_p1 > 80 and percent_p2 > 80:
        print("High match with both – inconclusive (could be siblings or shared DNA).")
    elif percent_p1 > 80:
        print("Likely Parent 1 is the biological parent.")
    elif percent_p2 > 80:
        print("Likely Parent 2 is the biological parent.")
    else:
        print("Low match with both – neither is likely the biological parent.")

# Run the test
dna_paternity_test()
