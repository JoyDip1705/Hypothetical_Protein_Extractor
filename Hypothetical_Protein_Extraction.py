def extract_hypothetical_proteins(input_fasta, output_fasta):
    with open(input_fasta, 'r') as infile, open(output_fasta, 'w') as outfile:
        write_sequence = False
        sequence = ""

        for line in infile:
            if line.startswith('>'):
                # If we were writing a sequence and encounter a new header, write the previous sequence
                if write_sequence:
                    outfile.write(sequence + '\n')
                    sequence = ""  # Reset the sequence for the next protein

                # Check if the header contains "hypothetical protein"
                if "hypothetical protein" in line:
                    outfile.write(line)  # Write the header
                    write_sequence = True  # Set flag to write the sequence
                else:
                    write_sequence = False  # Reset flag if not a hypothetical protein
            elif write_sequence:
                sequence += line.strip()  # Append the sequence lines

        # Write the last sequence if it was a hypothetical protein
        if write_sequence:
            outfile.write(sequence + '\n')

# Replace 'input.fasta' with the path to your input FASTA file
# Replace 'output_hypothetical_proteins.fasta' with the desired output file name
input_fasta_path = "C:/Users/Joy/Desktop/ncbi_dataset/ncbi_dataset/data/GCF_048593215.1/protein.faa"
output_fasta_path = "C:/Users/Joy/Desktop/output_hypothetical_proteins.fasta"

extract_hypothetical_proteins(input_fasta_path, output_fasta_path)
print(f'Hypothetical proteins have been extracted to {output_fasta_path}.')