'''
-------------------------------------------------------------------------------
Name: <your name>
Partner name: <first and last name of your partner> 
Assignment: Lab 3
Due Date: 6/8
-------------------------------------------------------------------------------
Honor Code Statement: I received no assistance on this assignment that
violates the ethical guidelines set forth by the professor and class syllabus.
-------------------------------------------------------------------------------
Comments and Assumptions:
    Use operators such as +,-,*,/,**,etc. as needed
    The following data types and their casting functions may be used: int, float, str
    You may NOT import any modules (such as Math)
    You may NOT use any other programming element that has not been covered in class
-------------------------------------------------------------------------------
'''


#Partner A -- write area_of_base function here
def area_of_base(square_length):
    area_of_square = square_length * square_length
    area_of_square = round(area_of_square,4)
    return area_of_square

#Partner B -- write area_of_side function here
def area_of_side(base,height):
    area_of_triangle = (1/2)*base*height
    area_of_triangle = round(area_of_triangle,4)
    return area_of_triangle

#Write pyramid_surface_area function to calculate surface area of pyramid here
def pyramid_surface_area(base_length,slant):
    Surface_area = area_of_base(base_length) + (area_of_side(base_length,slant)*4)
    Surface_area = round(Surface_area,4)
    return Surface_area

#Write pyramid_volume function to calculate the volume of the pyramid and any other functions you make here
def pyramid_volume(base, pyramid_height):
    Volume = (1/3)* area_of_base(base) * pyramid_height
    Volume = round(Volume,4)
    return Volume 
    
