import random
import string


def encode(message):
    """
    Encodes a message into a secret format.
    Rules:
    - If length <= 3, reverse the message
    - Else: move first character to end and add random prefix & suffix
    """
    if len(message) <= 3:
        return message[::-1]

    message = message[1:] + message[0]
    prefix = ''.join(random.choices(string.ascii_letters, k=3))
    suffix = ''.join(random.choices(string.ascii_letters, k=3))

    return prefix + message + suffix


def decode(message):
    """
    Decodes a secret encoded message back to original form.
    """
    if len(message) <= 3:
        return message[::-1]

    message = message[3:-3]
    message = message[-1] + message[:-1]

    return message


while True:
    choice = input("\nType 'e' to Encode, 'd' to Decode (q to quit): ").lower()

    if choice == 'q':
        print("Exiting program...")
        break

    if choice not in ['e', 'd']:
        print("Invalid choice! Please enter 'e', 'd', or 'q'.")
        continue

    user_message = input("Enter your message: ")

    words = user_message.split(" ")
    result = []

    for word in words:
        if choice == 'e':
            result.append(encode(word))
        else:
            result.append(decode(word))

    print("Result:", " ".join(result))
