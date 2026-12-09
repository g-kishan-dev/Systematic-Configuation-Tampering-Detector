from datetime import datetime


def save_incident(filename):

    current_time = datetime.now()

    with open("incident_log.txt", "a") as file:

        file.write("\n")
        file.write("====================================\n")
        file.write("TAMPERING DETECTED\n")
        file.write("====================================\n")
        file.write("File: " + filename + "\n")
        file.write("Time: " + str(current_time) + "\n")
        file.write("Status: Unauthorized Modification\n")
        file.write("====================================\n")

    print("Incident saved to incident_log.txt")