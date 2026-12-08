class student:
    def __init__(self,name,age,course,maths,python,ai):
        self.name = name
        self.age = age
        self.course = course
        self.maths = maths
        self.python = python
        self.ai = ai

    def display(self):
        total = self.maths + self.python + self.ai
        average = total / 3

        #student details
        print("Name:", self.name)
        print("Age:", self.age)
        print("Course:", self.course)
        print("Total Marks:", total)
        print("Average Marks:", average) 

        #pass or fail
        if self.maths >= 40 and self.python >= 40 and self.ai >= 40:
            print("Result: PASS")
        else:
            print("Result: FAIL")

        #grade
        if average >= 90:
            print("Grade: A+")
        elif average >= 80:
            print("Grade: A")
        elif average >= 70:
            print("Grade: B")
        elif average >= 60:
            print("Grade: C")
        else:
            print("Grade: D")

#user input
name = input("Enter student name: ")
age = int(input("Enter age: "))
course = input("Enter course: ")
 
maths = int(input("Enter Maths marks: "))
python = int(input("Enter Python marks: "))
ai = int(input("Enter AI marks: "))

student1 = student(name, age, course, maths, python, ai)
student1.display()