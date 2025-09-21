'''
-------------------------------------------------------------------------------
Name: <Sharif Saeed> 
Partner name: <first and last name of your partner> 
Assignment: Lab 12
-------------------------------------------------------------------------------
Honor Code Statement: I received no assistance on this assignment that
violates the ethical guidelines set forth by the professor and class syllabus.
-------------------------------------------------------------------------------
Comments and Assumptions:
   -You may use all operators, tools, and other Python statements covered during the
    semester thus far
    -You may NOT import any modules (such as Math)
    -You may NOT use any other programming element that has not been covered in class
-------------------------------------------------------------------------------
'''

#Part 1 -- Creating a Class 
class Employee:
    def __init__(self,name, job_title, starting_year, salary):
        self.name = name
        self.job_title = job_title
        self.starting_year = starting_year
        self.salary = salary
        
    def __str__(self):
        return f"{self.name} has worked at the company since {self.starting_year} as a {self.job_title} and currently has a salary of ${self.salary}."
        
    def get_name(self):
        return self.name
    def get_salary(self):
        return f"${self.salary}"


    
#Part 2 -- Using a Class 

def compare_salary(empl1,empl2):
    if empl1.salary > empl2.salary:
        return f"{empl1.name} earns more."
    elif empl2.salary > empl1.salary:
        return f"{empl2.name} earns more."
    else:
        return f"{empl1.name} and {empl2.name} earn the same salary." 
