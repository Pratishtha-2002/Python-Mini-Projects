secret_code = input("Enter the secret code: ").strip()
unreversed = secret_code[::-1]
original_message = unreversed.replace("*", "a").replace("3", "e").replace("1", "i")
print("Decoded message:", original_message)