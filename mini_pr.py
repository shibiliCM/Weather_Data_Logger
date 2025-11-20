import csv                                                         # For handling CSV file operations
import os                                                          # For checking file existence
from datetime import datetime                                      # For date handling
import matplotlib.pyplot as plt                                    # For plotting graphs

FILENAME = "weather_manual_data.csv"                               # CSV file to store weather data

# ------------------------------------------------------------------------------------------------------------------------
# 1. Add Weather Data 
def add_weather():  
    date = input("Enter date (YYYY-MM-DD): ")
    temp = float(input("Enter temperature (°C): "))
    humidity = float(input("Enter humidity (%): "))
    rainfall = float(input("Enter rainfall (mm): "))

    file_exists = os.path.isfile(FILENAME)                         #   Check if file exists

    with open(FILENAME, "a", newline="") as file:                  # Open file in append mode
        writer = csv.writer(file)
        if not file_exists:
            writer.writerow(["Date", "Temperature", "Humidity", "Rainfall"])
        writer.writerow([date, temp, humidity, rainfall])

    print("Weather data saved successfully.\n")

# --------------------------------------------------------------------------------------------------------------
# 2. View & Analyze Weather Data

def analyze_weather():
    if not os.path.isfile(FILENAME):
        print("No data found!\n")
        return

    dates = []
    temps = []
    hums  = []
    rains = []

    with open(FILENAME, "r") as file:
        reader = csv.DictReader(file)
        for row in reader:
            dates.append(row["Date"])
            temps.append(float(row["Temperature"]))
            hums.append(float(row["Humidity"]))
            rains.append(float(row["Rainfall"]))

    print("\n--- Weather Summary ---")
    print("Total days logged:", len(temps))
    print("Total Rainfall:", sum(rains), "mm")
    
    print("\n--- Temperature Summary ---")
    print("Average Temperature:", sum(temps) / len(temps), "°C")
    print("Highest Temperature:", max(temps), "°C on", dates[temps.index(max(temps))])
    print("Lowest Temperature:", min(temps), "°C on", dates[temps.index(min(temps))])
    
    print("\n--- Humidity Summary ---")
    print("Average Humidity:", sum(hums) / len(hums), "%")
    print("Highest Humidity:",max(hums),"% on", dates[hums.index(max(hums))])
    print("Lowest Humidity:",min(hums),"% on", dates[hums.index(min(hums))])
    
    print("\n--- Rainfall Summary ---")
    print("Total Rainfall:", sum(rains), "mm")
    print("Average Rainfall per day:", sum(rains), "mm")
    print("Highest Rainfall:", max(rains), "mm on", dates[rains.index(max(rains))])
    print("Lowest Rainfall:", min(rains), "mm on", dates[rains.index(min(rains))], "")
    
    

        # -----------------------------
    # Combined Graphs in One Window
    # -----------------------------
    fig, axs = plt.subplots(3, 1, figsize=(12, 12))  # 3 rows, 1 column

    # --- Temperature Trend ---
    axs[0].plot(dates, temps, marker="o", color="red")
    axs[0].set_title("Temperature Trend")
    axs[0].set_xlabel("Date")
    axs[0].set_ylabel("Temperature (°C)")
    axs[0].tick_params(axis='x', rotation=45)

    # --- Humidity Trend ---
    axs[1].plot(dates, hums, marker="o", color="blue")
    axs[1].set_title("Humidity Trend")
    axs[1].set_xlabel("Date")
    axs[1].set_ylabel("Humidity (%)")
    axs[1].tick_params(axis='x', rotation=45)

    # --- Rainfall Bar Chart ---
    axs[2].bar(dates, rains, color="green")
    axs[2].set_title("Rainfall Chart")
    axs[2].set_xlabel("Date")
    axs[2].set_ylabel("Rainfall (mm)")
    axs[2].tick_params(axis='x', rotation=45)

    plt.tight_layout()
    plt.show()

# ----------------------------------------------------------------------------------------------------------
# Menu System

def main():
    while True:
        print("===== Weather Data Logger =====")
        print("1. Add Weather Data")
        print("2. Analyze Weather Data")
        print("3. Exit")

        choice = input("Enter choice: ")

        if choice == "1":
            add_weather()
        elif choice == "2":
            analyze_weather()
        elif choice == "3":
            print("Exiting...")
            break
        else:
            print("Invalid choice!\n")

main()


# ---------------------------------------------------------------------------------------------------------






