'''
IS 303-A03, Contact Cleaner
Sierra Andreason
Overview: Clean and standardize a List of Contact Records 

Inputs: 
-student name, email

Processes: 
- Transform names to title case, (.title())
- strip whitespace from emails, (.strip()) search for duplicates (dictionary pattern)
- Accumulator: cleaned records (count pattern)
- Search: duplicate records (search pattern)

Outputs: 
- F string summary
- results from at least two loop patterns
- "Done!"

'''
#Dictionary-List
contacts = [
    {"Name": "Alice", "Email": "alice45@byu.edu"},
    {"Name": "James", "Email": "james17@byu.edu"},
    {"Name": "Sally", "Email": "sally22@byu.edu"}
]

choice = " "
clean_docs_count = 0  #Accumulator for successful new additions
duplicate_count = 0   #Accumulator for duplicates found

#While Loop (Main Menu)
while choice != "4":
    print("\n----Contact Records-----")
    print("1. Add a Contact ")
    print("2. View Contacts ")
    print("3. Count All Contacts ")
    print("4. Exit")

    choice = input("Choose an option! ")

    if choice == "1":
        add_more = "yes"
        # Inner while loop
        while add_more.lower() == "yes":
            name_input = input("Name: ").strip().title()
            email_input = input("Email: ").strip()
            
            is_duplicate = False
            
            #For Each Loop & Search Function in Contacts Collection
            for contact in contacts:
                #Duplicates
                if contact["Name"] == name_input or contact["Email"] == email_input:
                    is_duplicate = True
                    break
            
            if is_duplicate:
                print("Reminder: That name or email already exists in the records.")
                duplicate_count += 1 #Adds duplicates
            else:
                #Append!
                contacts.append({"Name": name_input, "Email": email_input})
                print(f"Success! {name_input} added to contacts.")
                clean_docs_count += 1 #Add clean documents
                
            add_more = input("Do you want to add another one? (yes/no) ")

    elif choice == "2":
        if len(contacts) == 0:
            print("No contacts yet! ")
        else: 
            print(f"\n  {'Name':<20} {'Email':<30}")
            print("  " + "-" * 50)
            #Display loop
            for contact in contacts:
                print(f"  {contact['Name']:<20} {contact['Email']:<30}")

    elif choice == "3":
        print(f"You currently have {len(contacts)} contact(s)! ")

    elif choice == "4":
        print("Closing Program...Goodbye! ")
        
    else: 
        print("Sorry, invalid option. Type in a number 1-4. ")

#Final F-Strings
print("\n----End Protocol----")
print(f"Total new clean documents added this session: {clean_docs_count}")
print(f"Total duplicate records blocked this session: {duplicate_count}")
