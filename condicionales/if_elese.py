from var_cond import x, y


if x > 5:
    print("x es mayor que 5")
else:
    print("x no es mayor que 5")

if y > 3:
    print("y es mayor que 3")
else:
    print("y no es mayor que 3")

if x + y > 10:
    print("la suma de x e y es mayor que 10")
elif x + y == 10:
    print("la suma de x e y es igual a 10")
elif x + y < 10:
    print("la suma de x e y es menor que 10")   
else:
    print("la suma de x e y no es mayor que 10")

if x > y:
    print("x es mayor que y")
elif x < y:
    print("x es menor que y")
else:
    print("x es igual a y")



