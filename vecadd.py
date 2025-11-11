# vecadd.py
# Program to input two vectors and print their dot product

v1 = list(map(int, input("Enter first vector (space separated): ").split()))
v2 = list(map(int, input("Enter second vector (space separated): ").split()))

dot_product = sum(a * b for a, b in zip(v1, v2))
print("Dot product:", dot_product)

print("friend error")
print("conflict should be here")
print("i modify the this file and also here")
print("i am modifing (dhanraj) vecadd.py file")
