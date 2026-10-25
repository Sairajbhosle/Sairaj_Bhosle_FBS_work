# Python Program to Remove the Characters of Odd Index Values in a
# String
def odd(str):
    temp=''
    for i in range(len(str)):
        if(i%2!=0):
            pass
        else:
            temp+=str[i]
    print(temp)
            
str='Python is High Level Lang'
odd(str)