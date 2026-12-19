import csv
from pathlib import Path


BASE_DIR = Path(__file__).resolve().parent
DATASET_PATH = BASE_DIR / "spam.csv"
TARGET_PER_CATEGORY = 500


SPAM_TEMPLATES = [
    "Congratulations {name}! You have won a {prize}. Claim it now at {domain}.",
    "Urgent: Your {prize} is waiting. Reply with {code} before {deadline}.",
    "Exclusive offer for {name}: get {amount} cashback when you click {domain}.",
    "You are selected for a {prize}. Confirm your details immediately.",
    "Act now to receive a {prize} worth {amount}. Limited time offer.",
    "Your account has been selected for a {prize}. Verify at {domain}.",
    "Free {prize} available today. Click {domain} and claim it now.",
    "Winner alert! Ticket {ticket} has won {amount}. Reply to collect.",
    "Claim your {prize} before {deadline}. No purchase required.",
    "Dear {name}, you have received {amount} as a reward. Confirm now.",
    "Special promotion: {amount} reward for completing this offer.",
    "Your payment is ready. Click {domain} to receive your {amount}.",
    "Get a free {prize} today by visiting {domain} before {deadline}.",
    "Congratulations! Ticket {ticket} is the lucky winner of {amount}.",
    "Immediate action required: unlock your {prize} at {domain}.",
    "You have been chosen for an exclusive {prize}. {action} today.",
    "Earn {amount} from home with this simple opportunity. Start now.",
    "Limited offer: buy one and receive a free {prize}. Visit {domain}.",
    "Your lucky number {ticket} has won {amount}. Claim before {deadline}.",
    "Final notice: your {prize} expires today. Confirm at {domain}.",
    "Get rich quickly with this verified offer. Deposit {amount} today.",
    "Receive a {prize} instantly when you {action} through {domain}.",
    "Amazing reward waiting for {name}. Enter code {code} to claim.",
    "You qualify for {amount} cash reward. {action} now to receive it.",
]


HAM_TEMPLATES = [
    "Hi {name}, please review the {topic} document before {deadline}.",
    "Hello {name}, can we schedule the {topic} meeting for {date} at {time}?",
    "The {project} team has uploaded the latest {file} for your review.",
    "Reminder: {topic} starts at {time} on {date} in {location}.",
    "Please send the {file} for the {project} project by {deadline}.",
    "Thanks for your email. I will respond about {topic} tomorrow.",
    "Can you share the {topic} notes from our meeting on {date}?",
    "The {project} update is ready. Please check the attached {file}.",
    "Hi {name}, I have added your comments to the {topic} report.",
    "Our team will discuss {topic} at {time} in {location}.",
    "Please confirm whether you can attend the {project} review on {date}.",
    "I have completed the {topic} task and sent the updated {file}.",
    "Hello {name}, let us meet at {location} to discuss {project}.",
    "The {topic} deadline is {deadline}. Please submit your work on time.",
    "Attached is the {file} for the {project} presentation.",
    "Could you review the {topic} section and reply with your feedback?",
    "A reminder that the {project} call is scheduled for {date} at {time}.",
    "Hi {name}, I am available for a call about {topic} after {time}.",
    "Please add your name to the {project} attendance sheet.",
    "The {topic} report has been approved by {person}.",
    "Thank you for attending the {project} session yesterday.",
    "I will share the final {file} after the {topic} review.",
    "Can we move the {topic} discussion to {date} at {time}?",
    "Your appointment for {topic} is confirmed at {location} on {date}.",
]


SPAM_VARIANTS = [
    {"name": "Rahul", "prize": "cash prize", "amount": "$500", "domain": "reward-now.example", "code": "WIN500", "deadline": "tonight", "action": "Click", "ticket": "A123"},
    {"name": "Priya", "prize": "gift card", "amount": "$250", "domain": "claim-prize.example", "code": "GIFT250", "deadline": "Friday", "action": "Reply", "ticket": "B456"},
    {"name": "Aman", "prize": "laptop", "amount": "$1,000", "domain": "lucky-win.example", "code": "LAPTOP1", "deadline": "24 hours", "action": "Verify", "ticket": "C789"},
    {"name": "Neha", "prize": "vacation package", "amount": "$2,000", "domain": "travel-deal.example", "code": "TRAVEL2", "deadline": "tomorrow", "action": "Confirm", "ticket": "D012"},
    {"name": "Vikram", "prize": "smartphone", "amount": "$750", "domain": "phone-reward.example", "code": "PHONE75", "deadline": "midnight", "action": "Submit", "ticket": "E345"},
    {"name": "Kiran", "prize": "shopping voucher", "amount": "$300", "domain": "voucher-now.example", "code": "SHOP300", "deadline": "this week", "action": "Open", "ticket": "F678"},
    {"name": "Simran", "prize": "bonus payment", "amount": "$850", "domain": "bonus-alert.example", "code": "BONUS85", "deadline": "today", "action": "Click", "ticket": "G901"},
    {"name": "Arjun", "prize": "golden ticket", "amount": "$5,000", "domain": "gold-win.example", "code": "GOLD500", "deadline": "Sunday", "action": "Reply", "ticket": "H234"},
    {"name": "Riya", "prize": "free cruise", "amount": "$3,000", "domain": "cruise-prize.example", "code": "CRUISE3", "deadline": "48 hours", "action": "Confirm", "ticket": "I567"},
    {"name": "Sahil", "prize": "reward points", "amount": "$400", "domain": "points-reward.example", "code": "POINT40", "deadline": "Monday", "action": "Verify", "ticket": "J890"},
    {"name": "Pooja", "prize": "cash bonus", "amount": "$600", "domain": "cash-now.example", "code": "CASH600", "deadline": "now", "action": "Submit", "ticket": "K123"},
    {"name": "Nikhil", "prize": "electronic device", "amount": "$900", "domain": "device-win.example", "code": "DEVICE9", "deadline": "Tuesday", "action": "Open", "ticket": "L456"},
    {"name": "Anjali", "prize": "exclusive voucher", "amount": "$150", "domain": "exclusive-deal.example", "code": "EX150", "deadline": "one hour", "action": "Click", "ticket": "M789"},
    {"name": "Deepak", "prize": "holiday package", "amount": "$1,500", "domain": "holiday-win.example", "code": "HOLIDAY", "deadline": "Wednesday", "action": "Reply", "ticket": "N012"},
    {"name": "Meera", "prize": "monthly reward", "amount": "$700", "domain": "monthly-prize.example", "code": "MONTH70", "deadline": "this evening", "action": "Confirm", "ticket": "O345"},
    {"name": "Rohan", "prize": "premium membership", "amount": "$450", "domain": "premium-reward.example", "code": "PREM450", "deadline": "in 12 hours", "action": "Verify", "ticket": "P678"},
    {"name": "Isha", "prize": "shopping bonus", "amount": "$350", "domain": "shopping-win.example", "code": "SHOP350", "deadline": "Thursday", "action": "Submit", "ticket": "Q901"},
    {"name": "Varun", "prize": "lucky draw entry", "amount": "$4,000", "domain": "draw-prize.example", "code": "DRAW400", "deadline": "Saturday", "action": "Open", "ticket": "R234"},
    {"name": "Tanvi", "prize": "digital reward", "amount": "$550", "domain": "digital-bonus.example", "code": "DIG550", "deadline": "before noon", "action": "Click", "ticket": "S567"},
    {"name": "Aditya", "prize": "super prize", "amount": "$10,000", "domain": "super-win.example", "code": "SUPER10", "deadline": "immediately", "action": "Reply", "ticket": "T890"},
]


HAM_VARIANTS = [
    {"name": "Rahul", "topic": "project", "date": "Monday", "time": "10 AM", "project": "website", "file": "report", "deadline": "Friday", "location": "Conference Room A", "person": "Dr. Sharma"},
    {"name": "Priya", "topic": "design", "date": "Tuesday", "time": "11 AM", "project": "mobile app", "file": "wireframes", "deadline": "Wednesday", "location": "Meeting Room 2", "person": "Prof. Verma"},
    {"name": "Aman", "topic": "research", "date": "Wednesday", "time": "2 PM", "project": "AI model", "file": "results", "deadline": "Thursday", "location": "Lab 3", "person": "Dr. Singh"},
    {"name": "Neha", "topic": "testing", "date": "Thursday", "time": "3 PM", "project": "database", "file": "test plan", "deadline": "Monday", "location": "Room 101", "person": "Mr. Kapoor"},
    {"name": "Vikram", "topic": "budget", "date": "Friday", "time": "9 AM", "project": "college portal", "file": "summary", "deadline": "Tuesday", "location": "Admin Office", "person": "Ms. Rao"},
    {"name": "Kiran", "topic": "security", "date": "Saturday", "time": "4 PM", "project": "cloud system", "file": "audit notes", "deadline": "Sunday", "location": "Server Room", "person": "Dr. Bose"},
    {"name": "Simran", "topic": "interview", "date": "Monday", "time": "12 PM", "project": "placement", "file": "schedule", "deadline": "Friday", "location": "Training Hall", "person": "Ms. Iyer"},
    {"name": "Arjun", "topic": "coding", "date": "Tuesday", "time": "5 PM", "project": "web dashboard", "file": "source code", "deadline": "Saturday", "location": "Computer Lab", "person": "Prof. Das"},
    {"name": "Riya", "topic": "marketing", "date": "Wednesday", "time": "1 PM", "project": "product launch", "file": "presentation", "deadline": "Monday", "location": "Seminar Hall", "person": "Mr. Mehta"},
    {"name": "Sahil", "topic": "documentation", "date": "Thursday", "time": "10 AM", "project": "API", "file": "manual", "deadline": "Tuesday", "location": "Library", "person": "Dr. Nair"},
    {"name": "Pooja", "topic": "evaluation", "date": "Friday", "time": "11 AM", "project": "final year", "file": "rubric", "deadline": "Wednesday", "location": "Department Office", "person": "Prof. Gupta"},
    {"name": "Nikhil", "topic": "deployment", "date": "Saturday", "time": "2 PM", "project": "backend", "file": "deployment guide", "deadline": "Thursday", "location": "Lab 4", "person": "Mr. Jain"},
    {"name": "Anjali", "topic": "requirements", "date": "Monday", "time": "3 PM", "project": "student portal", "file": "requirements list", "deadline": "Friday", "location": "Room 204", "person": "Ms. Patel"},
    {"name": "Deepak", "topic": "database", "date": "Tuesday", "time": "9 AM", "project": "library system", "file": "schema", "deadline": "Monday", "location": "Database Lab", "person": "Dr. Roy"},
    {"name": "Meera", "topic": "UI review", "date": "Wednesday", "time": "4 PM", "project": "attendance app", "file": "screenshots", "deadline": "Saturday", "location": "Design Studio", "person": "Prof. Menon"},
    {"name": "Rohan", "topic": "performance", "date": "Thursday", "time": "12 PM", "project": "analytics", "file": "benchmark", "deadline": "Sunday", "location": "Innovation Lab", "person": "Ms. Sen"},
    {"name": "Isha", "topic": "meeting", "date": "Friday", "time": "1 PM", "project": "robotics", "file": "agenda", "deadline": "Tuesday", "location": "Workshop", "person": "Dr. Joshi"},
    {"name": "Varun", "topic": "training", "date": "Saturday", "time": "10 AM", "project": "machine learning", "file": "worksheet", "deadline": "Wednesday", "location": "Training Lab", "person": "Prof. Khan"},
    {"name": "Tanvi", "topic": "feedback", "date": "Monday", "time": "5 PM", "project": "chatbot", "file": "feedback form", "deadline": "Thursday", "location": "Room 305", "person": "Mr. Chatterjee"},
    {"name": "Aditya", "topic": "exam", "date": "Tuesday", "time": "8 AM", "project": "coursework", "file": "timetable", "deadline": "Friday", "location": "Exam Hall", "person": "Dr. Mishra"},
]


def load_existing_rows():
    if not DATASET_PATH.exists():
        return []

    with DATASET_PATH.open("r", encoding="utf-8", newline="") as file:
        reader = csv.DictReader(file)
        return [
            {"Category": row["Category"].strip().lower(), "Message": row["Message"].strip()}
            for row in reader
            if row.get("Category") and row.get("Message")
        ]


def generate_rows():
    existing = load_existing_rows()
    existing_messages = {row["Message"].lower() for row in existing}
    counts = {
        category: sum(row["Category"] == category for row in existing)
        for category in ("spam", "ham")
    }

    generated = []
    for category, templates, variants in (
        ("spam", SPAM_TEMPLATES, SPAM_VARIANTS),
        ("ham", HAM_TEMPLATES, HAM_VARIANTS),
    ):
        for template in templates:
            for variant in variants:
                if counts[category] >= TARGET_PER_CATEGORY:
                    break

                message = template.format(**variant)
                normalized = message.lower()
                if normalized in existing_messages:
                    continue

                generated.append({"Category": category, "Message": message})
                existing_messages.add(normalized)
                counts[category] += 1

    rows = existing + generated
    for category in ("spam", "ham"):
        count = sum(row["Category"] == category for row in rows)
        if count < TARGET_PER_CATEGORY:
            raise RuntimeError(
                f"Could not generate enough {category} examples: only {count} available"
            )

    return rows


def main():
    rows = generate_rows()
    with DATASET_PATH.open("w", encoding="utf-8", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=["Category", "Message"])
        writer.writeheader()
        writer.writerows(rows)

    counts = {
        category: sum(row["Category"] == category for row in rows)
        for category in ("spam", "ham")
    }
    print(f"Dataset saved to {DATASET_PATH}")
    print(f"Total rows: {len(rows)}")
    print(f"Spam: {counts['spam']} | Ham: {counts['ham']}")


if __name__ == "__main__":
    main()
