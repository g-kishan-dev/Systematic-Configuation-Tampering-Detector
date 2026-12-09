import os

from snapshotter import create_snapshot
from monitor import start_monitor


FILE_NAME = "config.txt"
INTERVAL = 10



def main():

    if not os.path.exists(FILE_NAME):

        print("config.txt not found.")
        print("Please create config.txt first.")
        return

    if not os.path.exists("baseline.json"):

        print("No baseline found.")
        print("Creating initial snapshot...\n")

        create_snapshot(FILE_NAME)

    else:

        print("Existing baseline found.")

    print("\nStarting monitoring system...\n")

    start_monitor(FILE_NAME, INTERVAL)


if __name__ == "__main__":
    main()