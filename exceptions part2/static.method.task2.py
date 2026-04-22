#Create a class to calculate the area of geometric shapes. 
# The class should provide functionality for calculating the area of a triangle using various formulas, 
# the area of a rectangle, the area of a square, the area of a rhombus. Class methods for calculating the area should be implemented with static methods. The class should also count the number of calculations and return that value using a static method.
 
class Geometry:

    counter = 0
    def __init__(self, base, height, length, width):
        self.base = base
        self.height = height
        self.length = length
        self.width = width
        Geometry.counter += 1

    def triangle(self):
        return 0.5 * self.base * self.height

    def rectangle(self):
        
        return self.length * self.width

    @staticmethod
    def show_data():
        return Geometry.counter


g = Geometry(10,5,4,6)
g2 = Geometry(11,6,4,6)

print(g.triangle())
print(g.rectangle())
print(g2.triangle())
print(g2.rectangle())


print("Calculations:", Geometry.show_data())