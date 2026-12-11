
# Valid login credentials
valid_login_data = {
    "username": "jack",
    "password": "daniel"
}


# Single invalid login example
invalid_login_data = {
    "username": "jackie",
    "password": "chan"
}


# Multiple invalid login scenarios
invalid_login_scenarios = [
    ("wronguser", "daniel"),    # Invalid username
    ("jack", "wrongpass"),      # Invalid password
    ("wronguser", "wrongpass"), # Both invalid
    ("", "daniel"),             # Empty username
    ("jack", "")                # Empty password
]
