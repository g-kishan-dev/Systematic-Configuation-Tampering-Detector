import hashlib
import json


def calculate_hash(filename):
    sha256 = hashlib.sha256()

    with open(filename, "rb") as file:
        while True:
            data = file.read(4096)

            if not data:
                break

            sha256.update(data)

    return sha256.hexdigest()


def check_tampering(filename):

    try:
        with open("baseline.json", "r") as file:
            snapshot = json.load(file)

    except FileNotFoundError:
        print("Baseline file not found.")
        return False

    original_hash = snapshot["hash"]

    current_hash = calculate_hash(filename)

    print("\nOriginal Hash :", original_hash)
    print("Current Hash  :", current_hash)

    if original_hash == current_hash:
        return False

    else:
        return True