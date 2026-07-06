import pandas as pd
class std:
    def __init__(self, na, rol, tel, eng, math):
        self.name=na
        self.rollno=rol
        self.telugu=tel
        self.english=eng
        self.maths=math
    def display(self):
        print(f"Student Name: {self.name}, Rollno: {self.rollno}\n Marks Obtained\n Telugu: {self.telugu}, English: {self.english}, Maths: {self.maths}")
n=int(input("Enter Number of students:"))
students=[]
for i in range(n):
    print("Enter Student Details:\n")
    na=input("Name: ")
    rol=int(input("Roll No: "))
    print("Marks in Subjects:\n")
    tel=int(input("Telugu: "))
    eng=int(input("English: "))
    math=int(input("Maths: "))
    students.append(std(na,rol,tel,eng,math))
stud_data = [{"Name": s.name,"Roll No": s.rollno,"Telugu": s.telugu,"English":s.english,"Maths": s.maths}for s in students]
print("Student Details")
df=pd.DataFrame(stud_data)
print(df)


