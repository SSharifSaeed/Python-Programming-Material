#Name: Sharif Saeed 
#Insert your header comment here


#when using for loop do for i in inventory to get the key of the dictionary. but to get the key and value you can you for i,n in inventory.item() to get both values NOTE: the n variable here will have the whole value for the dictionary
#can use -2 to put value into the 2nd to last position of the value index 


'''--------------------------------------test----------------------------------------------------'''
'''
def merge_inventory(inventory_tuple, new_inventory_dict):
    inventory = {}
    
    for item in inventory_tuple:
        name = item[0]
        inventory[name] = [item[1], item[2]]

    for key, value in new_inventory_dict.items():
        if key in inventory:
            inventory[key][1][0] += value[1][0]
        else:
            inventory[key] = [value[0], value[1]]

    return update_inventory(inventory)
    

def update_inventory(inventory, inventory_updates=None):
    if inventory_updates is None:
        return inventory
    for update in inventory_updates:
        product_name,product_info = update[0],update[1:]
        if product_name in inventory:
            inventory[product_name][0].extend(product_info[0])
            inventory[product_name][1][0] += product_info[1][0]
            if product_info[1][1]:
                inventory[product_name][1][1] = product_info[1][1]
        else:
            inventory[product_name] = product_info
    return inventory



    
    
def clear_empty(list1):
    for i in list1:
        for n in i:
            for m in n:
                if m == '':
                    n.remove('')
    return list_to_dict(list1)

def list_to_dict(lst):
    dict_restock = {}
    if type(lst) is dict:
        dict_restock = lst
    elif type(lst) is list:
        for i in lst:
            if len(i) > 2:
                key = i[0]
                valuef = [i[1], i[2]]
                dict_restock[key] = valuef
            else:
                key, value = i[0], i[1]
                dict_restock[key] = value
    return dict_restock    

 
def update_inventory(inventory={}, restock=[]):
    dictrestock = clear_empty(restock)
    keys_to_add = []  # List to store keys to be added after iteration
    for key in inventory:
        if key in dictrestock:
            x = inventory[key]
            y = dictrestock[key]
            x1 = x[0]
            y1 = y[0][0]
            x1.insert(-1, y1)
            if len(y[1]) > 1:
                x2 = x[1]
                del x2[1]
                y3 = y[1][1]
                x2.insert(1, y3)
                adding_count = y[1][0] + x[1][0]
                x2.pop(0)
                x2.insert(-1, adding_count)
            elif isinstance(y[1][0], str):
                x2 = x[1]
                del x2[1]
                x2.insert(1, y[1][0])  # Assuming it's inserting at index 1
            else:  # not tested yet
                adding_count = y[1][0] + x[1][0]
                x2 = x[1]
                x2.insert(-1, adding_count)
                x2.pop(0)

    for key in dictrestock:
        if key not in inventory and key not in keys_to_add:
            keys_to_add.append(key)

    for key in keys_to_add:
        inventory[key] = dictrestock[key]

    return inventory
'''
'''-------------------------------------------------------------------------------------------------------------------------------'''



def clear_empty(list1):
    for i in list1:
        for n in i:
            for m in n:
                if m == '':
                    n.remove('')
    return list_to_dict(list1)

def list_to_dict(lst):
    dict_restock = {}
    if type(lst) is dict:
        dict_restock = lst
    elif type(lst) is list:
        for i in lst:
            if len(i) > 2:
                key = i[0]
                valuef = [i[1], i[2]]
                dict_restock[key] = valuef
            else:
                key, value = i[0], i[1]
                dict_restock[key] = value
    return dict_restock    

 
def update_inventory(inventory={}, restock=[]):
    dictrestock = clear_empty(restock)
    keys_to_add = []  # List to store keys to be added after iteration
    for key in inventory:
        if key in dictrestock:
            x = inventory[key]
            y = dictrestock[key]
            x1 = x[0]
            y1 = y[0][0]
            x1.insert(-1, y1)
            if len(y[1]) > 1:
                x2 = x[1]
                del x2[1]
                y3 = y[1][1]
                x2.insert(1, y3)
                adding_count = y[1][0] + x[1][0]
                x2.pop(0)
                x2.insert(-1, adding_count)
            elif isinstance(y[1][0], str):
                x2 = x[1]
                del x2[1]
                x2.insert(1, y[1][0])  # Assuming it's inserting at index 1
            else:  # not tested yet
                adding_count = y[1][0] + x[1][0]
                x2 = x[1]
                x2.insert(-1, adding_count)
                x2.pop(0)

    for key in dictrestock:
        if key not in inventory and key not in keys_to_add:
            keys_to_add.append(key)

    for key in keys_to_add:
        inventory[key] = dictrestock[key]

    return inventory
    
'''------------------------------------------------------------------------------------------------------------------'''



def merge_inventory(inventory_tuple, new_invdict={}):
    for item in inventory_tuple:
        name,details = item[0],item[1:]
        new_invdict[name] = details
    updated_inventory = update_inventory(new_invdict)
    return updated_inventory


def products_info(products,details,newproduct=None):
    inventory_tuple=[]
    for i in range(len(products)):
        name = products[i]
        info = details[i]
        if newproduct and newproduct[i]:
            info[0].extend(newproduct[i][0])
            info[1][0] += newproduct[i][1][0]
            if newproduct[i][1][1]:
                info[1][1]=newproduct[i][1][1]
        inventory_tuple.append([name]+info)
    return merge_inventory(tuple(inventory_tuple))
 
            
def digits_summation(number):
    def recursive_sum(num, prev):
        if num == 0:
            return prev
        else:
            digit = num % 10
            return recursive_sum(num // 10, prev + digit)
    return recursive_sum(number, 0)





'''
def vowel_counts(some_str, result=None):
    vowels = 'aeiouAEIOU'
    if result is None:
        result = {}
    if len(some_str) == 0:
        return result
    letter = some_str[0]
    if letter in vowels:
        if letter.lower() in result:
            result[letter.lower()] += 1
        else:
            result[letter.lower()] = 1
    return vowel_counts(some_str[1:], result)
'''

def vowel_counts(some_str, results=None):
    vowels = 'a','e','i','o','u','A','E','I','O','U'
    if not results:
        results = {}
    if len(some_str) == 0:
        return results
    if not some_str:
        results = {}
        return results
    if some_str[0] in vowels:
        if some_str[0] not in results:
            results[some_str[0]] = 1
        elif some_str[0] in results:
            results[some_str[0]] +=1
    return vowel_counts(some_str[1:],results)