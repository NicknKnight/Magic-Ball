import random
answer = ["yes", "maybe", "hard to say", "try again", "maybe in your next life", "absolutely"]
# Ask a question
def ask_ball():
    print("Welcome to the game!")
    name = input("What is your name?")

    #Capitalize the name
    cap_name = name.upper()

    #Capitalize the word question
    question = input("What is your question? ")

    # Capitalize questions
    cap_question = question.upper()

    # Create random number that are connected to answers
    randomizer = random.randint(1,6)
    selected_answer = answer[randomizer - 1]

    #Asking the computer you want to play again
    ask_again = input("Would you like to play again? ")
    play_again(ask_again)

def play_again(user_answer):
    more = user_answer.upper()
    if more == "Yes":
        ask_ball()
    elif more == "No":
        print()
    else:
        print("Please enter yes/no!")


ask_ball()
    

    

