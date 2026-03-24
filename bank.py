import mysql.connector
import random

# -------------------------------------- DATABASE CONNECTIVITY --------------------------------------

mydb = mysql.connector.connect(
    host="localhost",
    user="root",
    password="",
    database="python"
)

d = mydb.cursor()

# -------------------------------------- DESIGN FUNCTION --------------------------------------------

def line():
    print("=" * 60)

def table_header():
    line()
    print(f"{'AC NO':<10}{'NAME':<20}{'BALANCE':<15}")
    line()

# -------------------------------------- CHOICE FUNCTION --------------------------------------------

def choise():
    print("\n")
    line()
    print("1  -> CREATE NEW ACCOUNT")
    print("2  -> CHECK BALANCE")
    print("3  -> WITHDRAW")
    print("4  -> DEPOSIT")
    print("5  -> DELETE ACCOUNT")
    print("6  -> ACCOUNT FULL DETAILS")
    print("7  -> EXIT")
    line()
    return int(input("ENTER YOUR CHOICE ---> "))

# -------------------------------------- MAIN OPERATION MENU ----------------------------------------

def operation():
    while True:
        choice = choise()

        if choice == 1:
            new_account()
        elif choice == 2:
            check_bal()
        elif choice == 3:
            withdraw()
        elif choice == 4:
            deposit()
        elif choice == 5:
            ac_delet()
        elif choice == 6:
            account_detail()
        elif choice == 7:
            print("\nThank You for Using Bank of Python 🙏")
            break
        else:
            print("Invalid Choice ❌")

# -------------------------------------- NEW ACCOUNT -----------------------------------------------

def new_account():
    while True:
        ac_number = random.randint(1001, 10000)
        d.execute("SELECT ac_no FROM bank WHERE ac_no = %s", (ac_number,))
        if not d.fetchone():
            break

    name = input("Enter Your Name: ")
    balance = float(input("Minimum Deposit 5000 rupees first time: "))

    d.execute("INSERT INTO bank (ac_no, name, bal) VALUES (%s, %s, %s)",
              (ac_number, name, balance))
    mydb.commit()

    line()
    print("Account Created Successfully ✅")
    d.execute("SELECT * FROM bank where ac_no = %s",(ac_number ,))
    records = d.fetchall()

    if not records:
        print("No Accounts Found ❌")
        return

    table_header()
    print()
    for row in records:
        print(f"{row[0]:<10}{row[1]:<20}{row[2]:<15}")
        
    line()

# -------------------------------------- BALANCE CHECK ---------------------------------------------

def check_bal():
    ac_number = int(input("Enter Account Number: "))
    d.execute("SELECT bal FROM bank WHERE ac_no = %s", (ac_number,))
    result = d.fetchone()

    if result:
        line()
        print("Current Balance:", result[0])
        line()
    else:
        print("Account Not Found ❌")

# -------------------------------------- WITHDRAW ---------------------------------------------------

def withdraw():
    ac_number = int(input("Enter Account Number: "))
    d.execute("SELECT bal FROM bank WHERE ac_no = %s", (ac_number,))
    result = d.fetchone()

    if not result:
        print("Account Not Found ❌")
        return

    rupee = float(input("Enter Withdraw Amount: "))

    if rupee > result[0]:
        print("Insufficient Balance ❌")
        return

    d.execute("UPDATE bank SET bal = bal - %s WHERE ac_no = %s",
              (rupee, ac_number))
    mydb.commit()

    print("Withdrawal Successful ✅")

# -------------------------------------- DEPOSIT ----------------------------------------------------

def deposit():
    ac_number = int(input("Enter Account Number: "))
    d.execute("SELECT bal FROM bank WHERE ac_no = %s", (ac_number,))
    result = d.fetchone()

    if not result:
        print("Account Not Found ❌")
        return

    rupee = float(input("Enter Deposit Amount: "))

    if rupee <= 0:
        print("Invalid Amount ❌")
        return

    d.execute("UPDATE bank SET bal = bal + %s WHERE ac_no = %s",
              (rupee, ac_number))
    mydb.commit()

    print("Deposit Successful ✅")

# -------------------------------------- DELETE ACCOUNT --------------------------------------------

def ac_delet():
    ac_number = int(input("Enter Account Number: "))
    d.execute("SELECT * FROM bank WHERE ac_no = %s", (ac_number,))
    result = d.fetchone()

    if not result:
        print("Account Not Found ❌")
        return

    confirm = input("Are you sure? (yes/no): ")
    if confirm.lower() == "yes":
        d.execute("DELETE FROM bank WHERE ac_no = %s", (ac_number,))
        mydb.commit()
        print("Account Deleted Successfully ✅")
    else:
        print("Deletion Cancelled")

# -------------------------------------- ACCOUNT FULL DETAILS --------------------------------------

def account_detail():
    ac_number = int(input("Enter Your Acount NUmber :"))
    d.execute("SELECT * FROM bank where ac_no = %s",(ac_number ,))
    records = d.fetchall()

    if not records:
        print("No Accounts Found ❌")
        return

    table_header()
    print()
    for row in records:
        print(f"{row[0]:<10}{row[1]:<20}{row[2]:<15}")
    line()

# -------------------------------------- MAIN -------------------------------------------------------

print("\n")
line()
print("        WELCOME TO BANK OF PYTHON")
line()

operation()

