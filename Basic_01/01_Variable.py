age = input("Enter Your Age: ")

age = int(age)
# num2=input("a 2nd num")
# sum=int(num1)/int(num2)

# print(sum)

if age >= 13 and age <=19:
    print('Teenager')
elif age > 100:
    print("Dead ................ RIP")
elif age > 19:
    print("Adult")
elif age >= 0 and age <=12:
    print('Child')
else:
    print("Enter a valid age")