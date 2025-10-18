# Read EBCDIC and split fields using copybook field lengths
with open("/Users/pulastya/Documents/GitHub/Data/employees_with_copybook.ebc", "rb") as f:
    for line in f:
        text = line.decode("cp037").rstrip()
        emp_id = text[0:5].strip()
        name = text[5:20].strip()
        salary = text[20:28].strip()
        dept = text[28:38].strip()
        print(emp_id, name, salary, dept)

