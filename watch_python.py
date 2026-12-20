import time   #This python library is used to use a property of time

while True:
  print(time.strftime("%H:%M:%S"), end="\r")
  time.sleep(1)
