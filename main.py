from models import Voter, Candidate, Vote
from blockchain import Blockchain

voters = {}
candidates = {}
blockchain = Blockchain()

def add_voter():
    voter_id = input("Enter voter ID: ")

    if voter_id in voters:
        print("❌ Voter already exists!")
        return

    name = input("Enter voter name: ")
    voters[voter_id] = Voter(voter_id, name)
    print("✅ Voter added successfully!")


def add_candidate():
    candidate_id = input("Enter candidate ID: ")

    if candidate_id in candidates:
        print("❌ Candidate already exists!")
        return

    name = input("Enter candidate name: ")
    candidates[candidate_id] = Candidate(candidate_id, name)
    print("✅ Candidate added successfully!")


def cast_vote():
    voter_id = input("Enter voter ID: ")

    if voter_id not in voters:
        print("❌ Voter not found!")
        return

    voter = voters[voter_id]

    if voter.has_voted:
        print("❌ Voter already voted!")
        return

    candidate_id = input("Enter candidate ID: ")

    if candidate_id not in candidates:
        print("❌ Candidate not found!")
        return

    vote = Vote(voter_id, candidate_id)
    blockchain.add_block([vote])

    voter.has_voted = True
    print("✅ Vote cast successfully!")


def print_blockchain():
    blockchain.print_chain()


def validate_chain():
    if blockchain.is_valid():
        print("✅ Blockchain is valid!")
    else:
        print("❌ Blockchain is NOT valid!")


def menu():
    while True:
        print("\n===== Voting System =====")
        print("1. Add Voter")
        print("2. Add Candidate")
        print("3. Cast Vote")
        print("4. Print Blockchain")
        print("5. Validate Chain")
        print("6. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_voter()
        elif choice == "2":
            add_candidate()
        elif choice == "3":
            cast_vote()
        elif choice == "4":
            print_blockchain()
        elif choice == "5":
            validate_chain()
        elif choice == "6":
            print("Exiting...")
            break
        else:
            print("❌ Invalid choice!")


if __name__ == "__main__":
    menu()