def get_fraction() :
    
    while True :
        
        fraction = input("Fraction: ").strip()

        if "/" not in fraction :
            continue

        x, y = fraction.split("/")

        if not x.isdigit() and not y.isdigit() :
            continue

        x = int(x)
        y = int(y)

        if y == 0 :
            continue

        if x > y :
            continue

        return x, y


def calculate_percentage(x, y) :

    return round((x / y) * 100)


def print_gauge(percentage) :
    
    if percentage <= 1 :
        print("E")

    elif percentage >= 99 :
        print("F")

    else :
        print(f"{percentage}%")


def main() :
    
    x, y = get_fraction()
    percent = calculate_percentage(x, y)
    print_gauge(percent)

main()    