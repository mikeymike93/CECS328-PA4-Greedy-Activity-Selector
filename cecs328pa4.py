# Michael Sena

import csv

def maximize_activities(filename):
    activities = []

    with open(filename, "r", newline="") as file:
        reader = csv.reader(file)
        next(reader, None)

        for row in reader:
            if not row:
                continue
            #convert to total minutes and append to list as tuple
            start_time = row[1].split(":")
            finish_time = row[2].split(":")

            start_hour = int(start_time[0])
            start_minute = int(start_time[1])

            finish_hour = int(finish_time[0])
            finish_minute = int(finish_time[1])

            start = start_hour * 60 + start_minute
            finish = finish_hour * 60 + finish_minute

            activities.append((finish, start))

    #sort activities by finish time
    activities.sort()

    s = []
    f = []

    for activity in activities:
        s.append(activity[1])
        f.append(activity[0])

    #greedy activity selector
    n = len(s)

    if n == 0:
        print("Maximum activities: 0")
        return

    count = 1
    k = 0

    for m in range(1, n):
        if s[m] >= f[k]:
            count += 1
            k = m

    print(f"Maximum activities: {count}")