""" 
Study       internet           Pass 
--------------------------------------  
High         Good              Yes
High         Poor              yes
High         Good              Yes
High         Poor              No
Low          Good              No
Low          Poor              No
Low          Good              No
Low          Poor              No

 """
 
 
# target = pass
# features = study,internet


# parent entropy >> pass
# =============== 

# p(yes) = 3/8 
# p(no) = 5/8

# entropy = -(3/8)log2(3/8) - 5/8log2(5/8)
#         = −(0.375)(−1.415)−(0.625)(−0.678)
#         =0.5306+0.4238

#         Entropy≈0.9544​
#          =============


# ===============================================


# feature = study 

# study >> split 
# study >> high ,low


# high = 4 > yes - 3 ,no - 1

# low > yes - 0 ,no - 1 


# entropy(high) = - (3/4)log2(3/4) - 1/4log2(1/4)
#               =   0.811     


# entropy(low) = -(0/4)log2(0/4) - 1/4log2(1/4)
#              = 0


# ============

# weighted entropy = 4/8 * entropy(high) + 4/8*entropy(low)
#                  = 4/8 * 0.811 + 0 
#                 = 0.405


# information gain
# ===================

# information_gain = parent_entropy - WE(study)
#                  =  0.954 - 0.405
#                  = 0.545



# ======================================================


# feature > internet
# ============

# internet > good ,poor

# good = 4  yes = 2  no =2
# poor = 4  yes = 1  no = 3


# entropy(good) = -(2/4)log2(2/4) - 2/4log2(2/4)
#               = 1


# entropy(poor) = -(1/4)log2(1/4) - 3/4log2(3/4)
#               = 0.8113


# ==============================

# weighted entropy
# ==================

# WE = 4/8*1 + 4/8*0.8113
#    = 0.90565

# information_gain 
# =================

# information_gain = parent_entropy - WE(INTERNET)

#                  = 0.954 - 0.9056
#                   = 0.0484


# ==================
# here the information_gain(study) is greater than information_gain(internet) >>> 0.545 > 0.0484  

# ROOT_NODE = Study
# ===========================
""" 
      study 
      /     \
    high    low
    /
  internet
   /    \
 good     poor
   /        \
  yes       tie
   
"""
# low >>> yes - 0 ,no =4  , entropy = 0


# high >>> yes - 3 , no -1 
#            entropy = 0.811

# ==================================

# selecting next feature internet
# =====================

# high , internet = good

# yes = 2 , no = 0
# entropy  = 0 

# =======

# high , internet = poor
# yes = 1 , no = 1
# entropy = 1

# next step is selecting the next feature
# here we have no next feature
# so we check for majority in it but here yes -1 , no - 1 
# so it is a tie


""" 
      study 
      /     \
    high    low
    /
  internet
   /    \
 good     poor
   /        \
  yes       tie
   
"""
# final answer
