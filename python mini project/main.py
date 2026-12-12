from fines import *
def main():
    while True:
        print("\nELECTRICITY BOARD")
        print("NEW CONNECTION VISIT BOOKING")
        print("1. Show Available Visits")
        print("2. Book an Inspection Visit")
        print("3. View My Bookings")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == "1":
            show_visits()

        elif choice == "2":
            book_visit()

        elif choice == "3":
            view_bookings()

        elif choice == "4":
            print("Thank you!")
            break

        else:
            print("Invalid choice!")

if __name__ == "__main__":
       main()