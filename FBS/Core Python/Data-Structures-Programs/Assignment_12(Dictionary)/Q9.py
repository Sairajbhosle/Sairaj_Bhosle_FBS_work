# Python Program to Calculate the Number of Words and the Number of
# Characters Present in a String
def wc(str):
    s=str.split()
    print(len(s))
    count=0
    for ele in str:
        if ele!=' ':
            count+=1
    print('Count Of Character =',count)

str='Pyhton is interpreted lang'
wc(str)