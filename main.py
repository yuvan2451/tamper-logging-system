import hashlib
import datetime
import json


def Generate_Hash(log):
    h = hashlib.sha256()
    h.update(str(log).encode())
    return h.hexdigest()


def save_logs(logs):
    with open("logs.json", "w") as f:
        json.dump(logs, f, indent=4)



def load_logs():
    try:
        with open("logs.json", "r") as f:
            return json.load(f)
    except FileNotFoundError:
        return []



def add_log(logs):
    event_type = input("Enter event type: ")
    event_description = input("Enter event description: ")
    timestamp = datetime.datetime.now().isoformat()

    if len(logs) == 0:
        previous_hash = "0"
    else:
        previous_hash = logs[-1]['hash']

    log_entry = {
        "event_type": event_type,
        "event_description": event_description,
        "timestamp": timestamp,
        "previous_hash": previous_hash
    }

    log_hash = Generate_Hash(str(log_entry))
    log_entry["hash"] = log_hash

    logs.append(log_entry)
    save_logs(logs)

    print("Log added successfully.")



def view_logs(logs):
    if not logs:
        print("No logs available.")
        return

    for i, log in enumerate(logs):
        print(f"\nLog {i+1}")
        print(f"Event Type: {log['event_type']}")
        print(f"Event Description: {log['event_description']}")
        print(f"Timestamp: {log['timestamp']}")
        print(f"Previous Hash: {log['previous_hash']}")
        print(f"Hash: {log['hash']}")
        print("-" * 40)



def verify_logs(logs):
    if not logs:
        print("No logs available.")
        return

    for i in range(len(logs)):
        current_log = logs[i]

        log_data = {
            "event_type": current_log["event_type"],
            "event_description": current_log["event_description"],
            "timestamp": current_log["timestamp"],
            "previous_hash": current_log["previous_hash"]
        }

        recalculated_hash = Generate_Hash(str(log_data))

        if current_log["hash"] != recalculated_hash:
            print(f"Tampering detected at log {i+1} (data modified)")
            return

        if i > 0:
            previous_log = logs[i - 1]
            if current_log["previous_hash"] != previous_log["hash"]:
                print(f"Chain broken at log {i+1}")
                return

    print("All logs are secure.")



def main():
    logs = load_logs()

    while True:
        print("\n1. Add Log")
        print("2. View Logs")
        print("3. Verify Logs")
        print("4. Exit")

        choice = input("Enter your choice: ")

        if choice == '1':
            add_log(logs)
        elif choice == '2':
            view_logs(logs)
        elif choice == '3':
            verify_logs(logs)
        elif choice == '4':
            print("Exiting...")
            break
        else:
            print("Invalid choice. Please try again.")


if __name__ == "__main__":
    main()