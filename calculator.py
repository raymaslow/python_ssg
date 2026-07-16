def add(*nums):
    total = 0
    # loop through the numbers and add them
    for n in nums:
        total += n
    return total


def subtract(*nums):
    # Check if the user passed any numbers
    if not nums:
        return 0

    # Set first number as starting total
    total = nums[0]

    # Loop through the rest of the numbers and subtract them
    for n in nums[1:]:
        total -= n

    return total


def multiply(*nums):
    total = 1

    # Loop through the numbers and multiply them
    for n in nums:
        total *= n

    return total


def divide(*nums):
    # Check if the user passed any numbers
    if not nums:
        return 0

    # Set first number as starting total
    total = nums[0]

    # Loop through the rest of the numbers and divide them
    for n in nums[1:]:
        if n == 0:
            return "Cannot divide by zero."
        total /= n

    return total


def get_user_input():
    user_action = input(
        "1. Add\n"
        "2. Subtract\n"
        "3. Multiply\n"
        "4. Divide\n"
        "5. Exit\n"
        "What action do you want to perform? "
    )
    user_input = input("Enter the numbers using spaces (e.g. 1 2 3 4):\n")
    return user_input, user_action


def main():
    while True:
        numbers, action = get_user_input()

        # if user just press enter or don't give any input
        if len(numbers) < 1:
            break

        # Convert input into a tuple of integers
        numbers_tuple = tuple(int(x) for x in numbers.split())

        # first check is the user want to exit the program or not
        if action == "5":
            print("You've succefully ended the loop.")
            break
        
        # run our calculator
        match action:
            case "1":
                print(add(*numbers_tuple))
            case "2":
                print(subtract(*numbers_tuple))
            case "3":
                print(multiply(*numbers_tuple))
            case "4":
                print(divide(*numbers_tuple))
            case _:
                print("Invalid choice!")
    

main()