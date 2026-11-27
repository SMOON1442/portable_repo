def garden_operations(operation_number: int) -> None:
    if operation_number == 0:
        int("abc")
    if operation_number == 1:
        5/0
    if operation_number == 2:
        open("/non/existent/file", "r")
    if operation_number == 3:
        "allo" + 5
    if operation_number == 4:
        print("Operation completed successfully")
    return


def test_error_types():
    for i in range(5):
        try:
            print(f"Testing operation {i}...")
            garden_operations(i)
        except ValueError as ve:
            print(f"Caught ValueError: {ve}")
        except ZeroDivisionError as zde:
            print(f"Cauht ZeroDivisionError: {zde}")
        except FileNotFoundError as fnfe:
            print(f"Caught FileNotFoundError: {fnfe}")
        except TypeError as te:
            print(f"Caught TypeError: {te}")

if __name__ == "__main__":
    print("=== Garden Error Types Demo ===")
    test_error_types()
    print("\nAll error types tested successfully!")
