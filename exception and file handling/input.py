with open("sample.txt", 'w') as file:
    line = file.write("Good things are coming...")
    print(line)

with open("sample.txt", 'r') as file:
    print(file.read())
    
    