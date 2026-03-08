import re, random
from colorama import Fore, init

init(autoreset=True )

destinations = {
    "cities":["New york", "Paris", "Cairo"],
    "mountains":["Mount Everest", "K2", "Kangchenjunga"]

}
cars =[
    "which car brand is the best? Tesla",
    "why do cars have airbags? Because they want to be safe!"
]

jokes =[
    "what do we call a bee in america? A USB",
    "why do computer visit a doctor? Because it has a virus!"
]
def clean(text):
    return re.sub(r"\s+", " ", text.strip().lower())
    
def recommend():
    preference= input("choose cities or mountains:")
    preference = clean(preference)
    if preference in destinations:
        place = random.choice(destinations[preference])
        print(f"how about {place}?")
        answer = input("do you like it? (yes/no)")
        if answer == "yes":
            print(f"great! have a nice trip to {place}!")
        else:
            print("lets try again")
            recommend()
    else:
        print("unknown destination")


def chat():
    print("Choose recommend or joke")
    user_input = input("choose one:")

    user_input = clean(user_input)

    if "recommend" in user_input:

        recommend()

    elif "joke" in user_input:

        print(random.choice(jokes))

chat()
                


