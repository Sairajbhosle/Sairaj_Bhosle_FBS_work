# 10.Python Program to Take in Two Strings and Display the Larger String
# without Using Built-in Functions'
def large(str1,str2):
    count=0
    count1=0
    for i in range(len(str1)):
        count+=1
    for j in range(len(str2)):
        count+=1
    if(count>count1):
        print('Larger String =',str1)
    
str1='Python'
str2='Java'
large(str1,str2)