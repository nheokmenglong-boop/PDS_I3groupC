#For user in put by them
total_seconds = int(input("Enter the total seconds:"))

def convert_time(total_seconds):
    # (a) Compute parts using floor division and modulo
    hours = total_seconds // 3600
    remaining_seconds = total_seconds % 3600
    minutes = remaining_seconds // 60
    seconds = remaining_seconds % 60
    
    print(f"{total_seconds} seconds = {hours} h {minutes} min {seconds} s")
    
    # (b) Rebuild and check
    rebuilt_total = (hours * 3600) + (minutes * 60) + seconds
    check_status = rebuilt_total == total_seconds
    print(f"Check: {check_status}")

# Run main exercise value
#convert_time(9875)
#For user in put by them

# (c) Test with other required test cases
print("\n--- Additional Tests ---")
for test_val in [0, 60, 3600, 3661]:
    convert_time(test_val)
