# DEFINE A CIRCLE CLASS TO CREATE CIRCLE WITH RADIUS R USING THE CONSTRUCTOR .DEFINE AREA() METHOD OF THE CLASS WHICH CALCULATES AREA OF CIRCLE . DEFINE A PERIMETER METHOD () OF CLASS WHICH ALLOWS U TO CALCULATE THE PERIMETER OF THE CIRCLE.

class Circle:
    def __init__(self,radius):
        self.radius = radius


    def area(self):
            return 3.14 * self.radius ** 2

    def perimeter(self):
            return 2 * 3.14 * self.radius

c1 = Circle(11)

print(c1.area())
print(c1.perimeter())