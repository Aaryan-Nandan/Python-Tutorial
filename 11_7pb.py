class Vector:
    def __init__(self, components):
        self.components = components

    def __add__(self, other):
        # Vector addition
        if len(self.components) != len(other.components):
            raise ValueError("Vectors must have the same dimensions for addition")
        result = [a + b for a, b in zip(self.components, other.components)]
        return Vector(result)

    def __mul__(self, other):
        # Dot product
        if len(self.components) != len(other.components):
            raise ValueError("Vectors must have the same dimensions for dot product")
        return sum(a * b for a, b in zip(self.components, other.components))

    def __repr__(self):
        return f"Vector({self.components})"
    
    # def __len__(self):
    #     return len(self.vector)


# Example usage:
v1 = Vector([1, 2, 3])
v2 = Vector([4, 5, 6])

print("v1 + v2 =", v1 + v2)   # Vector addition
print("v1 * v2 =", v1 * v2)   # Dot product
# print(len(Vector))
