num = int(input("enter a table number:"))
range_limit = int(input("enter a table range:"))

for i in range(1, range_limit +1):
    result = num * i
    if result > 50:
        print("Result exceeded 50. Loop stopped.")
        break
    
    if result % 2 == 0:
         print(f"{num} X {i} = {result} (even)")

    elif result % 2 != 0:
         print(f"{num} X {i} = {result} (odd)")
