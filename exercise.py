def payment():
    try:

        hours = int(input("Enter hours : "))
        rate = float(input("Enter rate : "))
        if hours > 40:
            over_time = hours - 40
            over_rate = rate * 1.5
            pay = (40 * rate) + (over_time * over_rate)
        else:
            pay = hours * rate
        return pay
    except:
        print("Error, please enter numeric input")

pay = payment()
print("Pay : ", pay)
