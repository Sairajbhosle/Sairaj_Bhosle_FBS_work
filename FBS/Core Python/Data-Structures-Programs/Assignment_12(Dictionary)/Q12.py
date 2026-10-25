# Python Program to count number of lowercase characters in a string.
def lowercase(str):
    count=0
    for ele in str:
        if ele >= 'a' and ele <= 'z' :
            count+=1
    print('Lowercase=',count)



str='Pyhton Java'
lowercase(str)