from datetime import datetime, timedelta

# Custom exception for duplicate visitor
class DuplicateVisitorError(Exception):
    def __init__(self, name):
        self.message = f"Visitor {name} already signed in last! No back-to-back visitors allowed."
        super().__init__(self.message)

# Custom exception for visitors within 5 minutes
class VisitorIntervalError(Exception):
    def __init__(self, last_time):
        self.message = f"Another visitor signed in at {last_time}. Please wait 5 minutes before the next visitor."
        super().__init__(self.message)

def check_interval(last_line):
    """Check if 5 minutes have passed since the last visitor."""
    try:
        # Extract timestamp from last line: "Name - 2025-09-15 12:34:56"
        last_time_str = last_line.split(" - ")[1].strip()
        last_time = datetime.strptime(last_time_str, "%Y-%m-%d %H:%M:%S")
    except (IndexError, ValueError):
        # If parsing fails, allow entry
        return

    # Compare with current time
    if datetime.now() - last_time < timedelta(minutes=5):
        raise VisitorIntervalError(last_time.strftime("%Y-%m-%d %H:%M:%S"))

# Main program
def main():
    file_name = "Visitors.txt"
    name = input("Enter your name: ")

    # Ensure file exists
    try:
        with open(file_name, "r", encoding="utf-8") as f:
            lines = f.readlines()
    except FileNotFoundError:
        lines = []
        with open(file_name, "w", encoding="utf-8") as f:
            pass

    # If there are past visitors, check rules
    if lines:
        last_line = lines[-1]
        last_visitor = last_line.split(" - ")[0].strip()

        # Rule 1: No back-to-back same visitor
        if last_visitor == name:
            raise DuplicateVisitorError(name)

        # Rule 2: At least 5 minutes interval
        check_interval(last_line)

    # Write new visitor with timestamp
    with open(file_name, "a", encoding="utf-8") as f:
        timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        f.write(f"{name} - {timestamp}\n")

    print(f"Welcome, {name}! You’ve been signed in at {timestamp}.")

if __name__ == "__main__":
    try:
        main()
    except (DuplicateVisitorError, VisitorIntervalError) as e:
        print(e)
