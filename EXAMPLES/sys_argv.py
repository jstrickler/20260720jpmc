import sys

print(f"sys.argv: {sys.argv}\n")
print(f"{sys.argv = }")

print(f"{sys.argv[0] = }")

## this will fail if program called with no arguments ##
print(f"{sys.argv[1] = }")  # First command line argument

