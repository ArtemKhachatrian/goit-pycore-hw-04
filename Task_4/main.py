def parse_input(user_input):
    try:
        cmd, *args = user_input.split()
    except ValueError:
        return "Input error. Please input data."
    cmd = cmd.strip().lower()
    return cmd, *args

def add_contact(args, contacts):
    try:
        name, phone = args
    except ValueError:
        return "The contact has not been added. Please type your name and phone number."
    contacts[name] = phone
    return "Contact added."

def change_contact(args, contacts):
    try:
        name, phone = args
    except ValueError:
        return "Invalid arguments."
    if name in contacts:
        contacts[name] = phone
        return "Contact updated"
    return "The contact has not been changed. Incorrect name."


def show_phone(args,contacts):
    try:
        name = args[0]
    except IndexError:
        return "Invalid arguments."
    if name in contacts:
        return contacts.get(name)
    return "The contacts do not contain the specified user."
#args not needed, it's for correct handler work
def show_all(args,contacts):
    text = ""
    if not contacts:
        return "No contacts found."
    for name, phone in contacts.items():
        text += f"{name}: {phone}\n"
    return "All contacts:\n" + text
#Also for handler
def hello(args,contacts):
    return "How can I help you?"

handlers = {
    "add": add_contact,
    "change": change_contact,
    "phone": show_phone,
    "all": show_all,
    "hello": hello
}

def main():
    contacts = {}
    print("Welcome to the assistant bot!")
    while True:
        user_input = input("Enter a command: ")
        command, *args = parse_input(user_input)

        if command in ["close", "exit"]:
            print("Good bye!")
            break

        handler = handlers.get(command)
        if handler:
            print(handler(args, contacts))
        else:
            print("Invalid command")


if __name__ == "__main__":
    main()