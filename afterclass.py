def shutdown(s):
    if s == "Yes":
        return "Shutting down"
    elif s == "No":
        return "Shutdown aborted"
    else:
        return "Sorry"
user_input = input("Do you want to shut down? (Yes/No): ")
print(shutdown(user_input))
