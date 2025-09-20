# ------------------------------
# Python Sets Adventure Assignment
# ------------------------------

# Task 1: Flight Route Comparison
print("=== Task 1: Flight Route Comparison ===")

our_routes = {"LAX", "JFK", "CDG", "DXB"}
competitor_routes = {"JFK", "CDG", "LHR", "BKK"}

# 1. Destinations that both airlines fly to
common_routes = our_routes & competitor_routes
print("Destinations both airlines fly to:", common_routes)

# 2. Destinations unique to our airline
unique_to_us = our_routes - competitor_routes
print("Destinations unique to our airline:", unique_to_us)

# 3. Destinations that neither airline shares (union - intersection)
all_routes = our_routes | competitor_routes
neither_shared = all_routes - common_routes
print("Destinations that neither airline shares:", neither_shared)


# Task 2: Duplicate Entries Cleanup
print("\n=== Task 2: Duplicate Entries Cleanup ===")

customer_ids = ["C001", "C002", "C003", "C002", "C001", "C004"]

# Convert list to set to remove duplicates
unique_customer_ids = set(customer_ids)

print("Unique customer IDs:", unique_customer_ids)

# ------------------------------
# End of Assignment
# ------------------------------
