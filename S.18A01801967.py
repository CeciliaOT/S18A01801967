print ("Your bucket list")
items= ["Bread", "Toilet paper", "Grapes", "Pencils"]
purchased= [True, False, True, False]

print ("You must purchased:")
for i in range (len(items)):
    if not purchased[i]:
        print (items [i])

for i in range (len (items)):
    if not purchased [1]:
        answer=input (f"You already bought {items [i]}?  (yes/no): ")
if answer.lower ()== "yes":
    purchased[i]= True
print ("Must buy:")
for i in range (len(items)):
    if not purchased [i]:
        print (items[i])


           




