class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

    def info(self):
        print(self.width, "x", self.height,
              ": площа =", self.area(),
              ", периметр =", self.perimeter())


rectangle1 = Rectangle(5, 3)
rectangle2 = Rectangle(10, 4)

rectangle1.info()
rectangle2.info()
