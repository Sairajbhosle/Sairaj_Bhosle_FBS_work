# Python Program to find larger string without using built-in functions.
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