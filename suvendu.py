# function that accepts two integer numbers

def multiplecetion_or_sum(num1,num2):
    product = num1*num2

    if product <= 1000:
        return product
    else:
        return num1 + num2
result = multiplecetion_or_sum(20, 30)
print("the result is :",result)

result = multiplecetion_or_sum(40, 30)
print("the result is :",result)
