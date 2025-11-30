class UserInputValidator:
    """
    Validates a list of strings and keeps only valid positive integers.
    """

    def validate(self, items: list[str]) -> list[int]:
        valid_numbers = []
        for s in items:
            s = s.strip()
            if s.isdigit():
                n = int(s)
                if n > 0:
                    valid_numbers.append(n)
        return valid_numbers

    def display_validation_message(self, items: list[str]) -> None:
        valid_numbers = self.validate(items)
        print(f"Input: {items}")
        print(f"Valid positive integers: {valid_numbers}")
