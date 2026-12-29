#import for webscraping
from bs4 import BeautifulSoup
# import for data analysis
import pandas as pd
import numpy as np

# for visualizations
import plotly.express as px

# Import packages for app 
from dash import Dash, html


# get the stocks to lookup
stock = input("Enter an actively traded stock ticker")


# Get the date range to query 
date_1 = input("Enter the starting period")

date_1 = input("Enter the ending period, if blank the current date will be used")

