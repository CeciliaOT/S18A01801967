print ("Usernames")
usernames=["lucia567", "kathmi", "giuvan67", "apple20"]
print ("Actual usernames ", usernames)
new_username=input ("Insert a username:")
while new_username in usernames:
    print ("That user all ready exist. Try with other one")
    new_username=input ("Insert other username:")
    usernames.append(new_username)
    print ("Name of username added")
    print ("Updated list of usernames:", usernames)
