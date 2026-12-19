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
# Cross a note off once I've fixed that mistake        
def remove_note(subject, note):
    lines = read_notes(subject).splitlines()
    lines = [line for line in lines if line.strip() != note.strip()]
    with open(subject + ".txt", "w") as f:
        f.write("\n".join(lines) + "\n")