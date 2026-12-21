lines = [
    'std::cout << "Length: " << str.length() << std::endl;',
    'str += " - Modified";',
    'str.insert(0, "C++ ");',
    'std::cout << "Extract: " << str.substr(5, 5) << std::endl;',
    'str.replace(5, 5, "Awesome");',
]


def drill(target):
    misses = 0
    hint = ""
    while True:
        attempt = hint + input("Type it: " + hint)
        for i in range(len(target)):
            if i >= len(attempt) or attempt[i] != target[i]:
                misses += 1
                print("Missed at character", i + 1, "- back to the top!")
                if misses >= 3:
                    hint = target[:len(hint) + 1]
                    print("Hint, it starts:", hint)
                    misses = 0
                break
        else:
            if len(attempt) > len(target):
                print("Extra stuff at the end - try again!")
                continue
            print("Perfect!")
            return


for rung in range(1, len(lines) + 1):
    print("\n--- Round", rung, "of", len(lines), "---")
    for n in range(rung):
        print("Line", n + 1)
        drill(lines[n])

print("\nYou did the whole ladder!")