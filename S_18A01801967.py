print ("Students at a highschool")
Students=["Scarlett","Christian","Natalia","Alonso","Giuliana", "Jorge"]
Grades=[90,85,50,35,100,20]


avg= (sum(Grades)/len(Grades))

failedStudentCount=0
failedStudents=[]
for grade in Grades:
       if grade <70:
           failedStudentCount=failedStudentCount +1
           
           failedStudents.append(Students[Grades.index(grade)])
print ("List of failed students")
print (failedStudents)           

passedStudents = len(Students)-failedStudentCount

percentage=(passedStudents / len(Students)) * 100
print ("Resutls" , percentage, "%")


print("Percentage of students that failed:")
print(failedStudentCount/ len (Students))




