# Python Program to Remove the nth Index Character from a Non-Empty
# String
str='Sairaj is good boy'
n=int(input('Enter Index to Remove :'))
temp=''
for i in range(len(str)):
    if i==n:
        continue
    else:
        temp+=str[i]
print(temp)

