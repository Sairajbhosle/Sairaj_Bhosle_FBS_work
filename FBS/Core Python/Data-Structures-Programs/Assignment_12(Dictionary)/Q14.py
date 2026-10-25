# 14. Python Program to count the occurrences of each word in a string.
def occ(str):
    s=str.split()
 
    for ele in s:
        print(ele,s.count(ele))
    
str='Python is case sensitive and python is open source'
occ(str)