grocery = {}

while True :

    try :

        item = input().strip().lower()

        if item in grocery :

            grocery[item] += 1

        else :

            grocery[item] = 1

    except :

        break

for item in sorted(grocery) :

    print(grocery[item],item.upper())
    print(grocery[item],item.upper())