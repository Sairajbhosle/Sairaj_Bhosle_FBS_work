# Python Program to Form a New String where the First Character and
# the Last Character have been Exchanged
def exc(str):
    size=len(str)
    first=str[0]
    last=str[size-1]
    temp=last

    for i in range(1,size-1):
        temp+=str[i]
    temp+=first
    print(temp)
str=input('ENTER STRING :')
exc(str)
