from user_input_validator import UserInputValidator

def main():
    # Create two instances of the class
    validator1 = UserInputValidator()
    validator2 = UserInputValidator()

    # Two different lists of strings to validate
    data1 = ["10", "abc", "25", "-3", "7", "0"]
    data2 = ["5", "9", "x", "  12  ", "3.14", "100"]

    print("Validator 1 results:")
    validator1.display_validation_message(data1)

    print("\nValidator 2 results:")
    validator2.display_validation_message(data2)

if __name__ == "__main__":
    main()
