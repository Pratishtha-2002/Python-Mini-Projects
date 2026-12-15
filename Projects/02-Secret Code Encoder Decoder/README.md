## Secret Code Encoder & Decoder

Combines encoding and decoding in a single program to turn plain text into a secret code (encode) and convert it back (decode).

## How It Works

• Mode selection: Uses if-elif-else to check whether the user chose encode or decode.

• Encode: Cleans the message with .strip().lower(), replaces a -> @, e -> 3, and i -> 1, then reverses the string using [::-1].

• Decode: Reverses the code back with [::-1], then restores @ -> a, 3 -> e, and 1 -> i.

## How to Run

## bash
python encode decode condition.py

## Sample Input / Output
## Encode 
```
Enter your choice (encode/decode): encode
Enter your secret message: meet me at five
Secret code: 3v1f t@ 3m t33m
```

## Decode
```
Enter your choice (encode/decode): decode
Enter the secret code: 3v1f t@ 3m t33m
Decoded message: meet me at five
```
