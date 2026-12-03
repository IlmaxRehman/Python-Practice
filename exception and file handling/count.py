with open("sample.txt", 'r') as file:
    line = file.read()
    word = line.split()
    print(len(word))