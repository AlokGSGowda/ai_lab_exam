# Vacuum Cleaner Agent

rooms = {
    "A": input("Enter Room A status (CLEAN/DIRTY): ").upper(),
    "B": input("Enter Room B status (CLEAN/DIRTY): ").upper()
}

position = input("Enter vacuum position (A/B): ").upper()

# Validate input
if (rooms["A"] not in ["CLEAN", "DIRTY"]
        or rooms["B"] not in ["CLEAN", "DIRTY"]
        or position not in ["A", "B"]):

    print("Invalid input")

else:

    print("\nInitial State:", rooms)
    print("Vacuum Position:", position)

    while rooms["A"] == "DIRTY" or rooms["B"] == "DIRTY":

        if rooms[position] == "DIRTY":

            print("Action: SUCK at Room", position)
            rooms[position] = "CLEAN"

        elif position == "A":

            print("Action: MOVE RIGHT")
            position = "B"

        else:

            print("Action: MOVE LEFT")
            position = "A"

    print("\nFinal State:", rooms)
    print("Final Position:", position)
    print("Both rooms are clean")