
#done By ai , i failed to make a proper encryption algortihm 
ALPHABET = "0123456789ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz"
CHAR_TO_IDX = {ch: i for i, ch in enumerate(ALPHABET)}


def get_input() -> str:
    while True:
        message = input("Enter The Message: ").strip()
        if message:
            return message
        print("You can't enter nothing.")


def encrypt(value: str) -> str:
    indices = [CHAR_TO_IDX[ch] for ch in value if ch in CHAR_TO_IDX]
    payload = "".join(f"{idx:02d}" for idx in indices)
    return f"{payload}00{len(indices):04d}"


def decrypt(token: str) -> str:
    length = int(token[-4:])
    payload = token[:-6]  # drops 4-digit length + "00" separator
    expected_len = length * 2
    if len(payload) != expected_len:
        raise ValueError(f"Length mismatch: expected {expected_len}, got {len(payload)}")

    chars = []
    for i in range(0, expected_len, 2):
        idx = int(payload[i : i + 2])
        if idx >= len(ALPHABET):
            raise ValueError(f"Index out of range: {idx}")
        chars.append(ALPHABET[idx])
    return "".join(chars)


encoded = encrypt("How are 8You 9Doing my great firend ")
print(CHAR_TO_IDX )
print("Encoded:", encoded)
print("Decoded:", decrypt(encoded))