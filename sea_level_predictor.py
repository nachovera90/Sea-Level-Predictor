import pandas as pd
import matplotlib.pyplot as plt
from scipy.stats import linregress

def draw_plot():
    # Read data from file
    df = pd.read_csv('epa-sea-level.csv')

    # Create scatter plot
    plt.scatter(df['Year'], df['CSIRO Adjusted Sea Level'], color='blue', s=10, label='Data Points')

    # Create first line of best fit
    res_completo = linregress(df['Year'], df['CSIRO Adjusted Sea Level'])
    años_extendidos = pd.Series([i for i in range(df['Year'].min(), 2051)])
    predicciones_completa = res_completo.slope * años_extendidos + res_completo.intercept
    plt.plot(años_extendidos, predicciones_completa, color='red', label='First Line of Best Fit')

    # Create second line of best fit
    df_reciente = df[df['Year'] >= 2000]
    res_reciente = linregress(df_reciente['Year'], df_reciente['CSIRO Adjusted Sea Level'])
    años_recientes = pd.Series([i for i in range(2000, 2051)])
    predicciones_reciente = res_reciente.slope * años_recientes + res_reciente.intercept
    plt.plot(años_recientes, predicciones_reciente, color='green', label='Second Line of Best Fit (2000 onwards)')  

    # Add labels and title
    plt.xlabel('Year')
    plt.ylabel('Sea Level (inches)')
    plt.title('Rise in Sea Level')
    plt.legend()
    
    # Save plot and return data for testing (DO NOT MODIFY)
    plt.savefig('sea_level_plot.png')
    return plt.gca()