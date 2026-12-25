import time
hours = 0
minutes = 0
seconds = 0 
while True:
    for hours in range (24):
        for minutes in range(60):
            for seconds in range(60):
                print (f"{hours}h : {minutes}m : {seconds}s")
                time.sleep(1)

