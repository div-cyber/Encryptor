def calmean(a,b):
  mean=(a+b)/2
  print(mean)
  
def greatest(a,b):
  if a>b:
    print(a," is greater")
  else:
    print(b," is greater")

x=int(input("enter the 1st number:"))
y=int(input("enter the 2nd number:"))
calmean(x,y)
greatest(x,y)