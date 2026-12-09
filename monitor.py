import time

from comparator import check_tampering
from alert import raise_alert
from logger import save_incident


def start_monitor(filename, interval):

    print("System Configuration Tampering Detector")
    print("---------------------------------------")
    print("Monitoring:", filename)
    print("Checking every", interval, "seconds...")

    while True:

        print("\nChecking file...")

        tampered = check_tampering(filename)

        if tampered:

            raise_alert(filename)
            save_incident(filename)

        else:

            print("File is safe. No changes detected.")

        time.sleep(interval)