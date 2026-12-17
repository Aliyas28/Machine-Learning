
#   Random Forest Algorithm
#  ======================

# so many trees are build and the prediction is done by the majority of tree predictions
# each decision tree is a bag and the process the called bagging
# bootstrap aggregration - 

# random forest  is also called ensemble learning

# used in classification - yes,no
# used in regression - continous numerical values
# overfitting can be reduced 

# ensemble learning = multiple decision trees are build znd combined to produce the result 

# model
# =====

# from sklearn.ensemble import RandomForestClassifier
# model = RandomForestClassifier(n_estimators=100,random_state=42)


# n_estimators = no of trees  , random state = maintaining the randomness in sampling
# max_depth = maximum number of branches in each tree
# min_sample_split = minimum samples for each split


# model.fit(Xtrain,y_train)


""" 

   Training dataset
   
   
tree1     tree2     tree3

pass       pass      fail

pass - 2   fail -1

majority - pass

final  prediction = pass

"""


# ML supervised algorithm to built model
# it creates more than one trees(nearly 100) and combine the prediction of all tree
# then chooses the majority class
# it helps to reduce the overfitting in the models
# used in both classification and prediction
# feature scaling is usually not required
# categorical encoding should be done




#   bootstrap sampling
# ======================

# to build a single decision tree the algorithm randomly selects rows from our original dataset one by one
# same row can be picked more than one time

# it continues until each bootsrap sample/bag  reaches same size as the training data

# this process repeated for each decision tree in the random forest

 
"""  
student      study_hours         result
---------------------------------------------
A                1                  Fail
B                2                  fail 
C                3                  Pass
D                4                  pass
E                5                  pass
F                6                  fail

===========================================================
Pass - 3   fail - 3



# arrange study_hours in ASC order called thresholding

# mid value of every value
# 1.5,2.5,3.5,4.5,5.5,6.5

study_hours <= 1.5 ...........

#using gini reduction we can choose the best split(lower gini(impurity))
# using the split we need to grow the tree according to max_depth,stopping function.....


-------------------------------------------


tree1 

A    1      Fail
C    3      pass
C    3      pass
E    5      pass
F    6      fail
A    1      fail




pass -3  fail-3

Gini = 1 - E pi**2                 E - sigma   pi-probability
      =  1 - (3/6)^2  - (3/6)^2
parent Gini = 0.5 
      ============

identify the best split

      study_hours <= 2.5
pass = 0 , false = 2 (left node True)

pass = 3 , fail = 1 (right node False)


gini(left)  = 1 - (0/2)^2 - (2/2)^2
            = 1 - 1
            =0
           ========
            
            
gini(right) = 1 - (3/4)^2 - (1/4)^2
            = 0.375
            ==========
            
weighted_gini = no_of observation in left node                             no of observation in right node
                -------------------------------   * gini of left node   +  ---------------------------------  * gini of the right node
                 total observation in the sample                            total observation in the sample
            
            
            =  2              4
              --  * 0   +     --  * 0.375   
               6              6 

            =  0.25
            ===========
            
gini_reduction  = parent_gini - weighted_gini            
             
              =  0.5 - 0.25
              = 0.25
            ===============  








tree2


B    2      fail
D    4      
F
B
E
C



like this it will continue upto 100 trees and prediction done
"""
