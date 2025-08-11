import pandas as pd
import matplotlib.pyplot as plt
import os

class Goldratetracker:
    def __init__(self):
        self.file="gold_rate.csv"

    def add_rate(self):
        try:
            year = int(input("Enter the Year :"))
            rate = int(input("Enter the Rate :"))
        except ValueError:
            print("Invalid Input")
            return

        new = pd.DataFrame([{
            "Year": year, 
            "Rate": rate
        }])

        new.to_csv(self.file, mode='a',header=not os.path.exists(self.file), index=False)
        print("Added Goldrate")

    def view(self):
        b = pd.read_csv(self.file)
        print(b.to_string(index=False))
    
    def show_chart(self):
        b = pd.read_csv(self.file)

        x=b["Year"]
        y=b["Rate"]

        plt.bar(x,y, color="Red")
        plt.title("Goldrates of past Years")
        plt.xlabel("Year")
        plt.ylabel("Rate")
        plt.show()

c = Goldratetracker()

while True:
    print("\nGold Rate Tracker")
    print("1. Add Goldrate")
    print("2. View Goldrate")
    print("3. Show Goldrate chart")
    print("4. Exit")

    try:
        choice = int(input("Enter Choice :"))
    except ValueError:
        print("Invalid Input, Try Again")
        continue

    if choice == 1:
        c.add_rate()
    elif choice == 2:
        c.view()
    elif choice == 3:
        c.show_chart()
    elif choice == 4:
        print("Exiting...")
        break
    else:
        print("Invalid choice")



