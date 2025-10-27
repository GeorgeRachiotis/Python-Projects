class Category:
    def __init__(self,name):
        self.name = name
        self.ledger = []

    def deposit(self,amount,description=""):
        #Add a deposit to the ledger.
        self.ledger.append({'amount': amount, 'description': description})

    def withdraw(self,amount,description=""):
        #Attempt to withdraw. Return True if successful, False otherwise.
        if self.check_funds(amount):
            self.ledger.append({"amount": -amount, "description": description})
            return True
        return False

    def get_balance(self):
        #Return current balance (sum of ledger amounts).
        total = 0
        for item in self.ledger:
            total += item["amount"]
        return total

    def transfer(self,amount,other_category):
        #Transfer amount from this category to other_category.
        #If successful, add a withdrawal to this ledger and a deposit to other ledger.
        if self.check_funds(amount):
            self.withdraw(amount, f"Transfer to {other_category.name}")
            other_category.deposit(amount, f"Transfer from {self.name}")
            return True
        return False

    def check_funds(self,amount):
        #Return True if amount <= balance, False otherwise.
         return amount <= self.get_balance()


    def __str__(self):
        #Return the formatted string representation:
        #Title line centered in 30 chars filled with '*'
        #Each ledger line: first 23 chars of description, amount right-aligned in 7 chars with 2 decimals
        #Final line: 'Total: x.xx'
        title = f"{self.name:*^30}\n"  # center name in 30 characters with '*'
         # Ledger lines
        items = ""
        for entry in self.ledger:
            desc = entry["description"][:23]  # max 23 chars
            amt = f"{entry['amount']:.2f}"
            # Amount should take max 7 chars, right aligned
            items += f"{desc:<23}{amt:>7}\n"

        total_line = f"Total: {self.get_balance():.2f}"
        return title + items + total_line



def create_spend_chart(categories):
   #Build a percentage bar chart of spending per category (withdrawals only).
    #Returns a string that matches the exact formatting required.

    #Calculate total spent for each category (sum of negative amounts)
    spent = []
    total_spent = 0
    for cat in categories:
        cat_spent = 0
        for entry in cat.ledger:
            amt = entry["amount"]
            if amt < 0:
                cat_spent += -amt  # only count withdrawals, make positive
        spent.append(cat_spent)
        total_spent += cat_spent

    #Calculate percentage spent per category (rounded down to nearest 10)
    percentages = []
    for s in spent:
        if total_spent == 0:
            pct = 0
        else:
            pct = int((s / total_spent) * 100)
        # round down to nearest 10
        pct = pct - (pct % 10)
        percentages.append(pct)

    #Build the chart lines from 100 down to 0
    lines = "Percentage spent by category\n"
    for level in range(100, -1, -10):
        # label part: right aligned in 3 spaces, then "| "
        line = f"{level:>3}| "
        for pct in percentages:
            if pct >= level:
                line += "o  "
            else:
                line += "   "
        lines += line + "\n"

    #Separator line (4 spaces then dashes). Number of dashes = 3 * number_of_categories + 1
    dashes = "-" * (3 * len(categories) + 1)
    lines += "    " + dashes + "\n"

    #Category names printed vertically
    # find the longest category name
    names = [cat.name for cat in categories]
    max_len = max(len(n) for n in names)
    # pad names so indexing is safe
    padded = [n.ljust(max_len) for n in names]

    # Each name line starts with 5 spaces, then for each name put char + two spaces
    for i in range(max_len):
        line = "     "  # 5 spaces
        for name in padded:
            line += name[i] + "  "
        lines += line + "\n"

    return lines.rstrip("\n")

#Example:
food = Category("Food")
entertainment = Category("Entertainment")
business = Category("Business")

food.deposit(900, "deposit")
food.withdraw(105.55, "groceries")
food.withdraw(33.40, "restaurant")

entertainment.deposit(900, "deposit")
entertainment.withdraw(33.40, "movie tickets")

business.deposit(900, "deposit")
business.withdraw(10.99, "paper")
business.withdraw(15.89, "client lunch")

food.transfer(50, entertainment)

print(food)
print(entertainment)
print(business)

print(create_spend_chart([business, food, entertainment]))



