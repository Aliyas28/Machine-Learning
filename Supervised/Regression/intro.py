
#       Regression model
# ------------------------------


# regression is used when the data is continuous data - numeric data

# eg: car price prediction,company stock price increase
 


# Algorithms
# ==============

# simple linear regression

# multiple linear regression

# decision tree

# knn

# random forest

# --------------------------------------

# features - column in a dataset is called features

# Independent variable

# in a dataset input features are called independent variable

# Dependent variable

# in a dataset output features are called dependent variable


# ==============================

# simple linear regression
# ==================

# if the dataset contains only one independent variable and one dependent variable then we use simple linear regression

# eg : year_of_experience    salary

#      height         weight

#       sqft          price

#     credit_score   intrest_rate

# multiple linear regression
# =================

# if the dataset contains multiple independent variable and one dependent variable then we use multiple linear regression



# =-------------------------------------------------------



# simple linear regression

# example


# Area     Price

# 2400      5500000

# 2700      6100000

# 3000      65000000

# 3400      6800000

# 4000      7200000

# 3800       ?


# steps

# first we scatter plot all values 

# we cannot draw a straight line through all the values

# so we use an equation(y = mx + c) and draw a straight line near through the points   which is called regression line

# with the regression line the model will predict the predictions

# then we draw a line based on the new value the line is drwan perpendicular to y axis and parallel to the x axis

# the new line intersects the regression line at a point 

# then from that point we draw a line straight to the y axis an d the price is resulted


# equation : y = mx + c  
# y = output
# m = slope of the line
# x = input 
# c = constant , y intercept of x

#     errors
# =================================

# their is a difference is formed between the actual value and predicted value the difference is called errors

# eg : area = 3800 , actual price = 7200000 ,predicted_price - 6800000 ,so  errors = actual_price - predicted_price

# we must decrease the errors for better predictions

# in regression we focus on errors


# describe() = shows the numeric columns in the df
# describe(include='all') = shows all columns in the df 

# --------------------------------------

# in colab - Salary_regression
#    -------------------

# after model creation and prediction

# we use a new data to predict using the model we created


# code is  -  print(model.predict(scaler.transform([[2.8]])))

# [[]]  is used because the X is 2 dimension 

# X is 2 dimension , y - one dimension


# ------------------

# straight line(regression line)
# ----------------

# first we scatter plot values from X_train,y_train

# then we draw a line using(X_test,y_pred)

# another name of slop is called coef_


# =========================================================


# append
# -------------

# a = pd.series([1,2,3,4,5])
# b= pd.series([4,6,7,8,9])
# c = a.append(b,ignore_index = True)
# print(c)

# using (ignore_index = True) we can arrange index value in a order


# in dataframe we use reset_index(drop = True)
#                     ------------------------------



#      Performance Evaluvation Method
# ------------------------------------------------------------------

#  MAE - Mean Absolute Error

# MAPE - Mean Absolute Percentange Error

# MSE  - Mean Squared Error

# RMSE - Root Mean Squared Error

# R2_Score - Coefficience of determination


#  MAE - Mean Absolute Error
# -------------------------

# Absolute - mode

# actual_value = y

# predicted_value = Y^   Ycap

# MAE  =  1/N E|y - y^|                E - summation



# MAPE = MAE * percentage 
# MAPE VALUE MUST BE LOWER
# --------------------------------------------------------------------------


# MAPE = MAE * percentage 

# ----------------------------------------------

# MSE = 1 / N E (y-y^)^2
# ---------------------------------

# RMSE = root of SME
# RMSE = ROOT OF 1/N E (y-y^)^2
# ----------------------------------

# R2_score = always high


#  Best _ model 
# -----------------
# MAPE value is Lowest
# R2_Score value is highest


# ----------------------------------------------------------------------------------------------

#     multiple linear regression model
#  ===========================================

# multiple independent variable and one dependent variable

#  this model shows how independent variable affects the dependent variable  
# we have to draw regression line  for every independent variable with dependent variable


# equation : y = m1x1+m2x2+m3x3+.........+mnxn+c

# example - myg showroom
# -----------------------

# laptop  mobile  tv watch fridge  sales


# laptop vs sales
# mobile vs sales
# tv vs sales



# from the graph we can find out which independent variable mostly affect the dependent variable by looking the regression line which is passing near through the points in the graph

# feature selection - correlation(finds the correlation only for numeric columns), Chi-square Test 

# Chi-square Test - finds how much object column is important

                         
 
 
#      GitHub
#  ===================

# dataset file   selected from public account in github



#   Encoding          
# ==========
#   OneHot Encoding

# onehot encoding and get_dummies are different
# label encoding - before x and y seperation  , drawback - heirarchy will form with labels in the column
# get_dummies - before x and y
# onehot - lexico graphical order , alphabetical order

# feature_selection  -correlation

# chi_square test  - imp

# syntax onehot encoding
# =============================

# from sklearn.compose import make_column_transformer
# from sklearn.preprocessing import OneHotEncoder
# col_data = make_column_transformer((OneHotEncoder(handle_unknown='ignore'),['State']),remainder = 'passthrough')

# handle_unknown='ignore' = means to avoid unknown state in testing data
# remainder='passthrough' = means that to pass the other columns in the same order with the encoded column

# newyork

# florida

# california

# california     florida    newyork

#  0                0         1
#  0                1         0
#  1                0         0






# encoding
# lable encoding -------> forms a hierarchy in lables inside the column
# onehot -> drawback ----> leads to overfitting(overfitting means increasing the number of columns )  
# get dummies ----> work same as onehot ------> first label column will be dropped and it can identified by other label column


# feature scaling  -- standard scaling(-ve value),minmax scaling(0 - 1)
# feature selection -- correlation,chi-square test
# feature Engineering ---


#            Feature Engineering
#  ==========================================

# mainly used in date column
# concept of splitting a column into  multiple columns
# onehot encoding , get dummies

# eg : 26-10-2026 -- expanding the single date column into--------> day , month,year columns


#normally the datatype of date is object 
# we want to convert the datatype of date column into datetime datatype
# using the method to_datetime 

# df['Date] = pd.to_datetime(df['Date])
# splitting the date into 3 columns
# df['Year'] = df['Date'].dt.year
# df['Month'] = df['Date'].dt.month
# df['Day'] = df['Date'].dt.day
# df


#            overfitting and unerfitting      --------- very important for interview
#          ====================================

# model draw a regression line which passes through almost all training data and the error are less this situation  and high error in testing datais called overfitting

# training data errors called bias

# testing data errors called varience

# low bias and high varience the overfitting occurs

#        reasons for overfitting
#      ==========================

# model is too co(mplex   (complex --------- means the huge number of input features(input columns))
# very less data ()


# to avoid it 

# feature selection(select the useful feature column and remove the unwanted feature columns)
# increase the size of data(increase the rows)


#   underfitting
# ===================


# high bias and low varience ----- underfitting


#       reasons
# =======================
# model is too simple(less number of input features ) to increase it we perform encoding and feature engineering

# noise data(unproper handling of missing data,outliers)

# to overcome it
# ================

# make model complex(increase feature columns)
# proper handling of outliers and missing values



# a model must be a good fit



#          Hyper parameter tunning
# ===============================================

#used to improve the performance of the model

# (normal methods are to change the random state value and decrease the test size )


# working
# ---------

# tuning the parameters of the algorithms 
# every algorithm has n number of parameters which has a default values 


# we perform hyper parameter tuning when the performance of the model is below 80% 
# we use hyper parameter tuning to increase the performance of the model

# we tune the parameter of the model to improve the model performance
# we can find the parameters of the model by searching the algorithm name on the google


#  Hyper_Parameter_tuning  methods
# =============================================

# GridSearch CV

# after this a box wil appear as output from the output which is the best


# check the hyper_parameter_tuning_heart file to see this tuning





#                        Outliers
#           =======================================

# wrong values in a dataset or a huge difference between the values in the column is called Outliers
# explain outliers with example --------- interview question
# example :height ,weight
# age : if a persons age is negative it is an outlier

# outlier is using a boxplot


""" 
height   weight

150      55
145     50
167     60
175     90
400     85
""" 
# here the value 400 is the outlier
"""
# from collab a new file named as seaborn_boxplot_example
import seaborn as sns
df = sns.load_dataset('tips')
df

# tips is a  builtin dataset in seaborn
# drawing the boxplot of the total_bill column in the df

sns.boxplot(y=df['total_bill'],data=df)

# bottom line represent the minimum value
# second line from bottom is called 25% represent as q1
# next line from bottom is 50% as q2
# next line is 75% as q3
# the top line is maximum value


# each round shape is outlier
# here in the total bill the outlier is present in the value above 40
# df['total_bill'].unique()
# """


# handling and working of outliers
# ===================================

# eg : 5,6,10,1,8,15,12,3,7,2,9
# asc  order 1,2,3,5,6,7,8,9,10,12,15
# median = 7 === Q2===== 50 percentile
# 1 2 3 5 6 ==>median of this Q1 == 3 === 25 percentile
# 8 9 10 12 15  ==>median Q3 = 10 which is 75 percentile

# IQR = Q3 - Q1
#     = 10 - 3  = 7
# Top_Outiers = [Q3+1.5IQR] = 10 + (1.5*7) = 20.5 
# Bottom_outlier = [Q1 - 1.5IQR] === 3 - (1.5*7) = -7.5

# steps
# ===========  
# arrange the values in asc order
# fimd the median from the asc order values
# median is called q2 which is 50 percentile
# then find the median from the left side of median value 
# the new median value is called Q1 which is 25 percentile
# then find the median of values from the right side of Q1
# the new median is called Q3 which is 75 percentile
# next find the IQR (inter quartile range) IQR = Q3 - Q1 
# Top_Outlier = [Q3 + 1.5IQR]
# Botttom_Outlier = [Q1 - 1.5IQR]


# check seaborn_boxplot_Outlierexample

# removing the outliers from the total_bill
"""
for i in df.index:
  if df.loc[i,'total_bill']>40:
    df.drop(i,inplace=True)
    """
    
"""# correcting index values

df.reset_index(drop=True,inplace=True)
df
"""    

#  a csv file
# operations

# feature selection,feature scaling, feature engineering,Outlier --- before x and y splitting






# streamlit - a library creating a frontend
