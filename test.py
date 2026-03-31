try:
    add = int(input("enter number 1: "))
    add2 = int(input("add number2: "))
    print(f"{add} + {add2} = {add + add2}")
except Exception:
    print("An error had ocured")
else:
    print(f"it worked. here is the answer onemore time: {add + add2}")