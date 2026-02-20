import logging

logging.basicConfig(
    filename="reverse_string.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def reverse_string(s: str) -> str:
    """
    Reverse a given string using a for loop (without slicing).
    
    Parameters:
        s (str): Input string
        
    Returns:
        str: Reversed string
    """
    logging.info("Starting string reversal process")

    reversed_str = ""

    
    for i in range(len(s) - 1, -1, -1):
        reversed_str += s[i]

    logging.info(f"Original string: {s}")
    logging.info(f"Reversed string: {reversed_str}")

    return reversed_str



s = "programming"
result = reverse_string(s)

print("Original String:", s)
print("Reversed String:", result)