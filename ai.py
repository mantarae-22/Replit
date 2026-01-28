def guess_planet(user_input):
    text = user_input.lower()

    if "ring" in text:
        return "Saturn"
    elif "red" in text:
        return "Mars"
    elif "hottest" in text or "hot" in text:
        return "Venus"
    elif "life" in text or "water" in text:
        return "Earth"
    elif "largest" in text:
        return "Jupiter"
    elif "cold" in text or "ice" in text:
        return "Neptune"
    elif "smallest" in text:
        return "Mercury"
    else:
        return "I'm not sure — try adding more details!"

def main():
    print("🌌 Planet Guessing AI Demo")
    print("Ask me a question about a planet!")
    print("Type 'quit' to exit.\n")

    while True:
        question = input("You: ")

        if question.lower() == "quit":
            print("Goodbye! 🚀")
            break

        planet = guess_planet(question)
        print("AI:", planet, "\n")

if __name__ == "__main__":
    main()
