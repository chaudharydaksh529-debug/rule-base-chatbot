import re, random
from colorama import Fore, init

inti(autoreset = True)

destinatinos ={
    'beaches': ["Bali", "Maldives", "Phuket"],
    "Mountains": ["Swiss Alps", "Rocky Mountains","Himalyas"]
}

jokes = [
    "Why dont programers like nature? too many Bugs"
    "why did the computer go to the doctor? because it had virus"
]

def normalize_input(text):
    return re.sub(r"\s+", " ", text.strip().lower())

def recommend():
    print(Fore.CYAN + "TravelBot: Beaches, Mountains, or cities?")
    preference = input(Fore.YELLOW + "You :")
    preference = normalize_input(preference)

    if preference in destinations:
        suggestion = random.choice(destinations[preference])
        print(Fore.GREEN + f"TravelBot: How about {suggestion}?")
        print(Fore.CYAN + "TravelBot: Do you like it? (yes/no)")
        answer = input(Fore.YELLOW + "You :").lower()


        if answer =="yes":
            print(Fore.GREEN + f"TravelBot: Awesome! Enjoy {suggestion}!")

        elif answer == "no":
            print(Fore.RED + "TravelBot: Lets try another.")
            recommend()
        else:
            print(Fore.RED + "TravelBot: I'll suggest again.")
            recommend()
        
    else:
        print(Fore.RED + "TravelBot: Sorry, I dont have thet type of destination.")
        recommend()

def packing_tips():
    print(Fore.CYAN + "TravelBot: Where to?")
    location = normalize_input(input(Fore.YELLOW + "You :"))
    print(Fore.CYAN + "TravelBot: How many days ?")
    days = input (Fore.YELLOW +" You :")

    print(Fore.GREEN + f"TravelBot: Packing tips for {days} days in {location}:")
    print(Fore.GREEN + "- Pack versatile clothes.")
    print(Fore.GREEN + "- Bring chargers/adapters.")
    print(Fore.GREEN + "- Check the weather forecast.")

def tell_joke():
    print(Fore.YELLOW + f"TravelBot: {random.choice(jokes)}")

def show_help():
    print(Fore.MAGENTA + "\nI can:")
    print(Fore.GREEN + "- Suggest travel spots (say 'recommendation')")
    print(Fore.GREEN + "- Offer packing tips (say 'packing')")
    print(Fore.GREEN + "- Tell a joke (say 'joke')")
    print(Fore.CYAN + "Type 'exit' or 'bye' to end.\n")

def chat():
    print(Fore.CYAN + "Hello! I'm TravelBot.")
    name = input(Fore.YELLOW + "Your name? ")
    print(Fore.GREEN + f"Nice to meet you, {name}!")
    show_help()

    while True:
        user_input = input(Fore.YELLOW + f" {name}:")
        user_input = normailze_input(user_input)

        if "recommend" in user_input:
            recommend()
        elif "pack" in user_input:
            packing_tips()
        elif "joke" in user_input:
            tell_joke()
        elif"help" in user input:
            show_help()
        elif "exit" in user_input:
            print(Fore.CYAN + "TravelBot: Safe travels! GoodBye!")
            break
        else:
            print(Fore.RED + "TravelBot: Could you rephrase")
        
if __name__ == "__main__":
    chat()

    