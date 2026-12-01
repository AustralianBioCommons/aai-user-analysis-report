import seaborn as sns
import pandas as pd
import matplotlib.pyplot as plt
import numpy as np

class Visualisation:
    def __init__(self) -> None:
        self.df = pd.read_json("../data/simulated-prod-users.json")

    def loginsGraph(self, average, median) -> None:
        self.df["Logins Count"] = self.df["Logins Count"].fillna(0).astype(int)

        plt.figure(figsize=(16, 8))
        
        ax = sns.countplot(
            data=self.df,
            x="Logins Count",
        )

        ax.axhline(average, color="red", linestyle="--", linewidth=4, label=f"Mean Count: {average:.1f}",)
        ax.axhline(median, color="blue", linestyle="--", linewidth=2, label=f"Median Count: {median:.1f}",)

        x_centers = [patch.get_x() + patch.get_width() / 2 for patch in ax.patches]
        heights = [patch.get_height() for patch in ax.patches]

        # 3. Overlay the frequency curve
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
        ax.set_ylabel("Amount of Users", fontsize = 16, weight='bold')
        ax.set_title("Top Five Email Addresses and Their User Count", fontsize=20, weight='bold')
        
        plt.yticks(np.arange(0, 23000, 1000))

        plt.show()