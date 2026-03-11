print("that is me pretending to be dev on github")
#a program that prompt users to enter 5 numbers and whether they need to toal that is initiallt 0.
for i in range(0,5):
    number = int(input("ENTER A NUMBER:"))
    for i in range(0,5): # to hold numbers while summing up them
      number += number
total = 0
ans = input("did you need to add to total?:")
if ans =="yes":
  total += number
else:
  total

print(total)