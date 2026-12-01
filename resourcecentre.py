
# ============================================================
# Resource Centre System
# ============================================================

# Named constants
MENU_MIN = 0
MENU_MAX = 5
TYPE_CAMERA = 1
TYPE_LAPTOP = 2
AVAILABLE = "Yes"
LOANED = "No"

# Inventory: [asset tag, description, availability, due date]
cameras = [
    ["C001", "Nikon COOLPIX L32", AVAILABLE, ""],
    ["C002", "Canon PowerShot A4000 IS", AVAILABLE, ""],
    ["C003", "Olympus TG-6 Tough", AVAILABLE, ""],
]

laptops = [
    ["L001", "Lenovo Yoga Pro 7", AVAILABLE, ""],
    ["L002", "ASUS Vivobook", AVAILABLE, ""],
    ["L003", "HP Pavilion Plus 14", AVAILABLE, ""],
]


def count_available(items):
    count = 0
    for item in items:
        if item[2] == AVAILABLE:
            count += 1
    return count


def print_header(message):
    print("")
    print("==============================================")
    print(message)
    print("==============================================")


def select_item_type():
    print("\nItem types:")
    print("1. Digital Camera")
    print("2. Laptop")
    return int(input("Enter option to select item type >"))


def menu():
    choice = -1

    while not MENU_MIN <= choice <= MENU_MAX:
        print("\n==============================================")
        print("RESOURCE CENTRE SYSTEM:")
        print("1. Add item")
        print("2. Display available items")
        print("3. Loan item")
        print("4. Return item")
        print("5. Show how many items are available")
        print("0. Quit")

        choice = int(input("Enter your choice >"))

        if not MENU_MIN <= choice <= MENU_MAX:
            print("Invalid choice, please enter again.\n")

    return choice


def add_item():
    print_header("Add an item")
    item_type = select_item_type()

    if item_type not in (TYPE_CAMERA, TYPE_LAPTOP):
        print("Invalid item type.")
        return

    asset_tag = input("Enter asset tag >")
    description = input("Enter description >")

    if item_type == TYPE_CAMERA:
        cameras.append([asset_tag, description, AVAILABLE, ""])
        print("Digital camera added.")
    else:
        laptops.append([asset_tag, description, AVAILABLE, ""])
        print("Laptop added.")


def display_items():
    print_header("Display available items")

    for item in cameras:
        if item[2] == AVAILABLE:
            print(item[0], item[1])

    for item in laptops:
        if item[2] == AVAILABLE:
            print(item[0], item[1])


def loan_item():
    print_header("Loan an item")
    item_type = select_item_type()

    if item_type == TYPE_CAMERA:
        items = cameras
        item_name = "Camera"
    elif item_type == TYPE_LAPTOP:
        items = laptops
        item_name = "Laptop"
    else:
        print("Invalid item type.")
        return

    for item in items:
        if item[2] == AVAILABLE:
            print(item[0], item[1])

    asset_tag = input("Enter asset tag >")
    due_date = input("Enter due date >")

    for item in items:
        if item[0] == asset_tag and item[2] == AVAILABLE:
            item[2] = LOANED
            item[3] = due_date
            print(item_name, asset_tag, "loaned out.")


def return_item():
    print_header("Return an item")
    item_type = select_item_type()

    if item_type == TYPE_CAMERA:
        items = cameras
        item_name = "Camera"
    elif item_type == TYPE_LAPTOP:
        items = laptops
        item_name = "Laptop"
    else:
        print("Invalid item type.")
        return

    asset_tag = input("Enter asset tag >")

    for item in items:
        if item[0] == asset_tag:
            item[2] = AVAILABLE
            item[3] = ""
            print(item_name, asset_tag, "returned.")


def display_counts():
    print("Cameras available:", count_available(cameras))
    print("Laptops available:", count_available(laptops))


def go():
    choice = menu()

    while choice != MENU_MIN:
        if choice == 1:
            add_item()
        elif choice == 2:
            display_items()
        elif choice == 3:
            loan_item()
        elif choice == 4:
            return_item()
        elif choice == 5:
            display_counts()
        else:
            print("Invalid choice.")

        choice = menu()

    print("Good bye.")


if __name__ == "__main__":
    go()
