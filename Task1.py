try:
    with open("sample.txt","rt") as fh:
        contents=fh.read()
    print("Reading file contents:")
    print(contents)
except FileNotFoundError:
    print("The file 'sample.txt' was not found")
