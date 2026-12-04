class Rectangle:
    def __init__(self, length: int, width: int):
        self.length = length
        self.width = width
    def __iter__(self):
        return iter([
            {'length': self.length},
            {'width': self.width}
           ])
rect = Rectangle(2,4)
# Iteration
for i in rect:
    print(i)