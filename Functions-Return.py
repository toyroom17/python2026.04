import os
import time
def add(first, second):
  try:
    first = int(first)
    second = int(second)
    return first + second
  except ValueError:
    print("Please Enter A Number!")

    return

os.system("CLS")
print("This Will Add Together")
total = add(input("Enter First Number: "), input("Enter Second Number: "))

if not total == None:
  print(f"The Answer Is: {total}")
time.sleep(3)
os.system("CLS")