import calendar

# Display all month names
for month in calendar.month_name:
    if month:  # skip the empty string at index 0
        print(month)