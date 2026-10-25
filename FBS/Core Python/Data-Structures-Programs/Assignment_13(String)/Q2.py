# Python Program to Concatenate Two Dictionaries Into One
def dict(di1,di2):
    for key in di2:
        di1[key]=di2[key]
        print(di1)

    # di1.update(di2)
    # print(di1)

di1={1:'A',2:'B'}
di2={3:'C'}
dict(di1,di2)
