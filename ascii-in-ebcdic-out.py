file_directory = "/Users/pulastya/Downloads/"
output_file = file_directory + "employees_out.ebc"
input_file = file_directory + "employees.txt"

with open(input_file, "r") as f_in, open(output_file, "wb") as f_out:
    for line in f_in:
        # Encode in EBCDIC (cp037 is common for IBM US)
        f_out.write(line.encode("cp037"))
