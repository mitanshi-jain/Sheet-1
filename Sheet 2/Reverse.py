A = int(input("Enter a number: "))
o = A
r = 0
while A > 0:
   d = A % 10
   r = r * 10 + d
   A //= 10
if o == r:
   print("Yes")
else:
   print("No")