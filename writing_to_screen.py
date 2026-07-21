print("Hello, JPMC world")
print() # "\n"
print()
print("more output")

# print(obj1, obj2)
# print(str(obj1) + " " + str(obj2) + "\n")
x = 5
y = 22
print(x, y, end=" ")
print("after x and y")
print(x, y, sep="#")
print(x, y, sep=",")
print(x, y, sep=", ")
print(x, y, sep="")

temperature = 88
# "88\u00B0 degrees"
print(str(temperature) + "\u00B0", "F")
print(f"{temperature}\u00B0 F")

#  f"{variable}...{expr}...{expr}"
