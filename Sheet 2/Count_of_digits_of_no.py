n = int(input("Enter the no.: "))
count = 0
temp = abs(n)   # in case user enters a negative number
while temp > 0:
    temp //= 10   # remove last digit
    count += 1

print(count)
