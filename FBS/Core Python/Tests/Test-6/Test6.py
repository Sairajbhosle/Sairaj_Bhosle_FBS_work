from abc import ABC, abstractmethod
class Vehicle(ABC):
    def __init__(self,persons):
        self.persons=persons
    @abstractmethod
    def calculate_toll(self):
        pass


class twoWheeler(Vehicle):
    def calculate_toll(self):
        toll=20

        if self.persons>2:
            toll+=(self.persons-2)*10
        return toll
    
class threeWheeler(Vehicle):
    def calculate_toll(self):
        toll=30

        if self.persons>3:
            toll+=(self.persons-3)*20
        return toll

class fourWheeler(Vehicle):
    def calculate_toll(self):
        toll=40

        if self.persons>4:
            toll+=(self.persons-4)*40
        return toll
    
class heavyVehicle(Vehicle):
    def calculate_toll(self):
        toll=60

        if self.persons>3:
            toll+=(self.persons-6)*100
        return toll


class main():
    while True:
        print('1 Two wheeler :')
        print('2 Three wheeler :')
        print('3 Four wheeler :')
        print('4 Heavy vechiles :')
        print('5 Exit :')

        ch=int(input('ENTER Choice :'))
        
        if ch==1:
            persons=int(input('Enter No of persons :'))
            obj=twoWheeler(persons)
        elif ch == 2:
            persons = int(input("Enter number of persons: "))
            obj = threeWheeler(persons)

        elif ch == 3:
            persons = int(input("Enter number of persons: "))
            obj = fourWheeler(persons)

        elif ch == 4:
            persons = int(input("Enter number of persons: "))
            obj = heavyVehicle(persons)

        elif ch == 5:
            print("Thank you")
            break
        else:
            print('Invalid Input....!')
            continue
        print('Total toll to pay :',obj.calculate_toll())
if __name__ == "__main__":
    main()




