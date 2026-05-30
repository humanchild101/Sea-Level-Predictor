import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

def draw_plot():
    # Read data from file
    df = pd.read_csv('epa-sea-level.csv')

    # Create scatter plot
    plt.scatter(x=df['Year'], y= df['CSIRO Adjusted Sea Level'])

    # Create first line of best fit
    slp, y, a, b, x = linregress(df['Year'],df['CSIRO Adjusted Sea Level'])
    ln = y + slp * range(1880, 2051)
    plt.plot(range(1880, 2051),ln)
    # Create second line of best fit
    df_new = df[df['Year'] >= 2000]
    slp1, y1, c, d, a1 = linregress(df_new['Year'],df_new['CSIRO Adjusted Sea Level'])
    ln1 = y1 + slp1 * range(2000, 2051)
    plt.plot(range(2000, 2051), ln1)

    
    # Add labels and title
    plt.title("Rise in Sea Level")
    plt.xlabel('Year')
    plt.ylabel('Sea Level (inches)')    
    # Save plot and return data for testing (DO NOT MODIFY)
    plt.savefig('sea_level_plot.png')
    return plt.gca()