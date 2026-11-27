def input_temperature(temp_str: str) -> int:
    try:
        number = int(temp_str)
    except ValueError:
        raise
    return number


def test_temperature(temp_str: str) -> None:
    print(f"Input data is '{temp_str}'")
    try:
        print(f"Temperature is now {input_temperature(temp_str)}°C")
    except ValueError as exc:
        print(f"Caught input_temperature error : {exc}")


if __name__ == "__main__":
    print("=== Garden Temperature ===\n")
    test_temperature("25")
    print("\n")
    test_temperature("abc")
    print("\n")
    print("All tests completed - program didn't crash!")
