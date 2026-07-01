# Step 1: Get the specified range from the user
start = int(input("Enter the starting number of the range: "))
end = int(input("Enter the ending number of the range: "))

# Initialize empty lists to store the sorted values
all_squares = []
even_squares = []
odd_squares = []

# Step 2: Calculate squares and separate them into odd/even
# We use end + 1 to make the ending number inclusive
for num in range(start, end + 1):
    square = num ** 2
    all_squares.append(square)
    
    # Check if the square value is even or odd
    if square % 2 == 0:
        even_squares.append(square)
    else:
        odd_squares.append(square)

# Step 3: Display the results to the user
print(f"\nAll square values between {start} and {end}: {all_squares}")
print(f"Even square values: {even_squares}")
print(f"Odd square values: {odd_squares}")

