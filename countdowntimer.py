import time
start=int(input("Enter the number to start count down from:"))
print("\n-----------------Countdown starts---------------")
while start>0:
    print(start)
    time.sleep(2)
    start-=1
print("Countdown complete")    
