class Human:
    counter = 0
    def __init__(self, name, age, gender):
        self.name = name
        self.age = age
        self.gender = gender
        Human.counter += 1
 
    def show_info(self):
        return f"{self.name} is {self.age} years old"
   
    @staticmethod
    def show_data():
         return f" instance has been created {Human.counter} times"
     
     
    
human=Human("Izan",15,"M")
human2=Human("Izanaras",16,"M")
print(human)
print(human2)
print(Human.counter)