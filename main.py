class GeomFigure:
    def __init__(self, name):
        self.name = name

class Circle(GeomFigure):
    def __init__(self, name, radius):
        super().__init__(name)
        self.radius = radius

    def area(self):
        return 3.14 * self.radius ** 2

    def perimeter(self):
        return 2 * 3.14 * self.radius

class Rectangle(GeomFigure):
    def __init__(self, name, width, height):
        super().__init__(name)
        self.width = width
        self.height = height

    def area(self):
        return self.width * self.height

    def perimeter(self):
        return 2 * (self.width + self.height)

class Triangle(GeomFigure):
    def __init__(self, name, a, b, c):
        super().__init__(name)
        self.a = a
        self.b = b
        self.c = c

    def area(self):
        p = (self.a + self.b + self.c) / 2
        return (p * (p - self.a) * (p - self.b) * (p - self.c)) ** 0.5

    def perimeter(self):
        return self.a + self.b + self.c

def calculate_figure(name, figure_type, *args):
    if figure_type == 'circle':
        return Circle(name, *args)
    elif figure_type == 'rectangle':
        return Rectangle(name, *args)
    elif figure_type == 'triangle':
        return Triangle(name, *args)
    else:
        raise ValueError('Invalid figure type')

def main():
    circle = calculate_figure('Circle', 'circle', 5)
    print(f'Yuzi: {circle.area()}')
    print(f'Perimetri: {circle.perimeter()}')

    rectangle = calculate_figure('Rectangle', 'rectangle', 4, 5)
    print(f'Yuzi: {rectangle.area()}')
    print(f'Perimetri: {rectangle.perimeter()}')

    triangle = calculate_figure('Triangle', 'triangle', 3, 4, 5)
    print(f'Yuzi: {triangle.area()}')
    print(f'Perimetri: {triangle.perimeter()}')

if __name__ == '__main__':
    main()