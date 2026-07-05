import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress


def draw_plot():
    # Read data
    df = pd.read_csv("epa-sea-level.csv")

    # Scatter plot
    plt.figure(figsize=(10, 5))
    plt.scatter(df["Year"], df["CSIRO Adjusted Sea Level"], s=10)

    # First line of best fit (all data)
    slope, intercept, _, _, _ = linregress(
        df["Year"], df["CSIRO Adjusted Sea Level"]
    )

    years_extended = pd.Series(range(df["Year"].min(), 2051))
    plt.plot(
        years_extended,
        slope * years_extended + intercept,
        color="red"
    )

    # Second line of best fit (from year 2000)
    df_2000 = df[df["Year"] >= 2000]

    slope2, intercept2, _, _, _ = linregress(
        df_2000["Year"], df_2000["CSIRO Adjusted Sea Level"]
    )

    years_2000_2050 = pd.Series(range(2000, 2051))
    plt.plot(
        years_2000_2050,
        slope2 * years_2000_2050 + intercept2,
        color="green"
    )

    # Labels and title
    plt.xlabel("Year")
    plt.ylabel("Sea Level (inches)")
    plt.title("Rise in Sea Level")

    # Save and return
    plt.savefig("sea_level_plot.png")
    return plt.gca()