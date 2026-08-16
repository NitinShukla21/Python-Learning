# Arithmetic Operators
a = 10
b = 5
print(a + b)  # Addition
print(a - b)  # Subtraction
print(a * b)  # Multiplication
print(a / b)  # Division
print(a // b) # Floor Division
print(a % b)  # Modulus
print(a ** b) # Exponentiation



# Comparison Operators
x = 10
y = 5
print(x == y)  # Equal to
print(x != y)  # Not equal to
print(x > y)   # Greater than
print(x < y)   # Less than
print(x >= y)  # Greater than or equal to
print(x <= y)  # Less than or equal to



# assignment Operators
x = 10
x += 5  # Equivalent to x = x + 5
print(x)

y = 10
y -= 5  # Equivalent to y = y - 5
print(y)

z = 10
z *= 5  # Equivalent to z = z * 5
print(z)

w = 10
w /= 5  # Equivalent to w = w / 5
print(w)

p = 10
p //= 5  # Equivalent to p = p // 5
print(p)

q = 10
q %= 5  # Equivalent to q = q % 5
print(q)

r = 10
r **= 5  # Equivalent to r = r ** 5
print(r)



# Logical Operators
a = True
b = False
print(a and b)  # Logical AND
print(a or b)   # Logical OR
print(not a)    # Logical NOT



# Bitwise Operators
x = 10  # Binary: 1010
y = 6   # Binary: 0110
print(x & y)  # Bitwise AND
print(x | y)  # Bitwise OR
print(x ^ y)  # Bitwise XOR
print(~x)     # Bitwise NOT
print(x << 1) # Left shift
print(x >> 1) # Right shift



# Membership Operators
my_list = [1, 2, 3, 4, 5]
print(3 in my_list)     # True
print(6 not in my_list) # True



# Identity Operators
x = 10
y = 10
z = 5
print(x is y)  # True
print(x is z)  # False
print(x is not z)  # True