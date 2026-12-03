def sum(*args):
    t = 0

    for num in args:
        t +=num
    return t

print(sum(12,5,6,4))
print(sum(2,5))