def first_last_name(number_list):
    print("given list ", number_list)

    first_name = number_list(0)
    last_name = number_list(-1)

    if first_name == last_name:
        return True
    else:
        return False
    
first_list = [ 10, 30 ,60 ,50 ,70 ,20]
print(first_last_name(first_list))

last_list = [ 24, 27 ,35 ,63, 36, 37]
print(first_last_name(last_list))