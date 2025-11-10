# --- Data Setup (Given) ---
VALID_CHARS = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789 "

database_rows = [
    "Username: user123, Email: test@example.com",
    "Error! Invalid entry on line 45.",
    "ProductID: #123-456 (Handle with care)",
    "All systems are go..."
]
total_error_count = 0

for row in database_rows:
    for char in row:
        if char not in VALID_CHARS:
            total_error_count += 1


print(f"The grand total of all invalid characters found is: {total_error_count}")