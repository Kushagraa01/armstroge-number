number=int(input("input the number:"))

digit=len(str(number))

result =0
temp= number
while temp > 0:
   digits= temp % 10 
   result += digits ** digit
   temp //= 10 

if result == number:
   print (" it is an armstronge number" )
else:
   print(" it is not an armstronge number")
