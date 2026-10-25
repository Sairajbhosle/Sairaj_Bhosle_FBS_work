# Python Program to Generate a Dictionary that Contains Numbers (between 1
# and n) in the Form (x,x*x).
def dict(di):
    n=int(input('Enter number upto where you want to print :'))
    for i in range(1,n+1):
        di[i]=i*i
      
    print(di)

    
di={}
dict(di)
