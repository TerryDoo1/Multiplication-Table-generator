num_columns = int(input("how many columns must there be (integer)? "))
num_rows = int(input("how many rows must there be (integer)? "))

for i in range (1, num_rows+1):
    for j in range (i, i *  (num_columns+1), i):
        print(j, end = " ")
    print("")    
