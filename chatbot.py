from datetime import datetime

keyword_responses = {
       "hello": "Hi there!",
       "how are you": "I'm very well. Thank you.",
       "weather": "Today it is currently 42°F and sunny, and a 0% chance of rain",
       "time": f"The time is currently {datetime.now().strftime("%I:%M:%S %p")}",
       "steelers": "the pittsburgh steelers won their last game against the texans 13-10"
       }

while True:
    user_input = input("> ")

    # normalize the input
    user_input = user_input.lower()

    if user_input == "quit":
        break

    match = False

    if user_input in keyword_responses:
        match = True
        print(keyword_responses[user_input])

    if not match:
        for keyword, response in keyword_responses.items():
            if keyword in user_input:
                match = True
                print(f"{response}")

    if not match:
        print(f"You said: {user_input}")

#  end while True