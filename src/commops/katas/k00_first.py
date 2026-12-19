def mean(numbers: list[float]) -> float: 
    if not numbers:
        raise ValueError("The list is empty, cannot compute mean.")
    return sum(numbers) / len(numbers) 
