print("=" * 40)
print("      WELCOME TO HOTEL PRINCE")
print("=" * 40)

# name = input("Enter Customer Name : ")
# mobile = input("Enter Mobile Number : ")

menu = {
    1: ("Dal Tadka Haff", 70),
    2: ("Dal Tadka Full",140),
    3: ("Dal Makhni Haff",90),
    4: ("Dal Makhni Full",170),
    5: ("Sed Bhagi Haff",80),
    6: ("Sed Bhagi Full", 150),
    7: ("Khadi Paneer Haff",140),
    8: ("Khadi Paneer Full",260),
    9: ("Khadi Haff",70),
    10: ("Khadi Full",130),
    11: ("Rice Haff",40),
    12: ("Rice Full",80),
    13: ("Saladh",30),
    14: ("Zira Dahi Rayta Haff", 40),
    15: ("Zira Dahi Rayta Full",80),
    16: ("(Mittha) Zira Chagh",20),
    17: ("Tadka Dahi Rayta Haff",50),
    18: ("Tadka Dahi Rayta Full",90),
    19: ("Roti",10),
    20: ("Chana Masala Haff",90),
    21: ("Chana Masala Full",160),
    22: ("Udhad Chana Dal Haff",70),
    23: ("Udhad Chana Dal Full",140)
    
}

bill = 0
orders = []

while True:
    print("\n------ MENU ------")
    for key, value in menu.items():
        print(key, value[0], "₹", value[1])

    choice = int(input("Enter Item Number : "))

    if choice in menu:
        qty = int(input("Enter Quantity : "))

        item = menu[choice][0]
        price = menu[choice][1]

        total = price * qty
        bill += total

        orders.append((item, qty, total))

        print(item, "Added Successfully")

    else:
        print("Invalid Choice")

    more = input("Do you want more items? (yes/no): ").lower()

    if more != "yes":
        break

# gst = bill * 0.05
grand_total = bill

print("\n")
print("=" * 40)
print("         HOTEL PRINCE BILL")
print("=" * 40)

# print("Customer :", name)
# print("Mobile   :", mobile)

print("\nItems Ordered")
print("-" * 40)

for item, qty, total in orders:
    print(item, " x", qty, "= ₹", total)

print("-" * 40)
print("Total Bill : ₹", bill)
# print("GST (5%)   : ₹", round(gst, 2))
print("Grand Total: ₹", round(grand_total, 2))

payment = int(input("\nEnter Payment Amount : ₹"))

if payment >= grand_total:
    change = payment - grand_total
    print("Change Return : ₹", round(change, 2))
    print("Payment Successful")
else:
    print("Insufficient Payment")

print("=" * 40)
print("     THANK YOU! VISIT AGAIN")
print("=" * 40)
    
