x = 5
y = 7
z = None

print(format(x,'08b'),"=",x)
print(format(y,'08b'),"=",y)
print()

# and 
print(format(x,'08b'),"=",x)
print(format(y,'08b'),"=",y)
print("------------ And")
print(format((x & y),'08b'),"=",(x & y))
print()

# or
print(format(x,'08b'),"=",x)
print(format(y,'08b'),"=",y)
print("------------ ^")
print(format((x ^ y),'08b'),"=",(x ^ y))
print()

# not 
print(format(x,'08b'),"=",x)
print("------------ Not")
# print(format((~x),'08b'),"=",(~x))
print(format((~x) & 0xFF, '08b'), "=", (~x) & 0xFF)
print()

# geser dikit ke kanan 
print(format(x,'08b'),"=",x)
print("------------ >>")
print(format((x >> 2) & 0xFF, '08b'), "=", (x >> 2) & 0xFF)
print()

# geser dikit ke kiri 
print(format(x,'08b'),"=",x)
print("------------ <<")
print(format((x << 2) & 0xFF, '08b'), "=", (x << 2) & 0xFF)
