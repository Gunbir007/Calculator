def inp():
    a = float(input("Enter number 1: "))
    b = float(input("Enter number 2: "))
    return a,b

k=0
while(k == 0):
    operation = input("Enter Operation ( + , - , x , / ) [1 to exit]: ")
    
    if operation not in "x""+""-""/""1":
        print("Enter Valid Operation")

    if(operation == "1"):
        k=1
        break
    if(operation == "/"):
        a = float(input("Enter numerator: "))
        b = float(input("Enter denominator: "))
        if(b==0):
            print("Not Defined")
        else:
            print(f"{a} / {b} = {a/b}")
    else:        
        if (operation == "+"):
            a,b=inp()
            print(f"{a} + {b} = {a+b}")
        elif(operation == "-"):
            a,b=inp()
            print(f"{a} - {b} = {a-b}")
        elif(operation == "x"):
            a,b=inp()
            print(f"{a} x {b} = {a*b}")