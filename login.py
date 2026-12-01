from datetime import datetime

logs = []

n = int(input("Enter number of logins: "))

for i in range(n):
    name = input("Enter username: ")
    time = input("Enter login time (2026-12-01 08:00): ")

    time = datetime.strptime(time, "%Y-%m-%d %H:%M")

    logs.append([name, time])


users = []

for item in logs:
    if item[0] not in users:
        users.append(item[0])


for user in users:

    times = []

    for item in logs:
        if item[0] == user:
            times.append(item[1])

    print("\nUsername:", user)
    print("Login count:", len(times))

    if len(times) == 1:
        print("Only one login")

    if len(times) > 3:
        times.sort()

        for i in range(len(times) - 1):
            difference = times[i + 1] - times[i]
            print("Time difference:", difference)


print("\nUnique users:", len(users))
print("Users:", users)