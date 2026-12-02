from mailroom import count_total, count_by_group, count_consented

PATH = "data/subscribers.csv"

assert count_total(PATH) == 24, "total should be 24"

groups = count_by_group(PATH)
assert groups.get("tea-curious") == 8, "tea-curious should be 8"
assert groups.get("gift-buyers") == 8, "gift-buyers should be 8"
assert groups.get("daily-drinkers") == 8, "daily-drinkers should be 8"

assert count_consented(PATH) == 24, "consented should be 24"

print("All checks pass.")
