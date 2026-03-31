#import CSv and os 
import csv
import os

#make file name be the link to the csv file 
file_name = "students.csv"

#make a class for students 
class Student:
    #define init with self name student id and make grades be none 
    def __init__(self, name, student_id, grades=None):
        #make every thing inside the parenthesis be equals itself 
        self.name = name
        self.student_id = student_id
        #but if grades have value use it, but if not the make an empty list
        self.grades = grades if grades else []

    #Make a funtion for adding grades 
    def add_grade(self, grade):
        #if the grade is in between 0 and 100 then append it to the grade line 
        if 0 <= grade <= 100:
            self.grades.append(grade)
            #return true
            return True
        #else return falese 
        else:
            return False

    #make a funtion for 
    def avarage(self):
        #if there is nothing in grades then return none 
        if not self.grades:
            return None
        #return the math for the avarage 
        return sum(self.grades) / len(self.grades)

    #make a funting for letter grade 
    def letter_grade(self):
        #make avarage the avarage 
        avg = self.avarage()
        #if the avarage is none and print 
        if avg is None:
            return "There is nothing to show"
        #elif the avarage is more than 90 the return A
        elif avg >= 90:
            return "A"
        #elif avarage more or equal 80 return B
        elif avg >= 80:
            return "B"
        #elif avarage is grater than 70 return c 
        elif avg >= 70:
            return "C"
        #elif avarage is grater than 60 return D
        elif avg >= 60:
            return "D"
        #else return F
        else:
            return "F"

    # make a funtion for displaying 
    def display(self):
        avg = self.avarage()
        #make avarage be one decimal
        avg_str = f"{avg:.1f}" if avg else "None"
        #and print the things acording to where they go 
        print(f"Name: {self.name}")
        print(f"ID: {self.student_id}")
        print(f"Grades: {self.grades if self.grades else 'None yet'}")
        print(f"Average: {avg_str}")
        print(f"Letter: {self.letter_grade()}")


#make a class for gradebook 
class GradeBook:
    #defing init 
    def __init__(self):
        #make student an empty library 
        self.students = []
        #make self load from csv 
        self.load_from_csv()

    #define add student 
    def add_student(self, name, student_id):
        #and append to the student name and student id 
        self.students.append(Student(name, student_id))
        #and save the csv 
        self.save_to_csv()

    #define find student
    def find_student(self, student_id):
        #for s in self student if student is equal student id, return s 
        for s in self.students:
            if s.student_id == student_id:
                return s
        #return none 
        return None

    #define show all student
    def show_all_students(self):
        #if there is nothing in the students list then print no students found 
        if not self.students:
            print("No students found.")
            return
        #make a loop and make avarage print everything in a line in bewteen 
        for s in self.students:
            avg = s.avarage()
            avg_str = f"{avg:.1f}" if avg else "None"
            print(f"{s.student_id} | {s.name} | Avg: {avg_str} | Grade: {s.letter_grade()}")
    #make a funtion for class summery
    def class_summary(self):
        #make total 0 and count 0
        total = 0
        count = 0
        all_grades = []

        # collect all grades
        for student in self.students:
            all_grades.extend(student.grades)
        #if not all grades are aviliable the print no grades available 
        if not all_grades:
            print("No grades available.")
            return
        #make the higest and lowest be the max and min
        highest = max(all_grades)
        lowest = min(all_grades)
        #print the highest and lowest grade
        print(f"Highest Grade: {highest}")
        print(f"Lowest Grade: {lowest}")
        #make a loop and if avarage is nothing the add avarage to total and add one to count
        for s in self.students:
            avg = s.avarage()
            if avg is not None:
                total += avg
                count += 1
        #if count is 0 then print the is no grades yet
        if count == 0:
            print("No grades yet.")
        #else print the class average
        else:
            print(f"Class Average: {total / count:.1f}")

    #make a funtion to save csv
    def save_to_csv(self):
        #open file name and write, also make a newline as file 
        with open(file_name, "w", newline="") as file:
            #make writer be csv writer file
            writer = csv.writer(file)
            #write row with name student id and grades
            writer.writerow(["name", "student_id", "grades"])
            #make a loop to writerow with the name student id and grades
            for s in self.students:
                grades_str = ",".join(map(str, s.grades))
                writer.writerow([s.name, s.student_id, grades_str])
    #make load from csv funtion
    def load_from_csv(self):
        #if there is no os past in file name, return 
        if not os.path.exists(file_name):
            return
        #open file name and read it as file 
        with open(file_name, "r") as file:
            #make reader be csv dictreader to the file 
            reader = csv.DictReader(file)
            #make a loop be grade an empty dictionary 
            for row in reader:
                grades = []
                #if grades not empty split by comma turn each into numberstore as list
                if row["grades"]:
                    grades = list(map(float, row["grades"].split(",")))
                #make student from data
                student = Student(row["name"], row["student_id"], grades)
                #add to student list
                self.students.append(student)


#make a funtion for main 
def main():
    #make gradebook be the class gradebook 
    gradebook = GradeBook()

    #make a while loop and print the welcome and the choice 
    while True:
        print("Welcome to the grade calculator ")
        print("1: Add Student\n2: Add Grade\n3: View Student\n4 View All\n5: Class Summary\n6: Exit")
        #make chioce be an input
        choice = input("Choose: ")
        #if choice is 1 the let name and sid be the input accoding to the name 
        if choice == "1":
            name = input("Students name: ")
            sid = input("ID number: ")
            gradebook.add_student(name, sid)
            print("Saved!")
        #elfi choice is 2 then make sid be the input student id 
        elif choice == "2":
            sid = input("Student ID: ")
            student = gradebook.find_student(sid)
            #if students exits make gade be an input
            if student:
                try:
                    grade = float(input("Grade: "))
                    #if sutdent add gade then save it and print safed 
                    if student.add_grade(grade):
                        gradebook.save_to_csv()
                        print("Saved!")
                    #else print print invalid grade
                    else:
                        print("Invalid grade.")
                #except print enter a number
                except:
                    print("Enter a number.")
            #else print not found
            else:
                print("Not found.")
        #elif choice is 3 make sid be an input of the school id
        elif choice == "3":
            sid = input("Student ID: ")
            #make student be gradebook and find student 
            student = gradebook.find_student(sid)
            #if student is found then display student
            if student:
                student.display()
            #else print not found
            else:
                print("Not found.")
        #elif choice is 4 call the show all students
        elif choice == "4":
            gradebook.show_all_students()
        #elif chioce is 5 then call the class summary 
        elif choice == "5":
            gradebook.class_summary()
        #elif choice is 6 print goodbye and break 
        elif choice == "6":
            print("Goodbye!")
            break
        #else print select an actual option and continue
        else:
            print("Please select again")
            continue
#call main 
main()