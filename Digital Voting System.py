# Digital Voting System

candidates = {
    1: ["Candidate A", 0],
    2: ["Candidate B", 0],
    3: ["Candidate C", 0]
}

voters = {}

while True:
    print("\n========== DIGITAL VOTING SYSTEM ==========")
    print("1. Register Voter")
    print("2. Cast Vote")
    print("3. View Candidates")
    print("4. View Results")
    print("5. Exit")

    choice = int(input("Enter your choice: "))

    # Register Voter
    if choice == 1:
        voter_id = input("Enter Voter ID: ")
        name = input("Enter Name: ")
        age = int(input("Enter Age: "))

        if voter_id in voters:
            print("Voter ID already registered!")
        elif age < 18:
            print("Sorry! You are not eligible to vote.")
        else:
            voters[voter_id] = {
                "name": name,
                "age": age,
                "voted": False
            }
            print("Voter registered successfully!")

    # Cast Vote
    elif choice == 2:
        voter_id = input("Enter Voter ID: ")

        if voter_id not in voters:
            print("Voter not registered!")
        elif voters[voter_id]["voted"]:
            print("You have already voted!")
        else:
            print("\nCandidates:")
            for number, candidate in candidates.items():
                print(number, ".", candidate[0])

            vote = int(input("Enter your vote: "))

            if vote in candidates:
                candidates[vote][1] += 1
                voters[voter_id]["voted"] = True
                print("Vote cast successfully!")
            else:
                print("Invalid candidate number!")

    # View Candidates
    elif choice == 3:
        print("\n========== CANDIDATES ==========")

        for number, candidate in candidates.items():
            print(number, ".", candidate[0])

    # View Results
    elif choice == 4:
        print("\n========== ELECTION RESULTS ==========")

        for number, candidate in candidates.items():
            print(candidate[0], ":", candidate[1], "votes")

        winner = max(candidates.values(), key=lambda x: x[1])

        print("\nWinner:", winner[0])

    # Exit
    elif choice == 5:
        print("Thank you for using Digital Voting System!")
        break

    else:
        print("Invalid choice! Please try again.")