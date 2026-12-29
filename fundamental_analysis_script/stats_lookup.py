# I will be building out the fundamental analysis around the stats I find most
# helpful to evaluating an equity.  Not all stats will be presented, and some that 
# are not commonly primary FA stats will be used.  This is to distinguish my tool 
# from other resources available.  
# Simultaneously I will be providing insight into my own methodology and will
# include a performance indicator showing how my performance compare to 
# other FA sources.

# The goal of this project is to build a discussion, share an investing 
# ethos and strategy, and allow encourage people to think about what 
# specific factors contribute most to their own investing decisions.


import pandas as pd

# each stat is assigned a list to hold the values from date 1 and date 2 for comparison
stats = {'Book Value to Price':[], 'P/E':[], '52 Week Low % Change':[],
         'Current Ratio':[], 'Listing Age':[], 'Market Capitalization': [],
         'Net Income':[]}

# a help menu to describe each statistic 
help = {'Book Value to Price':'This statistic tells you the real value difference between the last period reported book value and the last closing / opening stock market price.',
        'P/E':'Price to earnings ratio describes the normalized difference between the current stock price and the earnings per share.',
        '52 Week Low % Change':'This tells you the % difference between the last open / close price of the stock and the rolling 52 week low.',
        'Current Ratio':'Total assets versus total liabilities, this describes the current debt loading of the business.',
        'Listing Age':'How long the stock has been traded on the US Stock Exchange.',
        'Market Capitalization': 'The total value of this business\' market share.',
        'Net Income':'The most recently reported net income based on the lookup date.'}


