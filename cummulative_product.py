def cummulative_product(list):
    result=[]
    product=1
    for num in list:
        product=product*num
        result.append(product)
    return result
print("Cummulative product is:",cummulative_product([1,2,3,4,5]))