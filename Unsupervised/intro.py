#  Unsupervised ml
# ==================

# unlabelled data
# no target column
# only input features

# we have to generate a output column from the input features

# algorithm ---- clustering(group data) --- K-Means  

# clustering mainly used in market segmentation -- real time example of clustering  

#   market segmentation
# ==============

# creating multiple groups based on the details
# eg : shopping  applications like -- Zudio , max,trends etc they create different groups by features like total_bill amount etc..


# clustering algorithm -- K-Means
# ======================================

# hierarchical , diana are other two clustering algorithms ( no need out of sylabus)


#      K-Means 
# ====================

# Define value of k = number of clusters


# first draw a graph and plot the values and find the centroid  points 
# find the distance of values from the cluster points
# the group the values according to their near centroid points

#if we choose another centroid points the values in the group will be  changed

# then we find the varrience 


# how to find the clusters in a dataset
# =========================================

# Elbow point
# ------------

# draw a graph with clusters on x axis and varrience on y axis
# when the number of clusters is 1 the vareince will be high
# if the no of clusters increases the varience becomes less and a constant varrience will appears 

# then we draw a line through the varrience points 

# the first place where the constant varrience value appears it is the Elbow point 


# check unsupervised_mall file on collab 


 
# silhouette_score  -- score used to find the accuracy 

# from sklearn.metrics import silhouette_score

# score = silhouette_score(x,y_pred)
# score

# here the score is 0.44 it is less because we removed the gender column 

 