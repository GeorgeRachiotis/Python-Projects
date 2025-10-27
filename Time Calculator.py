#** start of main.py **

def add_time(start, duration, starting_day = ""):

    time_part, period = start.split() #e.g. "11:43 PM" becomes "11:43","PM"
    start_hour,start_minute = map(int,time_part.split(":")) #e.g. "11:43" becomes 11,43
    period = period.upper() #Ensure the period is "AM" or "PM"

    #Convert start time to minutes since midnight
    #We convert the 12-hour input into a 24-hour value (hour_24) and then to minutes.
    hour_24 = start_hour%12 #11%12=11,12%12=0,13%12=1 etc
    if period == "PM":
        hour_24 += 12 #11+12=23
    start_total_minutes = hour_24*60 + start_minute #e.g. 11:43 PM -> 23*60+43=1423 minutes

    #Parse duration and convert to total minutes
    dur_hours,dur_minutes = map(int,duration.split(":")) #e.g. duration is 24:23 and is then split to 24,23
    duration_total_minutes = dur_hours*60 + dur_minutes #24*60+23=1463 minutes

    #Add start minutes + duration minutes
    total_minutes = start_total_minutes + duration_total_minutes

    #Compute how many whole days passed and remainder minutes
    minutes_per_day = 24*60 #1440
    days_later = total_minutes // minutes_per_day
    remainder_minutes = total_minutes % minutes_per_day

    #Convert remainder minutes back to hour and minute (24-hour)
    final_hour_24 = remainder_minutes // 60
    final_minute = remainder_minutes % 60

    #Convert 24-hour time to 12-hour time with AM/PM
    if final_hour_24 == 0:
        final_hour = 12
        final_period = "AM"
    elif final_hour_24 == 12:
        final_hour = 12
        final_period = "PM"
    elif final_hour_24 > 12:
        final_hour = final_hour_24 - 12
        final_period = "PM"
    else:
        final_hour = final_hour_24
        final_period = "AM"

    #Format minute with a leading zero:
    minute_str = f"{final_minute:02d}"
    time_str = f"{final_hour}:{minute_str} {final_period}"

    #Weekday handling
    day_str = ''
    if starting_day:
        days_of_week = ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]
        starting_day = starting_day.strip().lower()
        # find index in days_of_week
        for i, d in enumerate(days_of_week):
            if d.lower() == starting_day:
                start_index = i
                break
        new_index = (start_index+days_later)%7
        day_str = ", " + days_of_week[new_index]

    #Building the "(next day)" / "(n days later)" part
    if days_later == 0:
        later_str = ""
    elif days_later == 1:
        later_str = " (next day)"
    else:
        later_str = f" ({days_later} days later)"
    
    #Combine everything
    new_time = time_str + day_str + later_str

    return new_time
    
print(add_time('3:30 PM', '2:12'))

#** end of main.py **

