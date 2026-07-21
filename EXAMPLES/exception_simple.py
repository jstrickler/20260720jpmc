x = 5
y = "cheese"

try:  # Execute code that might have a problem
    # m = 5 / 0
    z = x + y
    print("Bottom of try")

except (TypeError, ZeroDivisionError) as err:    # Catch the expected error; assign error object to err
    print("Naughty programmer! ", err)

print("After try-except")  # Get here whether or not exception occurred
