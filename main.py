def ask_byte(color: str) -> int:
    raw = input(f"Insert {color}: ")
    try:
        value = int(raw)
    except ValueError:
        print(f'"{raw}" is non-numeric value.')
        raise
    if not (0 <= value <= 255):
        print(f'Value "{raw}" is out of the range 0-255.')
        raise ValueError
    return value


def main() -> None:
    print("Program starting.")
    try:
        red = ask_byte("red")
        green = ask_byte("green")
        blue = ask_byte("blue")
        print("RGB Details:")
        print(f"- Red {red}")
        print(f"- Green {green}")
        print(f"- Blue {blue}")
        print(f"- Hex #{red:02x}{green:02x}{blue:02x}")
        print(f"- R-byte(base-2): {red:08b}")
        print(f"- G-byte(base-2): {green:08b}")
        print(f"- B-byte(base-2): {blue:08b}")
    except ValueError:
        print("Couldn't perform the designed task due to the invalid input values.")
    print("Program ending.")


if __name__ == "__main__":
    main()
