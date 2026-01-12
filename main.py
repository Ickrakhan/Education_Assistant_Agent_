from router import router_agent

print("🎓 Education Assistant Agent")
print("Type 'exit' to stop\n")

while True:
    user_input = input("You: ")

    if user_input.lower() == "exit":
        print("Goodbye!")
        break

    response = router_agent(user_input)
    print("Assistant:", response)
