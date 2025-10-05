print ("Schedule of temperatures during the week")
temperatures=[15,19,22,25,30,35,40]

avgTemperature=sum(temperatures)/len(temperatures)

print ("The average Temperature is", avgTemperature)
for temperature in temperatures:
    if temperature>=avgTemperature:
        print (temperature, "Is above average")
    else:
        print (temperature,"Is below average")
        

