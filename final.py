import sys

name=sys.argv[1]
quantity=float(sys.argv[2])
price=float(sys.argv[3])
payment =quantity*price
print("farmers name:",name)
print("milk quantity:",quantity)
print("milk price:",price)
print("total payment:",payment)
