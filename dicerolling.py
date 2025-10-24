import random

again = True

while again:
    print(random.randint(1 , 6))
    another_case = input("Wanna Roll ? : y/n :")
    if another_case.lower()== "y":
        continue
    else:
      break