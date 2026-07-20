message = "Global Variable"


def show_variables():
    global message

    print("Before Modification:", message)

    local_message = "Local Variable"

    print("Local Variable:", local_message)

    message = "Modified Global Variable"

    print("Modified Global:", message)


show_variables()

print("Outside Function:", message)