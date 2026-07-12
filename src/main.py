import sys

def display_list(target_list):
    if not target_list:
        print("\nThe list is currently empty.")
    else:
        print("\n--- Current List ---")
        for index, item in enumerate(target_list, start=1):
            print(f"{index}. {item}")

def add_item(target_list):
    new_item = input("\nEnter the item to add: ").strip()
    if new_item:
        target_list.append(new_item)
        print(f"'{new_item}' has been added successfully.")
    else:
        print("Item cannot be empty!")

def remove_item(target_list):
    if not target_list:
        print("\nThe list is empty. Nothing to remove.")
        return
        
    display_list(target_list)
    try:
        choice = int(input("\nEnter the number of the item to remove: "))
        if 1 <= choice <= len(target_list):
            removed = target_list.pop(choice - 1)
            print(f"'{removed}' has been removed successfully.")
        else:
            print("Invalid number! That item does not exist.")
    except ValueError:
        print("Error: Please enter a valid number, not text.")

def main():
    my_list = []
    while True:
        print("\n===== INTERACTIVE LIST MANAGER =====")
        print("1. View Current List")
        print("2. Add Item to List")
        print("3. Remove Item from List")
        print("4. Exit Application")
        
        choice = input("Select an option (1-4): ").strip()
        
        if choice == "1":
            display_list(my_list)
        elif choice == "2":
            add_item(my_list)
        elif choice == "3":
            remove_item(my_list)
        elif choice == "4":
            print("\nThank you for using List Manager. Goodbye!")
            sys.exit(0)
        else:
            print("Invalid selection! Please enter a number between 1 and 4.")

if __name__ == "__main__":
    main()