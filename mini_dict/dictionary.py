dictionary = {}

while True:
    print("\ndictionary management system")
    print("1. add a word")
    print("2. search for a meaning")
    print("3. display aa words")
    print("4. Update Meaning")
    print("5. Delete Word")
    print("6. Exit")

    choice = input("enter your choice: ")

    if choice == '1':
        word = input("enter the word: ").lower()
        meaning = input(" enter the meaning: ")
        dictionary[word] = meaning
        print("word added successfully")

    elif choice == '2':
        word = input("enter the word to search: ").lower()
        if word in dictionary:
            print("meaning:", dictionary[word])
        else:
            print("word not found in dictionary.")
    elif choice == '3':
        if dictionary:
            print("Words and their meanings:")
            for word, meaning in dictionary.items():
                print(f"{word}: {meaning}" )       

        else:
            print("dictionary is empty.")
    elif choice == '4':
        word = input("Enter the word to update meaning: ").lower()
        if word in dictionary:
            new_meaning = input("Enter the new meaning: ")
            dictionary[word] = new_meaning
            print("Meaning updated successfully!")
            print("Updated Meaning:", dictionary[word])
        else:
            print("Word not found in the dictionary.")

    elif choice == '5':
        word = input("Enter the word to delete: ").lower()
        if word in dictionary:
            del dictionary[word]
            print("Word deleted successfully!")
        else:
            print("Word not found in the dictionary.")

    elif choice == '6':
        print("Exiting program...")
        break

    else:
        print("Invalid choice! Please enter a valid option.")
