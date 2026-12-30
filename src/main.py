def menu():
    print("\n================================")
    print("         STUDY TRACKER         ")
    print("================================")
    print("1. Add study session")
    print("2. view study history")
    print("3. view statistics")
    print("4. Exit")
    print("5. Reset application")

    
def add_session():
    subject = input("What's your subject: ").strip()

    if not subject:
        print("\tSubject cannot be empty.")
        return

    try:
        duration = int(input("How long did you study in minutes: "))

        if duration <= 0:
            print("Duration must be greater than zero.")
            return
    except ValueError:
        print("\tPlease enter a valid number.")
        return

    session = {
        "subject": subject,
        "duration": duration
    }
    return session

def show_statistics(sessions):
    if not sessions:
        print("\tno study session available.")
        return
    total_sessions = len(sessions)

    durations = []

    durations = [session['duration'] for session in sessions]

    total_study_time = sum(durations)

    total_study_hours = total_study_time / 60

    average_session = total_study_time / total_sessions

    print("\n========== STUDY STATISTICS ==========")
    print(f"Total sessions: {total_sessions}")
    print(f"Total study time: {total_study_time} minutes")
    print(f"Total study hours: {round(total_study_hours, 2)}h")
    print(f"Average session: {round(average_session, 2)} minutes")
    

option = ""
sessions = []

while True:
    menu()
    option = input("choose: ")

    if option == "1":
        session = add_session()
        if session is not None:
            print("\tsession recorded.")
            sessions.append(session)
        else:
            print("\tsession was not recorded.")
    elif option == "2":
        if not sessions:
            print("\tNo study record yet.")  
        else:
            print("\n========== STUDY HISTORY ==========")
            for index, session in enumerate(sessions, start=1):
                print(f"{index}. {session['subject']} - {session['duration']} minutes.")
    elif option == "3":
        show_statistics(sessions)
    elif option == "4":
        print("\tGoodBye")
        break
    elif option == "5":
        if sessions:
            sessions.clear()
            print("\tApplication reset successfully.")
        else: print("\tThe application is empty.")
    else:
        print("\tInvalid option. Try again.")