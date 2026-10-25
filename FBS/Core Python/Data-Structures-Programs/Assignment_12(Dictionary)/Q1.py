# Python Program to Replace all Occurrences of ‘a’ with $ in a String
str='Sairaj is good boy'
temp=''
for ele in str:
    if(ele=='a'):
        temp+='$'
    else:
        temp+=ele
print(temp)

        