# Python Program to Sum All the Items in a Dictionary
def dict(di):
    sum=0
    for val in di:
        sum+=di[val]
    print(sum)

di={1:10,2:20}
dict(di)