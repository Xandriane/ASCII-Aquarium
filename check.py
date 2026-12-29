import hashlib

HASH = "9eb8ceecfe67f7d23afaebfcaaccc8b8d5ae72463a4282925f9dbf7843a280d3"

guess = input("Flag: ").strip()
if hashlib.sha256(guess.encode()).hexdigest() == HASH:
    print("Correct!")
else:
    print("Not yet.")