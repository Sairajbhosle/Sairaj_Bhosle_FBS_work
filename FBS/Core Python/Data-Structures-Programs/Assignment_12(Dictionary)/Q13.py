# 13. Python Program to count number of digits and letters in a string.
def dl(str):
    count=0
    count1=0
    count2=0
    for ele in str:
        if ele >= 'a' and ele <= 'z':
            count+=1
        elif ele >= 'A' and ele <= 'Z':
            count1+=1
        elif ele >='0' and ele<='9':
            count2+=1
    print('char=',count+count1)
    print('Digit=',count2)



str='1.Pyhton 2.Java'
dl(str)