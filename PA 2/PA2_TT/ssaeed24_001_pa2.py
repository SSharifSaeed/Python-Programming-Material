'''
Honor Code Statement
Name: Your Sharif Saeed
Assignment: PA 2
Due Date: Deadline Date here
Honor Code Statement: I received no assistance on this assignment that
violates the ethical guidelines set forth by professor and class syllabus.

Comments and Assumptions: A note to the grader as to any problems or
uncompleted aspects of the assignment, as well as any assumptions.
You can write in N/A if you don’t have any comments/assumptions.

NOTE:   width of source code should be <=80 characters to be readable on-screen.
12345678901234567890123456789012345678901234567890123456789012345678901234567890
'''
#-------------------------------------------------------
# Task1

def gift_recommender (preference, budget):
    
    if preference is 'electronics' and budget <= 100:
        return 'gaming earbuds'
    elif preference is 'electronics' and budget > 100 or budget == 200:
        return 'headphone'
    elif preference is 'electonics' and budget > 200:
        return 'smart watch'
    elif preference is 'clothing' and budget <= 25:
        return 'tops'
    elif preference is 'clothing' and budget <= 50 and budget > 25:
        return 'jackets'
    elif preference is 'clothing' and budget <= 100 and budget > 50:
        return 'shoes'
    elif preference is 'clothing' and budget > 100:
        return 'suits'
    elif preference is 'jewelry' and budget < 500:
        return 'ring'
    elif preference is 'jewelry' and budget >= 500 and budget < 1000:
        return 'necklace'
    elif preference is 'jewelry' and budget >= 1000:
        return 'bracelet'
    else:
        return 'decorative gifts!'

#-------------------------------------------------------
# Task 2
#if student has zero in final then whole grade is zero
#if student has zero on midterm or mid term was not taken then final score is used
def calculate_student_score (PA, mid_term_exam, final_exam):
    score_1 = PA * 0.4
    if final_exam == 0:
        score_3 = 0.0
    else:
        score_3 = final_exam * 0.3
    if mid_term_exam == 0:
        score_2 = final_exam * 0.3
    else:
        score_2 = mid_term_exam * 0.3
    if final_exam == 0:
        total_score = 0.0
    else:
        total_score = score_1 + score_2 + score_3
    return total_score


def calculate_letter_grade (score):
    if score > 90:
        return 'A'
    elif score > 80 and score <= 90:
        return 'B'
    elif score > 70 and score <= 80:
        return 'C'
    elif score >= 60 and score <= 70:
        return 'D'
    elif score < 60:
        return 'F'
    

#-------------------------------------------------------    
# Task 3

def is_discount_applicable (age, is_military, major, gpa):
    if age >= 60:
        status_1 = True
    else:
        status_1 = False
    if is_military == True:
        status_2 = True
    else: 
        status_2 = False
    if major is 'CS' and gpa >= 3.7:
        status_3 = True
    else:
        status_3 = False
    if status_1 or status_2 or status_3 is True:
        Tstatus = True
    else:
        Tstatus = False
    return Tstatus
    

'''This function needs to call the 'is_discount_applicable' function 
in its body to calculate the final book price.'''
def book_price (age, is_military, major, gpa, book_category):
    
    if book_category is 'science' or book_category is 'fiction':
        price = 30
    elif book_category is 'novel' or book_category is 'horror':
        price = 20
    elif book_category is 'mystery':
        price = 10
    elif book_category is 'comic':
        price = 15
    else:
        price = 0
    qdisc = is_discount_applicable (age, is_military, major, gpa)
    if book_category is 'comic' or book_category is 'fiction' and qdisc is True:
        total_price = price - (price * 0.2)
    elif qdisc is True and book_category is 'novel':
        total_price = price - (price * 0.4)
    else:
        total_price = price
    
    return total_price 
    


