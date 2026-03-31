class Item:
    def __init__(self, id, name):
        self.id = id
        self.name = name

    def __str__(self):
        return f"ID: {self.id} | Name: {self.name}"

def main():
    items = []
    while True:
        print("\n--- Python Item Manager ---")
        print("1. Add Item")
        print("2. View All Items")
        print("3. Exit")
        
        choice = input("Select an option: ")
        
        if choice == '1':
            item_id = input("Enter ID: ")
            name = input("Enter Name: ")
            items.append(Item(item_id, name))
            print("Item added successfully!")
        elif choice == '2':
            if not items:
                print("List is empty.")
            for item in items:
                print(item)
        elif choice == '3':
            print("Goodbye!")
            break
        else:
            print("Invalid choice, try again.")

if __name__ == "__main__":
    main()