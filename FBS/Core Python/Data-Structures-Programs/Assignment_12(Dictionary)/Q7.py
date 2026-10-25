# Python Program to Calculate the Length of a String Without Using a
# Library Function
def lengths(str):
    count=0
    for ele in str:
        count+=1
    print(count)
str='Sairaj'
lengths(str)