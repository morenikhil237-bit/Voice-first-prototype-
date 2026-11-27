
print("Welcome to My Voice First Prototype!")

name = input("What is your name? ")

print("Hello", name)

command = input("What would you like me to do? ")

if command.lower() == "hello":
    print("Hello! Nice to meet you.")

elif command.lower() == "time":
    import datetime
    current_time = datetime.datetime.now()
    print("Current time:", current_time.strftime("%I:%M %p"))

elif command.lower() == "exit":
    print("Goodbye! Have a nice day.")

else:
    print("Sorry, I don't understand that command yet.")
