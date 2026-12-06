# 🛂 Access Control Scanner Challenge
#
# 1. Create a set of revoked badge numbers.
# 2. Create two empty lists: "approved" and "denied".
# 3. Start a loop to collect visitor info:
#    - Ask for the visitor's name (or type "done" to finish).
#    - If the name is "done", exit the loop.
#    - Otherwise, ask for their badge number.
#    - Check if the badge is revoked:
#        • If revoked: add the name to "denied" and display "ACCESS DENIED".
#        • If not: add the name to "approved" and display "ACCESS GRANTED".
# 4. Print the final "Access Summary" for "✅ Approved Visitors" & "⛔️ Denied Visitors":
#    - Sort both lists alphabetically.
#    - Display the total number of approved and denied visitors.


badges = {1111, 2222, 3333}  # Revoked badges

approved = []
denied = []

while True:
    name = input("Enter your name or 'done' to finish: ")

    if name.lower() == "done":
        break

    badge_number = input("Enter your badge number: ")

    if int(badge_number) in badges:
        denied.append(name)
        print("ACCESS DENIED")
    else:
        approved.append(name)
        print("ACCESS GRANTED")

print("\n===== ACCESS SUMMARY =====")

print("\n✅ Approved Visitors:")
for visitor in sorted(approved):
    print(visitor)

print("\n⛔ Denied Visitors:")
for visitor in sorted(denied):
    print(visitor)

print(f"\nTotal Approved: {len(approved)}")
print(f"Total Denied: {len(denied)}")



n = 23
try:
    with open("loops.py","r") as l:  
        for line in l: 
            print(n+line)
except TypeError:
    print("cant add a string and an int")
