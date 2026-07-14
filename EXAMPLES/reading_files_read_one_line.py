FILE_PATH = '../DATA/mary.txt'

with open(FILE_PATH) as mary_in:
    first_line = mary_in.readline()
    print(f"{first_line = }")
    
    second_line = mary_in.readline()
    print(f"{second_line = }")
    
