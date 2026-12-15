message = input("Enter your secret message: ").strip().lower()
encoded = message.replace("a", "*").replace("e", "3").replace("i", "1")
secret_code = encoded[::-1]
print("Secret Code:", secret_code)