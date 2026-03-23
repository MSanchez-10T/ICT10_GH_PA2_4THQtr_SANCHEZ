#  Object Oriented Programming
from pyscript import display, document #type:ignore

'''
class Section:  # Creating the class
    def __init__(self, num, name, level, adviser):
        self.num = num  #attribute 
        self.name = name  #attribute
        self.level= level  #attribute
        self.adviser= adviser  #attribute


#  Instantiating an Object 
section1 = Section(24, 'Topaz', 10, 'Sir. Cortez')
section2 = Section(25, 'Sapphire,', 10, 'Sir. De Guzman')

display(f'{section1.level}-{section1.name} is part of Red Bulldogs!', target='output')
display(f'{section2.level}-{section2.name} is part of Green Hornets!', target='output') 

'''

class Dog:
    def __init__(self, breed, age, name, owner):  # parent class
        self.breed = breed
        self.age = age
        self.name = name
        self.owner = owner
'''
    def bark(self):  # creating a method
        display('Aw'*3, target='output')

dog1 = Dog('Shih tzu', 2, 'Teo', 'Bea')
dog1.bark()  # calling method
dog2= Dog('American Bully', 1, 'Mari', 'Skyler')

display(f'{dog1.name} is owned by {dog1.owner}', target='output')
display(f'{dog2.name} is owned by {dog2.owner}', target='output')

#  creating a child class
class GermanShepherd(Dog):  #child class
    pass 


dog1 =  GermanShepherd('German Shepherd', 10, 'Jack', 'Simran')
display(f'{dog1.name} is owned by {dog1.owner}', target='output')
'''
def dog_info(e):

    class Shih_tzu(Dog):
        pass
    breed = document.getElementById('input1').value
    age = document.getElementById('input2').value
    name = document.getElementById('input3').value
    owner = document.getElementById('input4').value
    dog1 = Shih_tzu(breed, age, name, owner)
    display(f'{dog1.name}, is {dog1.age} years old and is a {dog1.breed}, is owned by {dog1.owner}', target='output')
    

