# 1. Python Program to Add a Key-Value Pair to the Dictionary
def dict(di):
    n=int(input('Enter how many key-value pair'))
    for i in range(n):
        key=int(input('Enter Key='))
        value=input('Enter Value :')

        di.update({key:value})
    print(di)
di={1:'Python',2:'Java'}
dict(di)

