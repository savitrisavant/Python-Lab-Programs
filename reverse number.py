def reversed_list(list):
    rev=[]
    for i in range(len(list)-1,-1,-1):
        rev.append(list[i])
    return rev
print("Reversed list:",reversed_list([1,43,25,65,78]))