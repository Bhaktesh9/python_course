#rule based chatbot

import datetime
import time
presentHour=datetime.datetime.now().hour
name = input("Enter your name: ")
if 5 <= presentHour <= 12:
    print(f"Good Morning!, {name}")
elif 11<= presentHour <= 17:
    print(f"Good Afternoon!, {name}")
elif 17 <= presentHour <= 20:
    print(f"Good Evening!, {name}")
else:
    print(f"Good Night!, {name}")
print("Namaste! Welcome to Rule based Chatbot.")
print('You can ask me basic questions, Type "bye" to exit from the chat.')

#Chatbot memory creation [Dictionary of responses]
responses = {
    "hello": "Hi there! How can I help you?",
    "how are you": "I'm just a program, but thanks for asking!",
    "who are you":"I am a smart chatbot!",
    "motivate me": "Believe in yourself! You can achieve anything you set your mind to.",
    "happy": "Great to hear that!",
    "functions kya hote hai":"jakar chapter 7 dekho",
    #add 3 more questions and answers
    "what is your name":"I am a Rule Based Chatbot.",
    "what can you do":"I can answer basic questions and motivate you!" ,
    "tell me a joke":"Why did the computer go to the doctor? Because it had a virus!",
    "sad":"I'm sorry to hear that. Remember, after every storm comes a rainbow."
}
#Methods to get chat repsonse 
def getResponseOfBot(userquestion):
    userquestion = userquestion.lower()
    for eachkey in responses:
        if eachkey in userquestion:
            time.sleep(1)
            return responses[eachkey]
    return "I am sorry, I don't understand your question."


# take user input
while True:
    userInput = input("Please ask your question: ")
    reply = getResponseOfBot(userInput)
    print("Bot Response:", reply )
    if "bye" in userInput.lower():
        print("Goodbye! Have a great day ahead.")
        break