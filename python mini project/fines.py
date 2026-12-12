
import sqlite3

def connect_db():
    return sqlite3.connect("electricity.db")


def create_table():
    con = connect_db()
    cur = con.cursor()

    cur.execute("""
        CREATE TABLE IF NOT EXISTS bookings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            customer_name TEXT,
            visit_id INTEGER UNIQUE,
            visit_date TEXT,
            visit_time TEXT
        )
    """)

    con.commit()
    con.close()


def show_visits():
    con = connect_db()
    cur = con.cursor()

    with open("library.txt", "r") as file:
        for line in file:
            parts=line.strip().split(",")

            if len(parts)!=3:
                print("Invalid data:",repr(line))
                continue
            visit_id,date,time = parts

            cur.execute(
                "SELECT * FROM bookings WHERE visit_id=?",
                (visit_id,)
            )

            if cur.fetchone() is None:
                print(visit_id, date, time, "- Available")

    con.close()


def book_visit():
    name = input("Enter customer name: ")
    visit_id = input("Enter visit ID: ")

    try:
        with open("library.txt", "r") as file:
            for line in file:
                data = line.strip().split(",")

                if data[0] == visit_id:
                    con = connect_db()
                    cur = con.cursor()

                    cur.execute(
                        "INSERT INTO bookings "
                        "(customer_name, visit_id, visit_date, visit_time) "
                        "VALUES (?, ?, ?, ?)",
                        (name, int(visit_id), data[1], data[2])
                    )

                    con.commit()
                    con.close()

                    print("Booking successful!")
                    return

        print("Invalid visit ID!")

    except sqlite3.IntegrityError:
        print("Sorry! This inspection visit is already booked.")

    except sqlite3.Error as e:
        print("Database error:", e)


def view_bookings():
    name = input("Enter your customer name: ")

    con = connect_db()
    cur = con.cursor()

    cur.execute(
        "SELECT visit_id, visit_date, visit_time FROM bookings "
        "WHERE customer_name=?",
        (name,)
    )

    records = cur.fetchall()

    if records:
        for record in records:
            print("Visit ID:", record[0])
            print("Date:", record[1])
            print("Time:", record[2])
    else:
        print("No bookings found.")

    con.close()


create_table()
