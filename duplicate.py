import logging

logging.basicConfig(
    filename="remove_duplicates.log",
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def remove_duplicates(lst: list) -> list:
    """
    Remove duplicate elements from a list while preserving order.
    
    Parameters:
        lst (list): Input list containing elements
        
    Returns:
        list: New list with duplicates removed (order preserved)
    """
    logging.info("Starting duplicate removal process")

    seen = set()
    result = []

    for item in lst:
        if item not in seen:
            seen.add(item)
            result.append(item)

    logging.info(f"Original list: {lst}")
    logging.info(f"List after removing duplicates: {result}")

    return result



lst = [1, 2, 3, 2, 4, 1, 5, 3, 6]
result = remove_duplicates(lst)

print("Original List:", lst)
print("List After Removing Duplicates:", result)