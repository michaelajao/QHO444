# create a python program for a shopping list
shopping_list = []

def add_item(item):
    shopping_list.append(item)

def remove_item(item):
    if item in shopping_list:
        shopping_list.remove(item)

def view_list():
    for index, item in enumerate(shopping_list):
        print(f"{index + 1}. {item}")
        

if __name__ == "__main__":
    while True:
        print("\nShopping List Menu:")
        print("1. Add item")
        print("2. Remove item")
        print("3. View list")
        print("4. Exit")
        choice = input("Enter your choice: ")
        if choice == "1":
            item = input("Enter item to add: ")
            add_item(item)
        elif choice == "2":
            item = input("Enter item to remove: ")
            remove_item(item)
        elif choice == "3":
            view_list()
        elif choice == "4":
            break
        else:
            print("Invalid choice. Please try again.")