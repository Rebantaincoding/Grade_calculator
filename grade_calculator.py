#class definition
class result:
 #function defintion
 def show_result(self,n):
    #Invalid condition check
    if n>100 or n<0:
        print("Invalid Marks")
        return 
    #Condition for grade A
    if n>=90 and n<=100:
        print(f"Marks: {n}/100")
        print("Grade: A")
        print("Message: Outstanding perfomrance")
        return
    #Condition for grade B
    elif n>=80 and n<90:
        print(f"Marks: {n}/100")
        print("Grade: B")
        print("Message: Very Good!Keep it up!")
        return
    #Condition for grade C
    elif n>=70 and n<80:
        print(f"Marks: {n}/100")
        print("Grade: C")
        print("Message: Good!Keep improving!")
        return 
    #Condition for grade D
    elif n>=60 and n<70:
        print(f"Marks: {n}/100")
        print("Grade: D")
        print("Message: Study Harder! Needs improvement!")
        return 
    #Condition for grade F
    else:
        print(f"Marks: {n}/100")
        print("Grade: F")
        print("Message: Poor performance!")
        return
#object creation
r=result() 
#taking user input
print("Enter student name")
name=input()
print("Enter marks(0-100)")
number=int(input())
#show results
print(f"RESULT FOR {name}!!!!")
r.show_result(number)