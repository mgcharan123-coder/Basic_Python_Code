class Rectangle:
    def __init__(self, width, height):
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

    def is_square(self):
        return self.width == self.height

    def __str__(self):
        return f"Rectangle ({self.width}, {self.height})"


if __name__ == "__main__":
    r = Rectangle(5, 10)
    print(r)
    print(f"Area: {r.area()}")
    print(f"Perimeter: {r.perimeter()}")
    print(f"Is Square: {r.is_square()}")
