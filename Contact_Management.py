# The main data structure to store contacts.
# Keys will be contact names (strings), and values will be phone numbers (strings).
contacts = {}

def add_contact(name, number):
    """
    Adds a new contact (name and phone number) to the contacts dictionary.
    """
    # Convert name to title case for consistent storage (e.g., 'john doe' -> 'John Doe')
    standardized_name = name.title()
    
    # Simple validation for the number (checks if all characters are digits)
    if not number.isdigit():
        print("🛑 Error: Phone number must contain only digits.")
        return
    
    # Store the contact
    contacts[standardized_name] = number
    print(f"✅ Contact '{standardized_name}' added successfully.")

def search_contact(name):
    """
    Searches for a contact by name and displays the phone number if found.
    """
    # Standardize the input name to match how it's stored
    standardized_name = name.title()
    
    if standardized_name in contacts:
        number = contacts[standardized_name]
        print(f"\n📞 Contact Found:")
        print(f"   Name: {standardized_name}")
        print(f"   Number: {number}")
    else:
        print(f"\n❌ Contact '{standardized_name}' not found.")

def display_all_contacts():
    """
    Displays all stored contacts in alphabetical order.
    """
    if not contacts:
        print("\nℹ️ The contact list is currently empty.")
        return
        
    print("\n📚 All Contacts:")
    print("--------------------")
    
    # Get a sorted list of names (keys)
    sorted_names = sorted(contacts.keys())
    
    # Iterate through the sorted names and print the contact details
    for name in sorted_names:
        number = contacts[name]
        print(f"| {name}: {number}")
    print("--------------------")

def main_menu():
    """
    The main function to run the contact management system application loop.
    """
    while True:
        print("\n--- Contact Management System ---")
        print("1. **Add** a new contact")
        print("2. **Search** for a contact")
        print("3. **Display** all contacts")
        print("4. **Exit**")
        print("-------------------------------")
        
        choice = input("Enter your choice (1-4): ")
        
        if choice == '1':
            name = input("Enter contact name: ")
            number = input("Enter phone number (digits only): ")
            add_contact(name, number)
            
        elif choice == '2':
            name = input("Enter name to search: ")
            search_contact(name)
            
        elif choice == '3':
            display_all_contacts()
            
        elif choice == '4':
            print("👋 Thank you for using the Contact Management System. Goodbye!")
            break
            
        else:
            print("🛑 Invalid choice. Please enter a number between 1 and 4.")

# This ensures the main_menu function runs when the script is executed
if __name__ == "__main__":
    main_menu()