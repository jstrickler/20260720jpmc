def get_hello():
    return "Hello, world"

h = get_hello() 
print(f"{h = }")

def hello():
    print("Hello, world")
    # return None

h = hello()
print(f"{h = }")

def double(x):
    return x * 2

d = double(10)
print(f"{d = }")

x = 5
y = 8
result = x + double(y)
print(f"{result = }")
