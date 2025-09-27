# Operadores booleanos 
from variable import x, y, z

print(f'valor de x: {x}')
print(f'valor de y: {y}')


print(f'Es x mayor que y: {x > y}')  # mayor que
print(f'Es x menor que y: {x < y}')  # menor que
print(f'Es x mayor o igual que y: {x >= y}') # mayor o igual que
print(x <= y) # menor o igual que
print(x == y) # igual que
print(x != y) # diferente que
print(x is y) # es identico a
print(x is not y) # no es identico a
print(x < y and x == z) # y logico
print(x < y or x == z)  # o logico
print(not(x < y or x == z)) # negacion

