s='My name is Sairaj and My friend name is Sahil and Vishu'
words=s.split()
d={}
for w in words:
    if w in d:
        d[w]+=1
    else:
        d[w]=1
print(d)

