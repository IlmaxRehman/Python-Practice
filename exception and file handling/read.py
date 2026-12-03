with open("sample.txt", 'r') as file:
    count = file.readlines()
    print(len(count))