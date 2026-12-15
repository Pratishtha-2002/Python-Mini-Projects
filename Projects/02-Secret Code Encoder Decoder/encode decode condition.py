choice = input("Enter your choice (encode/decode): ").strip().lower()

if choice == "encode" or choice == "e":
    message = input("Enter your secret message: ").strip().lower()
    encoded = message.replace("a", "*").replace("e", "3").replace("i", "1")
    secret_code = encoded[::-1]
    print("Secret Code:", secret_code)

elif choice == "decode" or choice == "d":
    secret_code = input("Enter the secret code: ").strip()
    unreversed = secret_code[::-1]
    original_message = unreversed.replace("*", "a").replace("3", "e").replace("1", "i")
    print("Decoded message:", original_message)

else:
    print("Wrong choice! Only write 'encode' or 'decode'")