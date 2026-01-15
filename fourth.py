numb1=int(input("enter the first number:"))
op=input("enter the operator (+,-,*,/):")
numb2=int(input("enter the second number:"))
if op=="+":
    print("Result",numb1+numb2)
elif op == "-":
    print("Result:",numb1-numb2)
elif op == "*":
    print("Result:",numb1*numb2)
elif op == "/":
    if numb2 != 0:
        print("Result:",numb1/numb2)
    else:
        print("Error: Division by zero")
else:
    print("Invalid operator")
