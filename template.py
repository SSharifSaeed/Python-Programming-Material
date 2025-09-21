def weight_on_neptune(earth_weight):
    weight_neptune = earth_weight * 1.125
    
    return weight_neptune   # Change this value to your own result value


def travel_cost(miles):
    
    if miles <= 50:
        return 3
    elif miles > 50 and miles <= 100:
        return 6
    elif miles > 100 and miles < 500:
        return 8
    elif miles == 500 or miles <= 1000:
        return 10
    elif miles > 1000:
        return 12 
    
        
    


def positive_indices(some_list):
    
    for i in (some_list):
        count = 0
        llocation = []
        if i >= 0:
            number = count 
            llocation.append(number)
        count += 1
            
    return llocation   # Change this value to your own result value
