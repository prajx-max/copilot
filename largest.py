# Python program to find the largest and smallest number in a list

def find_largest_smallest(numbers):
    if not numbers:
        return None, None
    largest = smallest = numbers[0]
    for num in numbers[1:]:
        if num > largest:
            largest = num
        if num < smallest:
            smallest = num
    return largest, smallest

# Example usage
if __name__ == "__main__":
    # Input: list of numbers
    nums = list(map(int, input("Enter numbers separated by space: ").split()))
    
    largest, smallest = find_largest_smallest(nums)
    
    if largest is not None:
        print(f"Largest number: {largest}")
        print(f"Smallest number: {smallest}")
    else:
        print("No numbers provided.")
