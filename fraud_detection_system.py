import csv

class Transaction:
    def __init__(self, transaction_id, customer_id, amount, transaction_type, location, time, status):
        self.transaction_id = transaction_id
        self.customer_id = customer_id
        self.amount = float(amount)
        self.transaction_type = transaction_type
        self.location = location
        self.time = time
        self.status = status

    def is_high_amount(self):
        return self.amount > 100000

    def is_suspicious_location(self):
        return self.location in ["Unknown", "Foreign"]

    def is_odd_time(self):
        hour = int(self.time.split(":")[0])
        return hour < 6  # Night transactions

    def fraud_score(self):
        score = 0
        if self.is_high_amount():
            score += 2
        if self.is_suspicious_location():
            score += 2
        if self.is_odd_time():
            score += 1
        return score

    def fraud_status(self):
        if self.fraud_score() >= 3:
            return "High Risk"
        elif self.fraud_score() == 2:
            return "Medium Risk"
        else:
            return "Low Risk"


class FraudAnalyzer:
    def __init__(self):
        self.transactions = []

    def load_data(self, filename):
        with open(filename, mode="r") as file:
            reader = csv.DictReader(file)
            for row in reader:
                txn = Transaction(
                    row["transaction_id"],
                    row["customer_id"],
                    row["amount"],
                    row["transaction_type"],
                    row["location"],
                    row["time"],
                    row["status"]
                )
                self.transactions.append(txn)

    def show_transactions(self):
        print("\nTransaction Analysis Report")
        print("-" * 80)
        for txn in self.transactions:
            print(
                f"ID: {txn.transaction_id}, "
                f"Customer: {txn.customer_id}, "
                f"Amount: {txn.amount}, "
                f"Location: {txn.location}, "
                f"Risk: {txn.fraud_status()}"
            )

    def high_risk_transactions(self):
        return [txn for txn in self.transactions if txn.fraud_status() == "High Risk"]

    def total_transactions(self):
        return len(self.transactions)

    def suspicious_count(self):
        return len(self.high_risk_transactions())


# Main Execution
analyzer = FraudAnalyzer()
analyzer.load_data("transactions.csv")

analyzer.show_transactions()

print("\nTotal Transactions:", analyzer.total_transactions())
print("High Risk Transactions:", analyzer.suspicious_count())

print("\nList of High Risk Transactions:")
for txn in analyzer.high_risk_transactions():
    print(f"{txn.transaction_id} - Amount: {txn.amount} - Location: {txn.location}")
