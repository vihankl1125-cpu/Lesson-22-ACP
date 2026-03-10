import requests

def get_joke(category):
    url = f"https://v2.jokeapi.dev/joke/{category}"

    response = requests.get(url)

    if response.status_code == 200:
        data = response.json()

        if data["type"] == "single":
            print("Useless Joke:", data["joke"])
        else:
            print("Useless Joke:", data["setup"])
            print(data["delivery"])
    else:
        print("Could not retrieve a joke.")

while True:
    category = input("Enter category (Programming, Pun, Spooky) or 'exit': ")

    if category.lower() == "exit":
        break

    get_joke(category)