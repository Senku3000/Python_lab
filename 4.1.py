def manage_gradebook():
    gradebook = {} 
    while True:
        print("1 Student grades / 2 View Averages / 3 Exit")
        choice = input("Select an option: ")
        if choice == '1':
            name = input("Enter student name: ")
            gi = input("Enter grades for the student:")
            grades = [float(g) for g in gi.split()]
            gradebook[name] = grades
            print("Updated records") 
        elif choice == '2':
            if not gradebook:
                print("Gradebook is empty.")
                continue
            for name, grades in gradebook.items():
                avg = sum(grades) / len(grades) if grades else 0
                print(f"{name}: {avg:.2f}")        
        elif choice == '3':
            break
        else:
            print("Invalid choice.")
manage_gradebook()