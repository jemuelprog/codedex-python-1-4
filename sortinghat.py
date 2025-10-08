gryffindor = 0
ravenclaw = 0
hufflepuff = 0
slytherin = 0

print("Q1) Do you like Dawn or Dusk?")
print(f"1) Dawn")
print(f"2) Dusk")
q1 = int(input("Answer: "))
if q1 == 1:
    gryffindor += 1
    ravenclaw += 1
elif q1 == 2:
    hufflepuff += 1
    slytherin += 1
else:
    print("Wrong input.")

print()
print("When I’m dead, I want people to remember me as:")
print(f"1) The Good")
print(f"2) The Great")
print(f"3) The Wise")
print(f"4) The Bold")
q2 = int(input("Answer: "))

if q2 == 1:
    hufflepuff += 2
elif q2 == 2:
    slytherin += 2
elif q2 == 3:
    ravenclaw += 2
elif q2 == 4:
    gryffindor += 2
else:
    print("Wrong input.")

print()
print("Which kind of instrument most pleases your ear?")
print(f"1) The violin")
print(f"2) The trumpet")
print(f"3) The piano")
print(f"4) The drum")
q3 = int(input("Answer: "))
if q3 == 1:
    slytherin += 4
elif q3 == 2:
    hufflepuff += 4
elif q3 == 3:
    ravenclaw += 4
elif q3 == 4:
    gryffindor += 4
else:
    print("Wrong input.")

print()
if gryffindor > ravenclaw and hufflepuff and slytherin:
  print("Gryffindor")
elif ravenclaw > hufflepuff and slytherin:
  print("Ravenclaw")
elif hufflepuff >  slytherin:
  print("Hufflepuff")
else:
  print("Slitherin")