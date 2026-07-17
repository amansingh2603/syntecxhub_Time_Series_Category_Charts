import pandas as pd
import matplotlib.pyplot as plt
import os

def banner():

    print("="*60)

    print("      TIME SERIES & CATEGORY CHARTS")

    print("="*60)
    
def load_dataset():

    file_path = "data/sales_data.csv"

    df = pd.read_csv(file_path)

    df["Date"] = pd.to_datetime(df["Date"])

    return df

def display_dataset():

    df = load_dataset()

    print("\nDataset")

    print(df)
    
def dataset_information():

    df = load_dataset()

    print("\nDataset Information")

    print(df.info())
    
def dataset_head():

    df = load_dataset()

    print("\nFirst Five Records")

    print(df.head())
    
def dataset_tail():

    df = load_dataset()

    print("\nLast Five Records")

    print(df.tail())
    
def dataset_shape():

    df = load_dataset()

    print("\nDataset Shape")

    print(df.shape)
    
def missing_values():

    df = load_dataset()

    print("\nMissing Values")

    print(df.isnull().sum())
    
def summary_statistics():

    df = load_dataset()

    print("\nSummary Statistics")

    print(df.describe())
    
def sales_statistics():

    df = load_dataset()

    print("\nSales Statistics")

    print("Total Sales :", df["Sales"].sum())

    print("Average Sales :", round(df["Sales"].mean(),2))

    print("Minimum Sales :", df["Sales"].min())

    print("Maximum Sales :", df["Sales"].max())
    
def category_statistics():

    df = load_dataset()

    print("\nSales by Category")

    print(df.groupby("Category")["Sales"].sum())
    
def dataset_analysis():

    display_dataset()

    dataset_information()

    dataset_head()

    dataset_tail()

    dataset_shape()

    missing_values()

    summary_statistics()

    sales_statistics()

    category_statistics()
    



def create_output_folder():

    if not os.path.exists("output"):

        os.makedirs("output")
        
def sort_dataset():

    df = load_dataset()

    df = df.sort_values("Date")

    return df

def sales_over_time():

    create_output_folder()

    df = sort_dataset()

    plt.figure(figsize=(12,6))

    plt.plot(

        df["Date"],

        df["Sales"],

        color="blue",

        linewidth=2,

        marker="o",

        label="Daily Sales"

    )

    plt.title("Sales Over Time",fontsize=16)

    plt.xlabel("Date",fontsize=12)

    plt.ylabel("Sales",fontsize=12)

    plt.grid(True)

    plt.legend()

    plt.xticks(rotation=45)

    plt.tight_layout()

    plt.savefig("output/sales_over_time.png")

    plt.show()

    print("\nSales Over Time chart saved successfully.")
    
def highest_sales_day():

    df = sort_dataset()

    highest = df.loc[df["Sales"].idxmax()]

    print("\nHighest Sales Day")

    print("--------------------------")

    print("Date :",highest["Date"].date())

    print("Category :",highest["Category"])

    print("Sales :",highest["Sales"])
    
def lowest_sales_day():

    df = sort_dataset()

    lowest = df.loc[df["Sales"].idxmin()]

    print("\nLowest Sales Day")

    print("--------------------------")

    print("Date :",lowest["Date"].date())

    print("Category :",lowest["Category"])

    print("Sales :",lowest["Sales"])
    
def average_daily_sales():

    df = sort_dataset()

    print("\nAverage Daily Sales")

    print("--------------------------")

    print(round(df["Sales"].mean(),2))
    
def sales_summary():

    print("\n========== SALES SUMMARY ==========")

    highest_sales_day()

    lowest_sales_day()

    average_daily_sales()
    
def time_series_analysis():

    print("\n========== TIME SERIES ANALYSIS ==========")

    sales_over_time()

    sales_summary()
    

def monthly_sales():

    df = sort_dataset()

    monthly = df.groupby(df["Date"].dt.to_period("M"))["Sales"].sum()

    return monthly

def monthly_sales_table():

    monthly = monthly_sales()

    print("\n========== MONTHLY SALES ==========\n")

    print(monthly)
    
    
def monthly_sales_chart():

    create_output_folder()

    monthly = monthly_sales()

    plt.figure(figsize=(10,5))

    plt.plot(

        monthly.index.astype(str),

        monthly.values,

        marker="o",

        linewidth=2,

        color="green",

        label="Monthly Sales"

    )

    plt.title("Monthly Sales")

    plt.xlabel("Month")

    plt.ylabel("Sales")

    plt.grid(True)

    plt.legend()

    plt.tight_layout()

    plt.savefig("output/monthly_sales.png")

    plt.show()

    print("\nMonthly Sales chart saved.")
    
def best_month():

    monthly = monthly_sales()

    print("\nHighest Sales Month")

    print("----------------------")

    print(monthly.idxmax())

    print("Sales :", monthly.max())
    
def quarterly_sales():

    df = sort_dataset()

    quarterly = df.groupby(df["Date"].dt.to_period("Q"))["Sales"].sum()

    return quarterly

def quarterly_sales_table():

    quarterly = quarterly_sales()

    print("\n========== QUARTERLY SALES ==========\n")

    print(quarterly)
    
def quarterly_sales_chart():

    create_output_folder()

    quarterly = quarterly_sales()

    plt.figure(figsize=(8,5))

    plt.plot(

        quarterly.index.astype(str),

        quarterly.values,

        marker="o",

        linewidth=3,

        color="red",

        label="Quarterly Sales"

    )

    plt.title("Quarterly Sales")

    plt.xlabel("Quarter")

    plt.ylabel("Sales")

    plt.grid(True)

    plt.legend()

    plt.tight_layout()

    plt.savefig("output/quarterly_sales.png")

    plt.show()

    print("\nQuarterly Sales chart saved.")
    
def best_quarter():

    quarterly = quarterly_sales()

    print("\nHighest Sales Quarter")

    print("-----------------------")

    print(quarterly.idxmax())

    print("Sales :", quarterly.max())
    
    
def aggregation_analysis():

    print("\n========== MONTHLY ANALYSIS ==========")

    monthly_sales_table()

    monthly_sales_chart()

    best_month()

    print("\n========== QUARTERLY ANALYSIS ==========")

    quarterly_sales_table()

    quarterly_sales_chart()

    best_quarter()
    
def category_sales():

    df = sort_dataset()

    category = df.groupby("Category")["Sales"].sum()

    return category

def category_sales_table():

    category = category_sales()

    print("\n========== CATEGORY SALES ==========\n")

    print(category)
    
def category_bar_chart():

    create_output_folder()

    category = category_sales()

    plt.figure(figsize=(8,5))

    plt.bar(

        category.index,

        category.values,

        color=["royalblue","orange","green"]

    )

    plt.title("Sales by Category")

    plt.xlabel("Category")

    plt.ylabel("Sales")

    plt.grid(axis="y")

    plt.tight_layout()

    plt.savefig("output/category_sales.png")

    plt.show()

    print("\nCategory Bar Chart saved.")
    
def category_pie_chart():

    create_output_folder()

    category = category_sales()

    plt.figure(figsize=(7,7))

    plt.pie(

        category.values,

        labels=category.index,

        autopct="%1.1f%%",

        startangle=90

    )

    plt.title("Category Share")

    plt.tight_layout()

    plt.savefig("output/category_share.png")

    plt.show()

    print("\nCategory Pie Chart saved.")
    
def highest_category():

    category = category_sales()

    print("\nHighest Selling Category")

    print("----------------------------")

    print(category.idxmax())

    print("Sales :",category.max())
    
def lowest_category():

    category = category_sales()

    print("\nLowest Selling Category")

    print("----------------------------")

    print(category.idxmin())

    print("Sales :",category.min())
    
def category_percentage():

    category = category_sales()

    total = category.sum()

    print("\nCategory Contribution")

    print("----------------------------")

    for cat,value in category.items():

        percentage = (value/total)*100

        print(f"{cat} : {percentage:.2f}%")
        
def category_analysis():

    print("\n========== CATEGORY ANALYSIS ==========")

    category_sales_table()

    category_bar_chart()

    category_pie_chart()

    highest_category()

    lowest_category()

    category_percentage()

def total_sales():

    df = sort_dataset()

    return df["Sales"].sum()

def average_sales():

    df = sort_dataset()

    return round(df["Sales"].mean(),2)

def maximum_sales():

    df = sort_dataset()

    return df["Sales"].max()

def minimum_sales():

    df = sort_dataset()

    return df["Sales"].min()

def total_records():

    df = sort_dataset()

    return len(df)

def total_categories():

    df = sort_dataset()

    return df["Category"].nunique()

def best_category():

    category = category_sales()

    return category.idxmax(), category.max()

def lowest_category_report():

    category = category_sales()

    return category.idxmin(), category.min()

def generate_summary_report():

    create_output_folder()

    best_cat,best_sales = best_category()

    low_cat,low_sales = lowest_category_report()

    report = open("output/summary_report.txt","w")

    report.write("="*60+"\n")

    report.write("TIME SERIES & CATEGORY CHARTS REPORT\n")

    report.write("="*60+"\n\n")

    report.write(f"Total Records : {total_records()}\n")

    report.write(f"Total Categories : {total_categories()}\n")

    report.write(f"Total Sales : {total_sales()}\n")

    report.write(f"Average Sales : {average_sales()}\n")

    report.write(f"Maximum Sale : {maximum_sales()}\n")

    report.write(f"Minimum Sale : {minimum_sales()}\n\n")

    report.write("BEST CATEGORY\n")

    report.write("---------------------------\n")

    report.write(f"{best_cat} : {best_sales}\n\n")

    report.write("LOWEST CATEGORY\n")

    report.write("---------------------------\n")

    report.write(f"{low_cat} : {low_sales}\n\n")

    report.write("MONTHLY SALES\n")

    report.write("---------------------------\n")

    report.write(monthly_sales().to_string())

    report.write("\n\n")

    report.write("QUARTERLY SALES\n")

    report.write("---------------------------\n")

    report.write(quarterly_sales().to_string())

    report.close()

    print("\nSummary Report Generated Successfully.")
    
def display_summary():

    print("\n")

    print("="*60)

    print("PROJECT SUMMARY")

    print("="*60)

    print("Total Records :",total_records())

    print("Total Categories :",total_categories())

    print("Total Sales :",total_sales())

    print("Average Sales :",average_sales())

    print("Maximum Sales :",maximum_sales())

    print("Minimum Sales :",minimum_sales())

    best,sales = best_category()

    print("Best Category :",best)

    print("Sales :",sales)
    
def report_module():

    display_summary()

    generate_summary_report()

def clear_screen():

    os.system("cls" if os.name == "nt" else "clear")
    
def pause():

    input("\nPress Enter to continue...")
    
def menu():

    print("\n")

    print("="*60)

    print("TIME SERIES & CATEGORY CHARTS")

    print("="*60)

    print("1. Dataset Analysis")

    print("2. Time Series Analysis")

    print("3. Monthly & Quarterly Analysis")

    print("4. Category Analysis")

    print("5. Generate Summary Report")

    print("6. Run Complete Project")

    print("7. Exit")
    
def user_choice():

    while True:

        menu()

        choice = input("\nEnter Choice : ")

        try:

            if choice == "1":

                clear_screen()

                dataset_analysis()

                pause()

            elif choice == "2":

                clear_screen()

                time_series_analysis()

                pause()

            elif choice == "3":

                clear_screen()

                aggregation_analysis()

                pause()

            elif choice == "4":

                clear_screen()

                category_analysis()

                pause()

            elif choice == "5":

                clear_screen()

                report_module()

                pause()

            elif choice == "6":

                clear_screen()

                dataset_analysis()

                time_series_analysis()

                aggregation_analysis()

                category_analysis()

                report_module()

                pause()

            elif choice == "7":

                print("\nThank You!")

                break

            else:

                print("\nInvalid Choice")

        except Exception as e:

            print("\nError :",e)
    
    

def main():

    clear_screen()

    banner()

    user_choice()

if __name__=="__main__":

    main()