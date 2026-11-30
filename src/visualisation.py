import seaborn as sns
import pandas as pd
import matplotlib.pyplot as plt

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

        ax.tick_params(axis="x", labelsize=7)
        
        ax.set_title("User Login Frequency", fontsize=36, fontweight="bold")
        ax.set_xlabel("Number of logins")
        ax.set_ylabel("Number of users")

        ax.legend()
        
        plt.show()