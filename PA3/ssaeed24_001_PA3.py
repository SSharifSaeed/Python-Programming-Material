'''
Honor Code Statement
Name: Your name here
Assignment: PA 3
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
#-------------------------------------------------------

#checks if the parking spot is empty full or neither
def empty_or_full(parking_lane, capacity): 
    count = 0
    for cars in parking_lane:
        print(cars)
        if cars == ' ':
            count += 1
    if parking_lane == []:
        return 'empty' 
    if capacity > len(parking_lane):
        if count == 0:    
            return 'neither'
    elif count > 0:
        return 'empty'
    else:
        return 'full'

    
# This checks if there is space for a car trying to park. if there is then it will insert that car in the list
def park_cars(parking_lane, capacity, cars_to_park):
    for car in cars_to_park:
        if len(parking_lane) < capacity:
            parking_lane.append(car)
    return parking_lane
    
#This retrieve the cars from the parking lot and it removes that car from the parking lot
def retrieve_cars(parking_lane, cars_to_retrieve):
    for car in cars_to_retrieve:
        if car in parking_lane:
            parking_lane.remove(car)
    return parking_lane 

# This checks to see if the car is in the parking lane if it is then its True if not then its False
def check_cars(parking_lane, cars_to_check):
    for car in cars_to_check:
        if len(parking_lane) > 0: 
            return False
        else:
            return True
        if car in parking_lane:
            validity = True
        else:
            return False
            break
    return validity 


#-------------------------------------------------------
# Task 2
#-------------------------------------------------------

#This brings the car to the front of the parking lane/ service lane
def swap_to_front(parking_lane, service_lane, car):
    if car in parking_lane:
        index = parking_lane.index(car)
        parking_lane.pop(index)
        parking_lane.insert(0,car)
    else:
        service_lane.pop(index)
        service_lane.insert(0,car)

    return parking_lane, service_lane







