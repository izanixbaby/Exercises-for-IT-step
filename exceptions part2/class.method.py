#Implement a class Human. Class fields should store the following: full name, date of birth, contact number, city, country, home address. 
# Implement class methods for data input and output, 
# provide access to individual fields through class methods.

# Implement a class Human. Class fields should store the following:
#  full name, date of birth,  city, country,
# use class methods and display age in years
from datetime import datetime
 
class Human:
    def __init__(self, name, date_of_birth, city, country):
        self.name = name
        self.date_of_birth = date_of_birth #yyyy/mm/dd
        self.city = city
        self.country = country
 
 
    def showinfo(self):
        return f"name : {self.name} age : {self.date_of_birth} city : {self.city} country : {self.country} "
 
    @classmethod
    def info_data(cls, name, date_of_birth, city, country):
        # date_object = datetime.strptime(date_string, "%d %B, %Y")
        dob = datetime.strptime(date_of_birth, "%Y/%m/%d")
        today = datetime.now()
        age= today.year - dob.year
        return cls(name, age, city, country )
 
 
human = Human("john", "1990/07/23", "warsaw", "poland")
print(human.showinfo())
human1 = Human.info_data("john", "1990/07/23", "warsaw", "poland")
print(human1.showinfo())
 
#https://www.programiz.com/python-programming/datetime/strptime