# 📱 Phone Number Formatter
#
# 1. Ask the user to enter a U.S. phone number in **any format**.
# 2. Use .strip() to remove any leading/trailing spaces.
# 3. Replace common separators (-, (, ), .) with spaces.
# 4. Use .split() to break into chunks, then .join() to merge the digits.
# 5. Check if the cleaned number has **exactly 10 digits**.
# 6. If yes, format it like this: (123) 456-7890
# 7. If not, print an error message: "Please enter exactly 10 digits."

def get_cameroon_number():
    while True:
        user_input = input("What is your number? : ").strip()

        # Extract only the digits into a clean string instantly
        cleaned_number = "".join([char for char in user_input if char.isdigit()])

        # Validate length for Cameroon formats (9 digits local, or 12 digits with 237)
        length = len(cleaned_number)

        is_local_valid = length == 9
        is_international_valid = length == 12 and cleaned_number.startswith(
            "237"
        )

        if is_local_valid or is_international_valid:
            print(f"Success! Valid number processed: {cleaned_number}")
            return cleaned_number
        else:
            print(
                "Invalid number. Please enter a valid 9-digit local number or include 237. Try again.\n"
            )


# Run the function
my_number = get_cameroon_number()

