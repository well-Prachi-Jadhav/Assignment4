with open("output.txt",'wt') as fh:
    con=input("Enter text to write to the file: ")
    fh.write(f"{con} \n")
    print("Data successfully written to output.txt.")
with open("output.txt",'at') as fh2:
    con2=input("Enter text to append to the file: ")
    fh2.write(con2)
    print("Data successfully appended to output.txt.")
print("Final content of the file")
with open("output.txt",'rt') as fh3:
     print(fh3.read())
