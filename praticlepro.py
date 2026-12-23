import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns


class RetailAnalyzer:

    # 1. Constructor / Initialization
    def __init__(self):
        self.df = pd.DataFrame()
        self.file_path = ""

    # 2. Load and clean data
    def load_data(self, file_path):
        self.file_path = file_path

        try:
            self.df = pd.read_csv(file_path)

            required = ["Date", "Product", "Category",
                        "Price", "Quantity Sold", "Total Sales"]

            for col in required:
                if col not in self.df.columns:
                    print("Missing column:", col)
                    self.df = pd.DataFrame()
                    return

            self.df["Date"] = pd.to_datetime(
                self.df["Date"], errors="coerce")

            for col in ["Price", "Quantity Sold", "Total Sales"]:
                self.df[col] = pd.to_numeric(
                    self.df[col], errors="coerce")

            # Calculate missing total sales
            self.df["Total Sales"] = self.df["Total Sales"].fillna(
                self.df["Price"] * self.df["Quantity Sold"])

            # Remove missing and invalid values
            self.df = self.df.dropna()

            self.df = self.df[
                (self.df["Price"] > 0) &
                (self.df["Quantity Sold"] > 0)
            ]

            print("Dataset loaded successfully!")

        except FileNotFoundError:
            print("CSV file not found!")

        except Exception as e:
            print("Error:", e)

    # 3. Calculate sales metrics
    def calculate_metrics(self):

        if self.df.empty:
            print("No data available")
            return

        total = np.sum(self.df["Total Sales"])
        average = np.mean(self.df["Total Sales"])

        product = self.df.groupby(
            "Product")["Quantity Sold"].sum()

        print("\nTotal Sales:", total)
        print("Average Sales:", average)
        print("Popular Product:", product.idxmax())
        print("Quantity Sold:", product.max())

        daily = self.df.groupby("Date")["Total Sales"].sum()

        if len(daily) > 1:
            growth = daily.pct_change().mean() * 100
            print("Average Daily Growth:", growth, "%")

    # 4. Filter data
    def filter_data(self, condition):

        data = self.df

        category = condition.get("category", "")
        start = condition.get("start", "")
        end = condition.get("end", "")

        if category:
            data = data[
                data["Category"].str.lower() == category.lower()
            ]

        start_date = pd.to_datetime(start, errors="coerce")
        end_date = pd.to_datetime(end, errors="coerce")

        if start and pd.isna(start_date):
            print("Invalid Start Date")
            return

        if end and pd.isna(end_date):
            print("Invalid End Date")
            return

        if start:
            data = data[data["Date"] >= start_date]

        if end:
            data = data[data["Date"] <= end_date]

        print("\nFiltered Data:")
        print(data)

        if data.empty:
            print("No matching records")
        else:
            print("\nFiltered Summary:")
            print("Total Sales:", data["Total Sales"].sum())
            print("Average Sales:", data["Total Sales"].mean())

    # 5. Display summary
    def display_summary(self):

        if self.df.empty:
            print("No data available")
            return

        self.calculate_metrics()

        category = self.df.groupby(
            "Category")["Total Sales"].sum()

        product = self.df.groupby(
            "Product")["Total Sales"].sum()

        print("\nCategory-wise Sales:")
        print(category)

        print("\nProduct-wise Sales:")
        print(product)

        percentage = category / category.sum() * 100

        print("\nCategory-wise Percentage:")
        print(percentage)

    # 6. Data Visualization
    def generate_report(self):

        if self.df.empty:
            print("No data available")
            return

        # Bar Chart
        category = self.df.groupby(
            "Category")["Total Sales"].sum()

        sns.barplot(x=category.index, y=category.values)
        plt.title("Sales by Category")
        plt.xlabel("Category")
        plt.ylabel("Total Sales")
        plt.xticks(rotation=30)
        plt.tight_layout()
        plt.show()

        # Line Graph
        daily = self.df.groupby(
            "Date")["Total Sales"].sum()

        plt.plot(daily.index, daily.values, marker="o")
        plt.title("Sales Over Time")
        plt.xlabel("Date")
        plt.ylabel("Total Sales")
        plt.xticks(rotation=30)
        plt.tight_layout()
        plt.show()

        # Heatmap
        corr = self.df[
            ["Price", "Quantity Sold", "Total Sales"]
        ].corr()

        sns.heatmap(corr, annot=True)
        plt.title("Sales Correlation Heatmap")
        plt.tight_layout()
        plt.show()

       # Pie Chart
        category = self.df.groupby("Category")["Total Sales"].sum()

        plt.figure(figsize=(8, 6))
        plt.pie(
            category.values,
            labels=category.index,
            autopct="%1.1f%%"
        )
        plt.title("Category-wise Sales Distribution")
        plt.show()

        # Histogram
        plt.figure(figsize=(8, 6))
        sns.histplot(self.df["Total Sales"], bins=10, kde=True)
        plt.title("Total Sales Distribution")
        plt.xlabel("Total Sales")
        plt.ylabel("Frequency")
        plt.show()

# Main Program

# Initialize object
r = RetailAnalyzer()

# Load CSV file
file_path = input("Enter CSV file path: ")
r.load_data(file_path)

# Menu
while True:

    print("\n RETAIL SALES ANALYZER")
    print("1. Show Sales")
    print("2. Calculate Metrics")
    print("3. Filter Sales")
    print("4. Display Summary")
    print("5. Generate Report")
    print("6. Exit")

    choice = input("Enter your choice: ")

    if choice == "1":
        print(r.df)

    elif choice == "2":
        r.calculate_metrics()

    elif choice == "3":
        category = input("Enter Category: ")
        start = input("Enter Start Date (YYYY-MM-DD): ")
        end = input("Enter End Date (YYYY-MM-DD): ")

        condition = {
            "category": category,
            "start": start,
            "end": end
        }

        r.filter_data(condition)

    elif choice == "4":
        r.display_summary()

    elif choice == "5":
        r.generate_report()

    elif choice == "6":
        print("Thank you!")
        break

    else:
        print("Invalid Choice")
