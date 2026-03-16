income = 300000
tax = 0

if income <= 10000:
    tax = 0

elif income <= 20000:
    tax = (income - 10000) * 10 / 100

else:
    tax = 0 + (10000 * 10 / 100)

    tax += (income - 20000) * 20 / 100

print(tax)

# ========================================================

for n in range(1, 11):
    for i in range(1, 11):
        
        print(n * i , end="\t")

    print("\n")    
    