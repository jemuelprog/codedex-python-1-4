eweight = float(input("What your Earth weight? "))

print("1) Mercury")
print("2) Venus")
print("3) Mars")
print("4) Jupiter")
print("5) Saturn")
print("6) Uranus")
print("7) Neptune")
planetnumber = int(input("Whats the planet number? "))
planetweight = 0

if planetnumber == 1:
  planetweight = 0.38
elif planetnumber == 2:
  planetweight = 0.91
elif planetnumber == 3:
  planetweight = 0.38
elif planetnumber == 4:
  planetweight = 2.53
elif planetnumber == 5:
  planetweight = 1.07
elif planetnumber == 6:
  planetweight = 0.89
elif planetnumber == 7:
  planetweight = 1.14
else:
  print("Invalid planet number")

destinationweight = eweight * planetweight
print(f"Your destination weight is {destinationweight}")