# 6. Python Program to Multiply All the Items in a Dictionary
def dict(di):
    mul=1
    for val in di:
        mul*=di[val]
    print(mul)

di={1:10,2:20}
dict(di)