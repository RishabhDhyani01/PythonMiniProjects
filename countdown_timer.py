import time as t
countdown = int(input("enter the number : "))

print("\nCountdown starts now : ")

for i in range(countdown,0,-1):
    print(i)
    t.sleep(1)

print("WOHOOOO! HAPPY BIRTHDAY BRO") 