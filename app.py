import requests

API_URL = "https://official-joke-api.appspot.com/random_joke"


def get_joke():
    response = requests.get(API_URL, timeout=10)
    response.raise_for_status()
    return response.json()


def main():
    try:
        joke = get_joke()
    except requests.RequestException as error:
        print(f"Erreur lors de l'appel à l'API : {error}")
        raise SystemExit(1)
    print(joke["setup"])
    print(joke["punchline"])


if __name__ == "__main__":
    main()



