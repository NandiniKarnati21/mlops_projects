import torch

# Create tensors
a = torch.tensor([1, 2, 3])
b = torch.tensor([4, 5, 6])

# Add tensors
c = a + b

print("Tensor a:", a)
print("Tensor b:", b)
print("a + b =", c)

# Random matrix multiplication
x = torch.randn(3, 3)
y = torch.randn(3, 3)
z = x @ y  # matrix multiplication

print("\nRandom matrix x:\n", x)
print("Random matrix y:\n", y)
print("x @ y:\n", z)
