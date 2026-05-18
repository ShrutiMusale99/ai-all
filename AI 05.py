# Simple Customer Support Chatbot

def chatbot():
    print("Welcome to Customer Support Chatbot!")
    print("Type 'exit' to end the chat.\n")

    while True:
        user = input("You: ").lower()

        if user == "exit":
            print("Chatbot: Thank you for visiting. Have a nice day!")
            break

        elif "hello" in user or "hi" in user:
            print("Chatbot: Hello! How can I help you today?")

        elif "product" in user:
            print("Chatbot: We offer laptops, smartphones, and accessories.")

        elif "price" in user:
            print("Chatbot: Prices vary depending on the product model.")

        elif "order" in user:
            print("Chatbot: Please provide your order ID for tracking details.")

        elif "delivery" in user:
            print("Chatbot: Delivery usually takes 3 to 5 business days.")

        elif "refund" in user:
            print("Chatbot: Refunds are processed within 7 working days.")

        elif "thank you" in user or "thanks" in user:
            print("Chatbot: You're welcome!")

        else:
            print("Chatbot: Sorry, I didn't understand your query.")

# Run chatbot
chatbot()