TRAFFIC FLOW ANALYSIS


Project Title:
Metro Interstate Traffic Volume data to understand traffic patterns,weather effects and traffic variations over time


Objectives:
analyze hourly traffic patterns
compare weekday and weekene traffic
study the relationship between weather conditions and traffic volume.
perform statistical analysis using ANOVA.
build machine learning regression models.
develop an interactive Streamlit dashboard.


DATA SET:
dataset:metro interstate traffic volume
the dataset contains traffic volume,weather information ,temperature,and date-time records 
total records after duplicate removal:48,187
original columns:9
TECHNOLOGIES USED:
python
pandas
matplotlib
seaborn
scipy
scikit-learn
streamlit
Git and Github
PROJECT STRUCTURE:
Traffic flow analysis
      data
         raw
         processed
       notebooks
       app.py
       README.md

       
MACHINE LEARNING MODELS:
linear regression
decision tree regressor
random forest regressor  
 Models are compared using MAE,RMSE,and R^2 score.

 
 DASHBOARD :
 An interative Streamlit dashboard displays:
 traffic volume distribution
 average traffic by hour
 weekday vs weekend traffic
 weather-based traffic analysis
 machine learning model comparision
 iteractive traffic and date filters
 
HOW TO RUN THE PROJECT:
pip install pandas numpy matplotlib seaborn scipy scikit-learn streamlit
Run the dashboard:
python -m streamlit run app.py


CONCLUSION:
this project explores traffic patterns using data analysis,statistical testing,and machine learning.the streamlit dashboard presents the findings interactively.
