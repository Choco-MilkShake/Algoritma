# --- Data Setup (Given) ---
VALID_CHARS = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ0123456789 "

database_rows = [
    "Username: user123, Email: test@example.com",
    "Error! Invalid entry on line 45.",
    "ProductID: #123-456 (Handle with care)",
    "All systems are go..."
]
def error_finder(rows_list):
    total_error_count = 0
    for row in rows_list:
        total_error_count += error_finder_char(row)

    return total_error_count
        

def error_finder_char(wleo):
    total = 0
    for char in wleo:
        if char not in VALID_CHARS:
            total += 1

    return total

total_errors = error_finder(database_rows)
print(f"The grand total of all invalid characters found is: {total_errors}")