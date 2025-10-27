#** start of main.py **

class Rectangle:

    def __init__(self,width,height):
        self.width = width
        self.height = height

    # mutators
    def set_width(self,width):
        self.width = width

    def set_height(self,height):
        self.height = height

    # area, perimeter, diagonal
    def get_area(self):
        return self.width * self.height

    def get_perimeter(self):
        return 2 * self.width + 2 * self.height

    def get_diagonal(self):
        return (self.width ** 2 + self.height ** 2) ** 0.5

    # picture representation
    def get_picture(self):
        if self.width > 50 or self.height > 50:
            return "Too big for picture."
        line = "*" * self.width
        return (line + "\n") * self.height

    # how many times another shape fits inside (no rotation)
    def get_amount_inside(self, other):
        # integer times along width and height
        times_w = self.width // other.width
        times_h = self.height // other.height
        return times_w * times_h
    
    def __str__(self):
        return f"Rectangle(width={self.width}, height={self.height})"


class Square(Rectangle):

    def __init__(self, side):
        super().__init__(side, side)

    # set_side sets both width and height
    def set_side(self, side):
        self.width = side
        self.height = side

    # override set_width/height so square stays square
    def set_width(self, width):
        self.set_side(width)

    def set_height(self, height):
        self.set_side(height)

    def __str__(self):
        return f"Square(side={self.width})"

#Examples   
rectangle = Rectangle(10,6)
square = Square(5)
print(rectangle)
print(rectangle.get_area())
print(rectangle.get_diagonal())
print(rectangle.get_picture())
print(rectangle.get_amount_inside(square))

print("\n")
print(square)
print(square.get_area())
print(square.get_diagonal())
print(square.get_picture())
print(square.get_amount_inside(Rectangle(2,3)))
#** end of main.py **

