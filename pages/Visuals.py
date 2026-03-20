# This creates the page for displaying data visualizations.
# It should read data from both 'data.csv' and 'data.json' to create graphs.
import streamlit as st
import pandas as pd
import json # The 'json' module is needed to work with JSON files.
import os   # The 'os' module helps with file system operations.
# PAGE CONFIGURATION
st.set_page_config(
    page_title="Visualization!!",
    page_icon="📈",
)

# PAGE TITLE AND INFORMATION
st.title("Data Visualizations 📈")
st.write("This page displays graphs based on the collected data.")


# DATA LOADING
# A crucial step is to load the data from the files.
# It's important to add error handling to prevent the app from crashing if a file is empty or missing.

st.divider()
st.header("Load Data")

# TO DO:
# 1. Load the data from 'data.csv' into a pandas DataFrame.
#    - Use a 'try-except' block or 'os.path.exists' to handle cases where the file doesn't exist.
# 2. Load the data from 'data.json' into a Python dictionary.
#    - Use a 'try-except' block here as well.

# csv reading
csv_df = None
if os.path.exists("data.csv") and os.path.getsize("data.csv") > 0:
    try:
        csv_df = pd.read_csv("data.csv")
        st.success(f"CSV Loaded")
    except Exception as e:
        st.error(f"Error loading CSV: {e}")
else:
    st.warning("data.csv could not be read")


json_data = None
if os.path.exists("data.json"):
    try:
        with open("data.json", "r") as f:
            json_data = json.load(f)
        st.success("JSON loaded successfully")
    except Exception as e:
        st.error(f"Error loading JSON: {e}")
else:
    st.warning("'data.json' does not exist.")


# GRAPH CREATION
# The lab requires you to create 3 graphs: one static and two dynamic.
# You must use both the CSV and JSON data sources at least once.

st.divider()
st.header("Graphs")

# GRAPH 1: STATIC GRAPH
st.subheader("Graph 1: Daily Nutrition Targets") # CHANGE THIS TO THE TITLE OF YOUR GRAPH
# TO DO:
# - Create a static graph (e.g., bar chart, line chart) using st.bar_chart() or st.line_chart().
# - Use data from either the CSV or JSON file.
# - Write a description explaining what the graph shows.

st.write(
    "This shows the fixed nutrition goals from JSON"
)



 
if json_data:
    targets = json_data.get("daily_targets", {})
    target_df = pd.DataFrame(
        {"Nutrient": list(targets.keys()), "Goal": list(targets.values())}
    ).set_index("Nutrient")
    st.bar_chart(target_df)
else:
    st.warning("JSON not available")


# TODO:
# - Create a dynamic graph that changes based on user input.
# - Use at least one interactive widget (e.g., st.slider, st.selectbox, st.multiselect).
# - Use Streamlit's Session State (st.session_state) to manage the interaction.
# - Add a '#NEW' comment next to at least 3 new Streamlit functions you use in this lab.
# - Write a description explaining the graph and how to interact with it.
st.divider()
st.header("Regular Day vs. Game Day Targets")
st.write(
    "Compare your regular daily targets against gameday adjustments."
)
 
if json_data:
    daily   = json_data.get("daily_targets", {})
    gameday = json_data.get("game_day_adjustments", {})
 
    common_keys = [k for k in daily if k in gameday]
    comparison_df =  pd.DataFrame({"Regular Day": [daily[k] for k in common_keys],
         "Game Day":    [gameday[k] for k in common_keys]},
        index=common_keys,
    )
 
    if "g2_nutrients" not in st.session_state:

        st.session_state.g2_nutrients = common_keys


    if "g2_day_type" not in st.session_state:

        st.session_state.g2_day_type =  ["Regular Day", "Game Day"]
 
    selected_nutrients = st.multiselect(  
        "Select nutrients:",
        options=common_keys,
        default=st.session_state.g2_nutrients,
        key="g2_nutrients",
    )
 
    selected_days = st.multiselect(
        "Select day types to compare:",
        options=["Regular Day", "Game Day"],
        default=st.session_state.g2_day_type,
        key="g2_day_type",
    )
 
    if selected_nutrients and selected_days:
        filtered_df = comparison_df.loc[selected_nutrients, selected_days]
        st.bar_chart(filtered_df)
    else:
        st.info("Please select at least one more nutrient and one day type.")
else:
    st.warning("Unfortunatly, the JSON data not available.")




# GRAPH 3: DYNAMIC GRAPH
# TO DO:
# - Create another dynamic graph.
# - If you used CSV data for Graph 1 & 2, you MUST use JSON data here (or vice-versa).
# - This graph must also be interactive and use Session State.
# - Remember to add a description and use '#NEW' comments.


st.divider()
st.header("Exercise Log Explorer ")
st.write(
    "Look at your logged workout data. Make sure to filter by exercise type, adjust the calorie range."
)
 
if csv_df is not None and not csv_df.empty:
    csv_df.columns = [c.strip() for c in csv_df.columns]
 
    for col in ["Calories_Consumed", "Water_Intake"]:
        if col in csv_df.columns:
            csv_df[col] = pd.to_numeric(csv_df[col], errors="coerce")
 
    if "g3_exercise" not in st.session_state:
        st.session_state.g3_exercise = list(csv_df["Exercise_Type"].dropna().unique())
    if "g3_cal_range" not in st.session_state:
        cal_min = int(csv_df["Calories_Consumed"].min())
        cal_max = int(csv_df["Calories_Consumed"].max())
        st.session_state.g3_cal_range = (cal_min, cal_max)
 
    exercise_options = list(csv_df["Exercise_Type"].dropna().unique())
    cal_min_global = int(csv_df["Calories_Consumed"].dropna().min())
    cal_max_global = int(csv_df["Calories_Consumed"].dropna().max())
 
    selected_exercises = st.multiselect(
        "Filter by exercise type:",
        options=exercise_options,
        default=st.session_state.g3_exercise,
        key="g3_exercise",
    )
 
    cal_range = st.slider(
        "Filter by calorie range:",
        min_value=cal_min_global,
        max_value=cal_max_global,
        value=st.session_state.g3_cal_range,
        key="g3_cal_range",
    )
 
    filtered_csv = csv_df[

        (csv_df["Exercise_Type"].isin(selected_exercises)) &
        (csv_df["Calories_Consumed"] >= cal_range[0]) &
        (csv_df["Calories_Consumed"] <= cal_range[1])
    ]
 
    if not filtered_csv.empty:
        chart_data = filtered_csv.set_index("Exercise_Type")[["Calories_Consumed", "Water_Intake"]]
        st.line_chart(chart_data)  
 
        st.subheader("Summary Stats")
        col1, col2, col3, col4 = st.columns(4)  
        col1.metric("Avg Calories",  f"{filtered_csv['Calories_Consumed'].mean():.0f} kcal")
        col2.metric("Median Calories", f"{filtered_csv['Calories_Consumed'].median():.0f} kcal")
        col3.metric("Avg Water",     f"{filtered_csv['Water_Intake'].mean():.0f} oz")
        col4.metric("Median Water",  f"{filtered_csv['Water_Intake'].median():.0f} oz")
    else:
        st.info("No entries")
else:
    st.warning("Error")