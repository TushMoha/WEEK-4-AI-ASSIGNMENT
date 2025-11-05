# write a function to sort a list of dictionaries by a given key
#Manual implementation of code 
def sort_dict_list_manual (data, key): 
    n=len(data)
    for i in range (n):
        for j in range(0, n - i - 1):
            if data[j][key] > data[j + 1][key]:
                data[j], data[j + 1] = data[j + 1], data[j]
    return data


#AI Suggested code:
def sort_dict_list_ai(data, key):
    return sorted(data, key=lambda x: x[key]) 