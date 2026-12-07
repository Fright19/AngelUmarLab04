# Lab 3: API data page
# TODO: Rename this file to fit your page. Keep the number at the front, since it sets the
#       page's order in the sidebar (for example, 2_Pokedex.py).
#
# This page shows data from your API, processed with your own Python code. No AI on this page.
# It should have:
#   - at least 2 meaningful user inputs (for example st.selectbox, st.text_input, st.slider)
#   - at least 2 dynamic visuals that change based on the user's input: charts, displays of
#     images, or other visualizations (see the example website for examples!)

import streamlit as st
import requests
import pandas as pd
import plotly.express as px




# originally we did not want to use pandas because it wasn't a requirement but the APIs are too complex and large.
# so instead of API we are using an external dataset found online
# we can do this according to the project handout
# we actually do not have to use pandas anymore the dataset is csv

#keySelection = []
#rows = []
#dateCount = {}

#I HAD TO TRASH ALL THIS STUFF THE CSV WASNT FORMATTED RIGHT AND I COULDN'T GET IT TO WORK

#with open("WebDevLabs3_4/Newsdata_Records_2026_08_27_08_18_00.csv", "r", encoding="utf-8") as data:
    # for some reason it can't read the csv
    # there's like a weird character in it
    # I's an encode thing I searched it up
    #docu = csv.reader(data)
    #header = next(docu)
    #skip header row
    #for section in docu:
#        rows.append(section)
    #    keywords = ast.literal_eval(section[3])
        #the keywords section is written kinda funny in the csv so I had to do it this way

    #    for keyword in keywords:
    #        keyword = keyword.split()[0]
    #        if keyword not in keySelection: #preventing duplicates in the selectbox
    #            keySelection.append(keyword)
# interaction
#selectKey = st.selectbox(
#    "Article Keywords",
#    sorted(keySelection)
#)

# dynamic visuals number 1 TEST
#for section in rows:
#    keywords = ast.literal_eval(section[3])
#    dateTime = section[8]
    #the keywords were weird so i had to look it up how to fix it
    #it was like they were strings that looked like lists
    
#    for keyword in keywords:
#        keyword = keyword.split()[0]
#        if keyword == selectKey:
#            if dateTime not in dateCount:
#                dateCount[dateTime] = 0
#
#            dateCount[dateTime] += 1

#st.write("Keyword Trend")
#st.line_chart(dateCount)
    

# dynamic visuals number 2 TEST


#OKAY
st.title("📈Electricity Price Trends")
#dynamic visuals number 2 TEST
#ok it works
# State choices
states = [
    "GA", "AL", "FL", "NC", "SC", "TN",
    "TX", "CA", "NY"
]

# Sector choices
sectors = {
    "Residential": "RES",
    "Commercial": "COM",
    "Industrial": "IND",
    "All Sectors": "ALL"
}
# i wanted to use everything from the API
# but then I realize I didn't have to
# four hours gone
# maybe that's why the old one didn't work
# but the csv was formatted weirdly and I couldn't get it to work
# so its not my fault.
selectedState = st.selectbox(
    "Select State",
    states
)

selectedSector = st.selectbox(
    "Select Sector",
    sectors.keys()
)

API_KEY = st.secrets["EIA_API_KEY"]

url = (
    "https://api.eia.gov/v2/electricity/retail-sales/data/"
    "?frequency=monthly"
    "&data[]=price"
    f"&facets[stateid][]={selectedState}"
    f"&facets[sectorid][]={sectors[selectedSector]}"
    "&sort[0][column]=period"
    "&sort[0][direction]=asc"
    "&length=5000"
    f"&api_key={API_KEY}"
)# api was reccomended with CoPilot and it is free and easy to use


response = requests.get(url)
data = response.json()
records = data["response"]["data"]

dates = []
prices = []

for row in records:
    dates.append(row["period"])
    prices.append(float(row["price"]))

# i didn't want to use pandas or the dataframe thingy but im familiar with it from my other labs
# I was trying to use the streamlit stuffs but we can see how that went LOL
chart_data = pd.DataFrame(
    {
        "Date": dates,
        "Price": prices
    }
)

st.line_chart(
    chart_data,
    x="Date",
    y="Price"
)


# dynamic visuals number 2 TEST
# i need a new request for this one
# cus the data i want to display will be different
# the api will still be the same
# i just want multiple states to show not just one
url = (
    "https://api.eia.gov/v2/electricity/retail-sales/data/"
    "?frequency=monthly"
    "&data[]=price"
    f"&facets[sectorid][]={sectors[selectedSector]}"
    "&sort[0][column]=period"
    "&sort[0][direction]=asc"
    "&length=5000"
    f"&api_key={API_KEY}"
)
# calling it again because i want to use different parts of the data
mapResponse = requests.get(url)
mapData = mapResponse.json()
mapRecords = mapData["response"]["data"]


st.subheader(
    f"{selectedSector} Electricity Prices Across States"
)


# new values for the map
mapStates = []
mapPrices = []
#better way to find the most recent month
# go through electricity data
latestDate = max(row["period"] for row in mapRecords)

for row in mapRecords:
# if row belongs to recent month
    if row["period"] == latestDate and row["price"] != None:
        # save state and price
        mapStates.append(row["stateid"]) # state abbreviation
        mapPrices.append(float(row["price"]))

#basically the table of values
map_df = pd.DataFrame(
    {
        "State": mapStates,
        "Price": mapPrices
    }
)

fig = px.choropleth(
    map_df,
    locations="State",
    locationmode="USA-states",
    color="Price",
    scope="usa",
    color_continuous_scale="Blues",
    hover_name="State"
)

# google said to add this
st.plotly_chart(
    fig,
    use_container_width=True
)        
