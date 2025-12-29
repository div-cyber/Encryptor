n1=int(input("enter the number:"))
s=0
c=0
n=n1
while(n>0):
  c=c+1
  n=n//10

n=n1
while(n>0):
  r=n%10
  s=s+(r**c)
  n=n//10

if(n1==s):
  print(f"{n1} is armstrong number")
else:
  print(f"{n1} is not armstrong number")
