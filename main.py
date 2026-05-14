class Vector:
    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __add__(self, other):
        return Vector(self.x + other.x, self.y + other.y)

    def __sub__(self, other):
        return Vector(self.x - other.x, self.y - other.y)

    def __mul__(self, other):
        return Vector(self.x * other, self.y * other)

    def __truediv__(self, other):
        if other == 0:
            raise ValueError("Division by zero")
        return Vector(self.x / other, self.y / other)

    def __abs__(self):
        return (self.x**2 + self.y**2)**0.5

    def __repr__(self):
        return f"Vector({self.x}, {self.y})"

class VectorOperations:
    def __init__(self):
        self.vectors = []

    def add_vector(self, vector):
        self.vectors.append(vector)

    def remove_vector(self, vector):
        if vector in self.vectors:
            self.vectors.remove(vector)

    def get_vectors(self):
        return self.vectors

    def calculate_magnitude(self, vector):
        return abs(vector)

    def calculate_dot_product(self, vector1, vector2):
        return vector1.x * vector2.x + vector1.y * vector2.y

    def calculate_cross_product(self, vector1, vector2):
        return vector1.x * vector2.y - vector1.y * vector2.x

vector1 = Vector(2, 3)
vector2 = Vector(4, 5)

vector_operations = VectorOperations()
vector_operations.add_vector(vector1)
vector_operations.add_vector(vector2)

vectors = vector_operations.get_vectors()

print(vector1 + vector2)
print(vector1 - vector2)
print(vector1 * 2)
print(vector1 / 2)
print(abs(vector1))
print(abs(vector2))

print(vector_operations.calculate_magnitude(vector1))
print(vector_operations.calculate_magnitude(vector2))
print(vector_operations.calculate_dot_product(vector1, vector2))
print(vector_operations.calculate_cross_product(vector1, vector2))

vector_operations.remove_vector(vector1)
print(vector_operations.get_vectors())