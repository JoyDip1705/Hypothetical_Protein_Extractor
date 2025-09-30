🧬 FASTA File Filter: Extract Hypothetical Proteins

This Python script provides a simple utility for filtering protein sequences from a multi-sequence FASTA file. It specifically extracts and saves only those sequences whose headers contain the phrase "hypothetical protein" into a new output FASTA file.

✨ Features

    FASTA Parsing: Efficiently reads standard multi-sequence FASTA files line by line.

    Targeted Filtering: Identifies and isolates sequences based on the presence of the string "hypothetical protein" in their header lines (starting with >).

    Sequence Aggregation: Correctly joins multi-line sequences associated with the target header.

    Clean Output: Writes the extracted headers and their corresponding sequences to a new, dedicated output file in FASTA format.


🚀 How to Run

1. Requirements

You only need a standard Python 3 environment.

2. File Setup

    Save the Script: Save the provided code as a Python file (e.g., fasta_filter.py).

    Prepare Input: Ensure your input FASTA file (e.g., protein.faa) is accessible.

3. Configuration

Open the fasta_filter.py script and modify the file paths

4. Execution

Run the script from your terminal.


⚙️ Code Overview

The core logic resides in the extract_hypothetical_proteins function:

    It opens both the input and output files using the with open(...) context manager for safe file handling.

    A boolean flag, write_sequence, is used to track if the current sequence being read belongs to a "hypothetical protein."

    The script iterates through the input file line by line:

        If the line starts with >, it checks for the target phrase and sets the write_sequence flag accordingly. It also handles writing the previously collected sequence if the flag was set.

        If the flag is True, sequence lines are stripped of whitespace and appended to the sequence variable.

This approach ensures the script only holds one protein sequence in memory at a time, making it efficient for large genomic datasets.


📝 Example FASTA Format

Input (protein.faa):

Code snippet

>WP_001046182.1 hypothetical protein
MKKTAIAYASSTSAAGKKV
TTTAVASSSSSSTTT
>WP_001046183.1 RecName: Full=Peroxidase
MKKTAIAYASSTSAAGKKVTTTAVASSSSSSTTT
>WP_001046184.1 hypothetical protein
MKKTAIAYASSTSAAGKKVTTTAVASSSSSSTTT

Output (output_hypothetical_proteins.fasta):

Code snippet

>WP_001046182.1 hypothetical protein
MKKTAIAYASSTSAAGKKVTTTAVASSSSSSTTT
>WP_001046184.1 hypothetical protein
MKKTAIAYASSTSAAGKKVTTTAVASSSSSSTTT

