def calculate_total(price, quantity):
    return price * quantity

total = calculate_total(10, 5)

print(total)

#if total >= 30:
#    print("Discount available")
#else:
 #   print("No discount")

if total >= 50:
    print("Big discount")
elif total >= 30:
    print("Small discount")
else:
    print("No discount")    

assert total == 50

results = [True, False, True, True]

passed = 0

for result in results:
    if result:
        passed += 1

print(passed)

failed = 0

for result in results:
    if not result:
        failed += 1

print(failed)

total_tests = len(results)

pass_rate = passed / total_tests * 100

print(pass_rate)

bugs = [
    {"id": 1, "severity": "High"},
    {"id": 2, "severity": "Low"},
    {"id": 3, "severity": "High"}
]

def count_high_bugs(bugs):
    high_bugs = 0

    for bug in bugs:
        if bug["severity"] == "High":
            high_bugs += 1

    return high_bugs

print(count_high_bugs(bugs))
