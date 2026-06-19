months = [
    "January",
    "February",
    "March",
    "April",
    "May",
    "June",
    "July",
    "August",
    "September",
    "October",
    "November",
    "December"
]

while True :

    date = input("Date: ").strip()

    try :

        month, day, year = date.split("/")
        month = int(month)
        day = int(day)
        year = int(year)

        if 1 <= month <= 12 and 1 <= day <= 31 :

            print(f"{year:04}-{month:02}-{day:02}")
            break

    except :

        pass

    try :

        part1, year = date.split(", ")
        month_str, day = part1.split(" ")
        day = int(day)
        
        if month_str in months and 1 <= day <= 31 :

            month = months.index(month_str) + 1
            print(f"{int(year):04}-{month:02}-{day:02}")
            break

    except :

        pass