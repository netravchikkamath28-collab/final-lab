import sys
if len(sys.argv)<4
print("usage: python milk_payment.py<farmer_name> <quantity><price>")
sys.exit(1)
name=sys.argv[1]
quantity=float(sys.argv[2]
price=float(sys.argv[3])
payment =quantity*price
print("farmers name:"name)
print("milk quantity:"quantity)
print("milk price:"price)
