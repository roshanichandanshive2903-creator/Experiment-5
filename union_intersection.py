a = set(map(int, input("Set1: ").split()))
b = set(map(int, input("Set2: ").split()))

print("Union:", a | b)
print("Intersection:", a & b)
print("Difference:", a - b)