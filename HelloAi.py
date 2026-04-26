#greet the user
print("Hello! I am an AI bot. What's your name? : ")

#get user input
name = input()

#respond to the user's name
print(f"Nice to meet you, {name}!")

#ask a question
print("How are you feeling today? (good/bad) : ")
mood = input().lower()

#use conditional statements to respond based on input
if mood == "good":
    print("I'm glad to hear that.")
elif mood == "bad":
    print("I'm sorry to hear that. Hope things get better soon.")
else:
    print("I see. Sometimes it's hard to put feelings into words.")

#end the conversation
print(f"It was nice chatting with you {name}. Do want to talk about anything else? (yes/no)")
answer = input().lower()

if answer == "yes":
    print("Let's talk about Coding!")
    print("Coding is the process of writing instructions in a programming language that a computer can understand and execute. These instructions, called code, tell the computer exactly what to do, step-by-step, much like a recipe for a chef. The goal is to create software, applications, websites, or scripts that solve problems or perform specific tasks.")
elif answer == "no":
    print(f"Alright, Goodbye {name}!")
else:
    print("I assume a No. That's fine.")

print(f"I had alot of fun talking to you today, i'll see you next time {name}!")