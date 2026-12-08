logs = open("log.txt", "r")
errors = open("Error.log", "w")
dates = []
error_dates = []
for line in logs:
    data = line.strip().split("/", 3)
    date = data[0]
    time = data[1]
    kind = data[2]
    message = data[3]
    if kind not in ["Error", "Info", "Warning"]:
        raise Exception("Invalid log type!")
    if kind == "Error":
        errors.write(line)
        error_dates.append(date)
    dates.append([date, kind])
logs.close()
errors.close()
day = input("Enter date: ")
error = 0
info = 0
warning = 0
for item in dates:
    if item[0] == day:
        if item[1] == "Error":
            error += 1
        elif item[1] == "Info":
            info += 1
        elif item[1] == "Warning":
            warning += 1
print("Error:", error)
print("Info:", info)
print("Warning:", warning)
if len(error_dates) > 0:
    most_errors = max(set(error_dates), key=error_dates.count)
    print("Most errors:", most_errors)
    print("Number of errors:", error_dates.count(most_errors))
else:
    print("No errors found!")