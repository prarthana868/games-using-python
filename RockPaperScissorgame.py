p1=input("enter a one person choice:")
p2=input("enter a second person choice:")
if p1=='r'and p2=='s':
    print("p1 win")
elif p1=='s'and p2=='r':
    print("p2 win")
if p1=='p'and p2=='s':
    print("p2 win")
elif p1=='s'and p2=='p':
    print("p1 win")
if p1=='r' and p2=='p':
    print("p2 win")
elif p1=='p' and P2=='r':
    print("p1 win")
elif(p1==p2):
    print("draw")
else:
    print("invalid value")
