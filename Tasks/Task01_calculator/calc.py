print("Welcome To My Calculator Program")

num1=float(input("Enter your First Number :"))      
opreation=input("Choose Your Opreation  (+,-,*,/) = ")
num2=float(input("Enter your second Number :"))

if opreation=="+":
    Sum=num1+num2
    print(num1,"+",num2,"=",Sum)



elif opreation=="-":
    Sum=num1-num2
    print(num1,"-",num2,"=",Sum)
    

elif opreation=="*":
    Sum=num1*num2
    print(num1,"*",num2,"=",Sum)


elif opreation=="/":
 if num2!=0:
    Sum=num1/num2
    print(num1,"/",num2,"=",Sum)
    

 else:
  print( "Error : Cannot Divide by Zero")


else:
     print("Error : Invaid opreatio = ", opreation )