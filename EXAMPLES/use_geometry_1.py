import sys
import alpha.mathlib.geometry as geometry  # find geometry.py

circle = geometry.circle_area(8)
print(f"{circle = }")

rectangle = geometry.rectangle_area(10, 12)
print(f"{rectangle = }")

square = geometry.square_area(7.9)
print(f"{square = }")

# module search sequence
# 1. current folder
# 2. folders in PYTHONPATH environment variable
# 3. predefined folders from installation folder ("lib" folders)

for path in sys.path:
    print(path)
