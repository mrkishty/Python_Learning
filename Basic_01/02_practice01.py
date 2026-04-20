fuel = input("enter the fuel amount: ")
fuel = int(fuel)
capacity=50

if(fuel>=0 and fuel<=10):
    print("red")
elif(fuel>=capacity):
    print("full")      
elif(fuel>=11 and fuel<=20):
    print("yellow")
elif(fuel>=30):
    print("green")    
      
else:
    print("fuel indicator value is not valid")    