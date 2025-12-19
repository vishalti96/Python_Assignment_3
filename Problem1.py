n = int(input("Enter a number to get factorial: "))
#Using recursion
def factorial(num):
    if num==0 or num==1:
        return 1
    else:
        return num * factorial(num-1)
print("Using recursion")
print(f"Factorial of {n} is {factorial(n)}.")

#Using Loop
fact = 1
display_n = n
while n>0:
    fact = fact * n
    n-=1
print("Using Loop")
print(f"Factorial of {display_n} is {fact}.")
