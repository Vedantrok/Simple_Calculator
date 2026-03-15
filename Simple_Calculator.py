def add(x,y): 
    return x+y
def substraction(x,y):
    return x-y
def multiplication(x,y):
    return x*y
def division(x,y):  return x/ y if y !=0 else "error"

choice = input("enter your choice for the opretion(1/2/3/4):-")
if choice in ('1','2','3','4'):
      num1=float(input("enter the first no."))
      num2=float(input("enter the second no."))

if choice=='1':
    print("The addition is:",add(num1,num2))
elif choice=='2':
    print("Substration is :",substraction(num1,num2))
elif choice=='3':
    print("Multipication is",multiplication(num1,num2))
elif choice=='4':
    print("division is :",division(num1,num2))


add(num1,num2)
substraction(num1,num2)
multiplication(num1,num2)
division(num1,num2)