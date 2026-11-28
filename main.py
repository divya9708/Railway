
# Railway Fare and Reservation Calculator

def calculate_fare(distance, rate):
    return distance * rate


def calculate_concession(fare, age):

    if age < 5:
        concession = 100
    elif age <= 11:
        concession = 50
    elif age >= 60:
        concession = 40
    else:
        concession = 0

    discount = fare * concession / 100
    return discount


def calculate_cancellation(fare):
    penalty = fare * 20 / 100
    return penalty


def main():

    print("RAILWAY FARE AND RESERVATION CALCULATOR")

    distance = float(input("Enter journey distance in km: "))

    if distance <= 0:
        print("Invalid journey distance.")
        return

    print("\nTravel Classes")
    print("1. Sleeper - Rs. 1 per km")
    print("2. AC 3 Tier - Rs. 2 per km")
    print("3. AC 2 Tier - Rs. 3 per km")
    print("4. AC First Class - Rs. 5 per km")

    choice = int(input("Select travel class (1-4): "))

    if choice == 1:
        rate = 1
        class_name = "Sleeper"
    elif choice == 2:
        rate = 2
        class_name = "AC 3 Tier"
    elif choice == 3:
        rate = 3
        class_name = "AC 2 Tier"
    elif choice == 4:
        rate = 5
        class_name = "AC First Class"
    else:
        print("Invalid travel class.")
        return

    passengers = int(input("\nEnter number of passengers: "))

    if passengers <= 0:
        print("Invalid passenger count.")
        return

    total_amount = 0

    for i in range(passengers):

        print("\nPassenger", i + 1)

        name = input("Enter passenger name: ")
        age = int(input("Enter passenger age: "))

        if age < 0:
            print("Invalid age.")
            return

        base_fare = calculate_fare(distance, rate)

        discount = calculate_concession(base_fare, age)

        reservation_fee = 50

        final_fare = base_fare - discount + reservation_fee

        print("\nPassenger Name:", name)
        print("Travel Class:", class_name)
        print("Base Fare:", base_fare)
        print("Age Concession:", discount)
        print("Reservation Fee:", reservation_fee)
        print("Final Fare:", final_fare)

        total_amount = total_amount + final_fare

    print("\n===== TOTAL RESERVATION DETAILS =====")

    print("Number of Passengers:", passengers)
    print("Total Reservation Amount:", total_amount)

    print("\nCancellation Option")
    cancel = input("Do you want to calculate cancellation penalty? (yes/no): ")

    if cancel.lower() == "yes":

        penalty = calculate_cancellation(total_amount)

        refund = total_amount - penalty

        print("Cancellation Penalty:", penalty)
        print("Refund Amount:", refund)

    else:
        print("Reservation confirmed.")

    print("\nThank you for using Railway Calculator.")


if __name__ == "__main__":
    main()
