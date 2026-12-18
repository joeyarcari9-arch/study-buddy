# Each subject gets its own notebook file, like cpp.txt

def read_notes(subject):
    try:
        with open(subject + ".txt") as f:
            return f.read()
    except FileNotFoundError:
        return ""

def add_note(subject, note):
    with open(subject + ".txt", "a") as f:
        f.write(note + "\n")