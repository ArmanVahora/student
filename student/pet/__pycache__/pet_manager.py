from dog import Dog
from cat import Cat
from bird import Bird


def print_menu():
    print("Pet Menu")
    print("1. Add Dog")
    print("2. Add Cat")
    print("3. Add Bird")
    print("4. Show All Pets")
    print("5. Exit")


def main():
    pets = []

    while True:
        print_menu()
        choice = input("Enter choice: ").strip()

        if choice == "1":
            name = input("Enter dog name: ")
            pets.append(Dog(name))
            print("Dog added successfully.")

        elif choice == "2":
            name = input("Enter cat name: ")
            pets.append(Cat(name))
            print("Cat added successfully.")

        elif choice == "3":
            name = input("Enter bird name: ")
            pets.append(Bird(name))
            print("Bird added successfully.")

        elif choice == "4":
            if len(pets) == 0:
                print("No pets available.")
            else:
                print("All Pets:")
                for pet in pets:
                    print(pet)
                    print("Sound:", pet.speak())

        elif choice == "5":
            print("Goodbye!")
            break

        else:
            print("Invalid choice.")

        print()


if __name__ == "__main__":
    main()