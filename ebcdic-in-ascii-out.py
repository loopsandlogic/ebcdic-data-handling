file_directory = "/Users/pulastya/Downloads/"
input_file = file_directory + "employees.ebc"
output_file = file_directory + "employees.txt"

with open(input_file, "rb") as f_in, open(output_file, "w", encoding="utf-8") as f_out:
    for line in f_in:
        # Decode from EBCDIC (cp037 is common for IBM US)
        f_out.write(line.decode("cp037"))
