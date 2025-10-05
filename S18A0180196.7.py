print ("Odd and even numbers")
numbers=[3,58,7,90,33,43,11,10]

even_numbers=[]
odd_numbers=[]

for num in numbers:
    if num % 2==0:
        even_numbers.append(num)
else:
    odd_numbers.append (num)

print ("Original list:", numbers)
print ("Even numbers:", even_numbers)
print ("Odd numbers:", odd_numbers)
