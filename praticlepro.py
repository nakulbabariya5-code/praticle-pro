import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns


class RetailAnalyzer:
    def __init__(self):
        self.df = pd.read_csv("c:\\Users\\Nakul\\Downloads\\sales_dataset.csv")
        self.df["Date"] = pd.to_datetime(
            self.df["Date"], errors="coerce")
        for col in ["Price", "Quantity Sold", "Total Sales"]:
            self.df[col] = pd.to_numeric(self.df[col], errors="coerce")
        self.df["Total Sales"] = self.df["Total Sales"].fillna(
            self.df["Price"] * self.df["Quantity Sold"])
        self.df = self.df.dropna()
        self.df = self.df[(self.df["Price"] > 0) & (self.df["Quantity Sold"] > 0)]

    def get_summary(self, data):
        if data.empty:
            print("No data")
            return

        print("Total Sales:", data["Total Sales"].sum())
        print("Average Sales:", data["Total Sales"].mean())

        p = data.groupby("Product")["Quantity Sold"].sum()
        print("Popular Product:", p.idxmax())
        print("Quantity Sold:", p.max())

        d = data.groupby("Date")["Total Sales"].sum()
        if len(d) > 1:
            print("Average Daily Growth:", d.pct_change().mean() * 100, "%")

    def filter_data(self, category, start, end):
        data = self.df
        if category:
            data = data[data["Category"].str.lower() == category.lower()]

        start_date = pd.to_datetime(start, errors="coerce")
        end_date = pd.to_datetime(end, errors="coerce")
        if (start and pd.isna(start_date)) or (end and pd.isna(end_date)):
            print("Invalid Date")
            return

        if start:
            data = data[data["Date"] >= start_date]
        if end:
            data = data[data["Date"] <= end_date]

        print(data)
        self.get_summary(data)

    def generate_report(self):
        if self.df.empty:
            print("No data")
            return

        self.get_summary(self.df)
        c = self.df.groupby("Category")["Total Sales"].sum()
        p = self.df.groupby("Product")["Total Sales"].sum()
        d = self.df.groupby("Date")["Total Sales"].sum()

        print("Category-wise Sales:\n", c)
        print("Product-wise Sales:\n", p)
        print("Percentage:\n", c / c.sum() * 100)

        # Bar Chart
        sns.barplot(x=c.index, y=c.values)
        plt.title("Sales by Category")
        plt.show()

        # Line Graph
        plt.plot(d.index, d.values, marker="o")
        plt.title("Sales Over Time")
        plt.xticks(rotation=30)
        plt.show()

        # Heatmap
        corr = self.df[["Price", "Quantity Sold"]].corr()
        sns.heatmap(corr, annot=True)
        plt.title("Price vs Quantity")
        plt.show()


r = RetailAnalyzer()

while True:
    print("\n1. Show Sales")
    print("2. Summary")
    print("3. Filter Sales")
    print("4. Generate Report")
    print("5. Exit")

    choice = input("Enter choice: ")

    if choice == "1":
        print(r.df)

    elif choice == "2":
        r.get_summary(r.df)

    elif choice == "3":
        category = input("Enter Category")
        start = input("Start Date ")
        end = input("End Date ")
        r.filter_data(category, start, end)

    elif choice == "4":
        r.generate_report()

    elif choice == "5":
        break

    else:
        print("Invalid Choice")