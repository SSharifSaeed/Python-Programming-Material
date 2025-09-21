# Name: Sharif Saeed
# Programming Assignment 5

# This function clears empty strings in a nested list and returns a dictionary.
def clear_empty(list1):
    for i in list1:
        for n in i:
            for m in n:
                if m == '':
                    n.remove('')
    return list_to_dict(list1)

# Converts a list into a dictionary based on certain conditions.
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

# Updates the inventory based on restocking items.
def update_inventory(inventory={}, restock=[]):
    dictrestock = clear_empty(restock)
    keys_to_add = []  # List to store keys to be added after iteration
    for key in inventory:
        if key in dictrestock:
            # Update inventory based on restocked items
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
            else:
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

# Merges an inventory tuple with a new inventory dictionary.
def merge_inventory(inventory_tuple, new_invdict={}):
    for item in inventory_tuple:
        name, details = item[0], item[1:]
        new_invdict[name] = details
    updated_inventory = update_inventory(new_invdict)
    return updated_inventory

# Updates the products information in the inventory based on new product details.
def products_info(products, details, newproduct=None):
    inventory_tuple = []
    for i in range(len(products)):
        name = products[i]
        info = details[i]
        if newproduct and newproduct[i]:
            info[0].extend(newproduct[i][0])
            info[1][0] += newproduct[i][1][0]
            if newproduct[i][1][1]:
                info[1][1] = newproduct[i][1][1]
        inventory_tuple.append([name] + info)
    return merge_inventory(tuple(inventory_tuple))

# Finds the sum of digits in a number using a recursive function.
def digits_summation(number):
    def recursive_sum(num, prev):
        if num == 0:
            return prev
        else:
            digit = num % 10
            return recursive_sum(num // 10, prev + digit)
    return recursive_sum(number, 0)

# Counts the occurrences of vowels in a string and returns a dictionary.
def vowel_counts(input_str, output=None):
    vowel_list = 'a', 'e', 'i', 'o', 'u', 'A', 'E', 'I', 'O', 'U'
    if not output:
        output = {}
    if len(input_str) == 0:
        return output
    if not input_str:
        output = {}
        return output
    if input_str[0] in vowel_list:
        if input_str[0] not in output:
            output[input_str[0]] = 1
        elif input_str[0] in output:
            output[input_str[0]] += 1
    return vowel_counts(input_str[1:], output)



