import time
import sys


lyrics = [
    ("Talk to me, talk to me", 0.04, 0.5, 0.0), 
    ("Hm", 0.08, 1.5, 0.0),
    ("Talk to me, talk to me", 0.04, 0.5, 0.0),
    ("Hm", 0.08, 1.5, 0.0),                       

    ("Looks like we're making up for lost time", 0.05, 1.8, 0.0),
    ("Need you to spell it out for me", 0.05, 1.6, -0.3),  
    ("Bossa nova on all night", 0.06, 1.5, 0.0),
    ("It's like a type of alchemy", 0.06, 1.7, 0.0),
    ("Introduce me to your best friend", 0.05, 1.6, -0.2), 
    ("I can come and slot right in", 0.05, 1.6, 0.0),
    ("A satellite ain't even that far", 0.05, 1.7, 0.0),
    ("I, I kinda wonder where you are", 0.07, 2.2, 0.0),   

    ("Already know I can't leave it alone", 0.05, 2.0, 0.0),
    ("You're on my mind, mm", 0.06, 1.5, 0.0),
    ("Already gave you the time and the place", 0.05, 2.0, -0.4), 
    ("So, don't be shy", 0.07, 2.5, 0.0)  
]


for line, char_delay, line_pause, overlap in lyrics:
    for char in line:
        sys.stdout.write(char)
        sys.stdout.flush()
        time.sleep(char_delay)
    sys.stdout.write("\n")
    sys.stdout.flush()
    # Apply pause, adjusted by overlap (negative overlap = quicker entry)
    time.sleep(max(0, line_pause + overlap))
