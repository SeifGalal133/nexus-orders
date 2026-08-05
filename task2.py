minutes = int(input("Enter test minutes: ")) 
seconds = int(input("Enter test seconds: "))
import time
while seconds >= 59:
    seconds=int(input("Seconds must be less than 59. Enter test seconds: "))
while minutes<0 or seconds<0:
    minutes = int(input("Minutes and seconds must be non-negative. Enter test minutes: ")) 
    seconds = int(input("Enter test seconds: "))
total_seconds = (minutes * 60) + seconds
while total_seconds >300:
    print("Test duration must be less than 5 minutes. Please enter a shorter duration.")
    minutes = int(input("Enter test minutes: ")) 
    seconds = int(input("Enter test seconds: "))
    while seconds >= 59:
        seconds=int(input("Seconds must be less than 59. Enter test seconds: "))
    while minutes<0 or seconds<0:
        minutes = int(input("Minutes and seconds must be non-negative. Enter test minutes: ")) 
        seconds = int(input("Enter test seconds: "))
    total_seconds = (minutes * 60) + seconds
while total_seconds > 0:
    if total_seconds > 30:
        status = "POWER ON"
    elif total_seconds > 10:
        status = "STABILIZING SYSTEM"
    else:
        status = "COOLDOWN PHASE | Do not touch"
    mins = total_seconds // 60
    secs = total_seconds % 60
    print(f"{status} | Remaining:   {mins}:{secs:02d}  ", end="\r", flush=True)
    total_seconds -= 1
    time.sleep(1)
print("\nPower test completed successfully.")