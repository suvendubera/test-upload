def myfunction(number):
    print("this number", number)

    first_num = str(number)
    last_num = first_num[::-1]

    if first_num == last_num:
        print(f"number {number} is palindrome number")
    else:
        print(f"number {number} is not palindrome number")

myfunction(23451)            
