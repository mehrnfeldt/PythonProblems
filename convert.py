def covert(decimalNum, dig):
    if decimalNum == 0:
        return "0"
    convertNum = ""
    while decimalNum > 0:
        remainder = decimalNum % dig
        convertNum = str(remainder)+ convertNum
        decimalNum //= dig
    return convertNum


def main():
    print("Welcome to the Decimal Converter!")
    print("This program converts a decimal number to a number in a different base.")
    print("Digits are symbols used to represent numbers. In base-10 (decimal), we use 0-9.")
    print("In other bases, we use a different set of digits. For example, in base-2 (binary), we use 0 and 1.")
    print("In base-8 (octal), we use 0-7. The conversion works by repeatedly dividing the decimal number by the target base")
    print("and collecting the remainders in reverse order.")
    print("\n---")

    while True:
        try:
            base_input = input("Enter the target base (e.g., 2 for binary, 8 for octal, 16 for hexadecimal) or 'q' to quit: ")
            if base_input.lower() == 'q':
                break

            base = int(base_input)
            if not (2 <= base <= 36): 
                print("Error: Base must be between 2 and 36.")
                continue

            decimal_input = int(input("Enter the decimal number to convert: "))
            if decimal_input < 0:
                print("Error: Please enter a non-negative decimal number.")
                continue

            converted_number = covert(decimal_input, base)

            print(f"\n---\nResult:")
            print(f"The decimal number {decimal_input} in base-{base} is: {converted_number}")

        except ValueError:
            print("Invalid input. Please enter valid integers for base and decimal number.")
        except Exception as e:
            print(f"An unexpected error occurred: {e}")
        
        print("\n---")
        
    print("Thank you for using the Decimal Converter!")

if __name__ == "__main__":
    main()
