import logging

logging.basicConfig(
    filename="find_missing_number.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def find_missing_number(lst: list, n: int) -> int:
    """
    Find the missing number in a list containing numbers from 1 to N.
    
    Parameters:
        lst (list): List containing numbers from 1 to N with one number missing
        n (int): The value of N
        
    Returns:
        int: The missing number
    """
    logging.info("Starting missing number calculation")

    expected_sum = n * (n + 1) // 2
    actual_sum = sum(lst)

    missing_number = expected_sum - actual_sum

    logging.info(f"Input list: {lst}")
    logging.info(f"Expected sum (1 to {n}): {expected_sum}")
    logging.info(f"Actual sum of list: {actual_sum}")
    logging.info(f"Missing number found: {missing_number}")

    return missing_number



lst = [1, 2, 4, 5, 6] 
n = 6

result = find_missing_number(lst, n)

print("Input List:", lst)
print("Missing Number:", result)