import pickle
class Student():
    def __init__(self,name,marks):
        self.name=name
        self.marks=marks
    def getName(self):
        return self.name
    def setName(self,name):
        self.name=name
    def getMarks(self):
        return self.marks
    def setMarks(self,marks):
        self.marks=marks
    def __str__(self):
        return f'Name={self.name} MArks={self.marks}'
    def display(self):
        print(f'Name={self.name} marks={self.marks}')

o1=Student('Vishu',96)
o2=Student('Sai',92)
o3=Student('Sahil',95)
o1.display()
o2.display()
o3.display()

li=[o1,o2,o3]
for i in range(len(li)):
    for j in range(len(li)-1):
        if li[j].getMarks()>li[j+1].getMarks():
            li[j],li[j+1]=li[j+1],li[j]
# print(str(li))
li=[o1,o2,o3]
for i in range(len(li)):
    for j in range(len(li)-1):
        if li[j].getMarks()>li[j+1].getMarks():
            li[j],li[j+1]=li[j+1],li[j]
with open('stu.txt','wb+') as f:

    for i in li:
        pickle.dump(i,f)
    f.seek(0)
    for i in range(len(li)):
        d=pickle.load(f)
        print(str(d))

    


