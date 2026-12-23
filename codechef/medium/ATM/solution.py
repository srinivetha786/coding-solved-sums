x,y=input().split()
x=int(x)
y=float(y)
transaction=0.50
balance=y-x-transaction
if (x%5==0) and (x+transaction<=y):
    print(f"{balance:.2f}")
else:
    print(f"{y:.2f}")