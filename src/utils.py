

def display_list(target_list):
    """Displays the current items in the list."""
    if not target_list:
        print("\nYour list is currently empty.")
    else:
        print("\n--- Current List Items ---")
        for index, item in enumerate(target_list, start=1):
            print(f"{index}. {item}")
        print("-" * 26)


def add_item(target_list):
    """Prompts user to add an item to the list."""
    item = input("Enter the item you want to add: ").strip()
    if item:
        target_list.append(item)
        print(f"'{item}' has been added successfully!")
    else:
        print("Item name cannot be empty.")


def remove_item(target_list):
    """Prompts user to remove an item from the list by its number."""
    if not target_list:
        print("\nThe list is empty, nothing to remove.")
        return

    display_list(target_list)
    try:
        choice = int(input("Enter the number of the item to remove: "))
        if 1 <= choice <= len(target_list):
            removed = target_list.pop(choice - 1)
            print(f"'{removed}' has been removed successfully!")
        else:
            print("Invalid item number.")
    except ValueError:
        print("Please enter a valid number.")