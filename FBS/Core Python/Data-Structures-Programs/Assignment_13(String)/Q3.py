# Python Program to Check if a Given Key Exists in a Dictionary or Not
def dict(di):
    n=int(input('Enter Key to Check :'))
    for key in di:
        if(n==key):
            print('Key Present')
            break
    else:
        print('Key not present in Dictionary')
        
di={1:'A',2:'B',3:'C'}
dict(di)