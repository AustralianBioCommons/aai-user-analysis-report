import seaborn as sns
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np
import matplotlib.ticker as ticker


class Visualisation:
    def __init__(self, df) -> None:
        self.df = df.copy()

    def loginsGraph(self, average, median) -> None:
        self.df["Logins Count"] = self.df["Logins Count"].fillna(0).astype(int)

        plt.figure(figsize=(16, 8))

        ax = sns.countplot(
            data=self.df,
            x="Logins Count",
        )

        ax.axhline(average, color="red", linestyle="--", linewidth=4, label=f"Mean Count: {average:.1f}", )
        ax.axhline(median, color="blue", linestyle="--", linewidth=2, label=f"Median Count: {median:.1f}", )

        x_centers = [patch.get_x() + patch.get_width() / 2 for patch in ax.patches]
        heights = [patch.get_height() for patch in ax.patches]

        ax.plot(x_centers, heights, color='black', marker='.', linewidth=1, label='Frequency Curve')

        ax.tick_params(axis="x", labelsize=7)

        ax.set_title("User Login Frequency", fontsize=36, fontweight="bold")
        ax.set_xlabel("Number of logins")
        ax.set_ylabel("Number of users")

        ax.legend()

        plt.show()

    def mostPopularEmails(self, popular_emails) -> None:
        sns.set_theme(style="whitegrid")

        plt.figure(figsize=(8, 6))

        ax = sns.barplot(data=popular_emails)
        ax.set_xlabel("Email Addresses", fontsize=16, weight='bold')
        ax.set_ylabel("Amount of Users", fontsize=16, weight='bold')
        ax.set_title("Top Five Email Addresses and Their User Count", fontsize=20, weight='bold')

        plt.yticks(np.arange(0, 23000, 1000))

        plt.show()

    def verifiedGraph(self) -> None:
        not_verified = 0
        for i in self.df["Email Verified"]:
            if i == False:
                not_verified += 1

        not_verified_per = round(not_verified / self.df["Email"].size * 100, 3)
        verified_per = 100 - not_verified_per

        data = [verified_per, not_verified_per]
        labels = ["Verified", "Not Verified"]

        colors = sns.color_palette('pastel')[0:2]

        plt.pie(data, labels=labels, colors=colors, autopct="%.2f%%")
        plt.title("Verified Users")
        plt.show()

    def userRegistrationsGraph(self) -> None:
        sns.set_theme(style="darkgrid")

        months = self.df["Created At"].str.slice(5, 7).to_numpy()

        months_hashmap = {0: 0, 1: 0}

        for i in months:
            clean_month = i.lstrip("0")

            months_hashmap[clean_month] = months_hashmap.get(clean_month, 0) + 1

        ax = sns.lineplot(data=months_hashmap, linewidth=1.5)

        ax.set_title("User Registrations in the Past Year", fontsize=24, fontweight="bold")

        ax.yaxis.set_major_locator(ticker.MultipleLocator(5000))
        ax.xaxis.set_major_locator(ticker.MultipleLocator(1))

        plt.xlabel("Months")
        plt.ylabel("Users")

        plt.show()