n1=int(input("enter the 1st number:"))
n2=int(input("enter the 2nd number:"))
op=input("enter the operator:")
match(op):
  case"+":
    print(f"{n1} '+' {n2} '=' {n1+n2}")
  case"-":
    print(f"{n1} '-' {n2} '=' {n1-n2}")
  case"*":
    print(f"{n1} '*' {n2} '=' {n1*n2}")
  case"/":
    print(f"{n1} '/' {n2} '=' {n1/n2}")
  case"%":
    print(f"{n1} '%' {n2} '=' {n1%n2}")
  case"**":
    print(f"{n1} '**' {n2} '=' {n1 **n2}" )
  case _:
    print("invalid operator")