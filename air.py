# AQMAS - Combined Week 1 to Week 12 Code

import pandas as pd
import matplotlib.pyplot as plt
import csv
import os

# -----------------------------
# GLOBAL DATA
# -----------------------------
records = []
timestamps = set()
FILE_NAME = "air_quality.csv"


# -----------------------------
# VALIDATION (Week 4 + Week 11)
# -----------------------------
def validate(timestamp, pm25, pm10):
    try:
        if timestamp.strip() == "":
            raise ValueError("Timestamp cannot be empty")
        if pm25 < 0 or pm10 < 0:
            raise ValueError("Values cannot be negative")
        return True
    except Exception as e:
        print("Error:", e)
        return False


# -----------------------------
# CLASS (Week 6 + 7)
# -----------------------------
class Record:
    def __init__(self, timestamp):
        self.timestamp = timestamp


class PollutantRecord(Record):
    def __init__(self, timestamp, pm25, pm10):
        super().__init__(timestamp)
        self.pm25 = pm25
        self.pm10 = pm10
        self.aqi = self.calculate_aqi()
        self.category = self.get_category()

    def calculate_aqi(self):
        return int((self.pm25 * 0.6) + (self.pm10 * 0.4))

    def get_category(self):
        if self.aqi <= 50:
            return "Good"
        elif self.aqi <= 100:
            return "Moderate"
        elif self.aqi <= 200:
            return "Poor"
        elif self.aqi <= 300:
            return "Very Poor"
        else:
            return "Severe"

    def to_dict(self):
        return {
            "timestamp": self.timestamp,
            "pm25": self.pm25,
            "pm10": self.pm10,
            "aqi": self.aqi,
            "category": self.category
        }


# -----------------------------
# ADD RECORD (Week 1 → 5)
# -----------------------------
def add_record():
    try:
        timestamp = input("Enter timestamp: ")

        if timestamp in timestamps:
            print("Duplicate timestamp not allowed!")
            return

        pm25 = float(input("Enter PM2.5: "))
        pm10 = float(input("Enter PM10: "))

        if validate(timestamp, pm25, pm10):
            p = PollutantRecord(timestamp, pm25, pm10)
            records.append(p.to_dict())
            timestamps.add(timestamp)

            print("✅ Record Added!")
            print("AQI:", p.aqi, "| Category:", p.category)

            if p.aqi > 200:
                print("⚠️ Warning: Dangerous Air Quality!")

    except:
        print("Invalid input!")


# -----------------------------
# VIEW RECORDS (Week 2,3)
# -----------------------------
def view_records():
    if not records:
        print("No records found!")
        return

    print("\nTime\tPM2.5\tPM10\tAQI\tCategory")
    for r in records:
        print(r["timestamp"], r["pm25"], r["pm10"], r["aqi"], r["category"])


# -----------------------------
# SEARCH RECORD (Week 3)
# -----------------------------
def search_record():
    key = input("Enter timestamp to search: ").strip()

    found = False
    for r in records:
        if r["timestamp"] == key:
            print("Found:", r)
            found = True

    if not found:
        print("Record not found!")


# -----------------------------
# FILE HANDLING (Week 8)
# -----------------------------
def save_data():
    if not records:
        print("No data to save!")
        return

    df = pd.DataFrame(records)
    df.to_csv(FILE_NAME, index=False)
    print("💾 Data Saved!")


def load_data():
    global records, timestamps

    if not os.path.exists(FILE_NAME):
        print("No file found!")
        return

    df = pd.read_csv(FILE_NAME)
    records = df.to_dict(orient="records")
    timestamps = set([r["timestamp"] for r in records])

    print("📂 Data Loaded!")


# -----------------------------
# ANALYSIS (Week 12)
# -----------------------------
def analyze_data():
    if not records:
        print("No data available!")
        return

    df = pd.DataFrame(records)

    print("\n📊 Average Values:")
    print(df.mean(numeric_only=True))

    print("\n📊 Maximum Values:")
    print(df.max(numeric_only=True))

    print("\n📊 Minimum Values:")
    print(df.min(numeric_only=True))


# -----------------------------
# MOVING AVERAGE (Week 12)
# -----------------------------
def moving_average():
    if not records:
        print("No data available!")
        return

    df = pd.DataFrame(records)
    df['pm25_avg'] = df['pm25'].rolling(3).mean()

    print("\n📈 Moving Average (PM2.5):")
    print(df[['pm25', 'pm25_avg']])


# -----------------------------
# GRAPH (Week 12)
# -----------------------------
def plot_graph():
    if not records:
        print("No data to plot!")
        return

    df = pd.DataFrame(records)

    plt.plot(df['pm25'], label="PM2.5")
    plt.plot(df['pm10'], label="PM10")

    plt.title("Pollution Trend")
    plt.xlabel("Records")
    plt.ylabel("Values")
    plt.legend()
    plt.show()


# -----------------------------
# MENU SYSTEM (Week 2)
# -----------------------------
def menu():
    while True:
        print("\n===== AQMAS MENU =====")
        print("1. Add Record")
        print("2. View Records")
        print("3. Search Record")
        print("4. Analyze Data")
        print("5. Moving Average")
        print("6. Plot Graph")
        print("7. Save Data")
        print("8. Load Data")
        print("9. Exit")

        choice = input("Enter choice: ")

        if choice == '1':
            add_record()
        elif choice == '2':
            view_records()
        elif choice == '3':
            search_record()
        elif choice == '4':
            analyze_data()
        elif choice == '5':
            moving_average()
        elif choice == '6':
            plot_graph()
        elif choice == '7':
            save_data()
        elif choice == '8':
            load_data()
        elif choice == '9':
            print("Exiting AQMAS...")
            break
        else:
            print("Invalid choice!")


# -----------------------------
# MAIN
# -----------------------------
if __name__ == "__main__":
    menu()