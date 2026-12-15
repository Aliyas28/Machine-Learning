
#  decision _ tree 
# ==================

# supervised ml algorithm used for classification and regression 
# it makes the prediction by applying series of decision rules in tree like structure


# impurity
# ========

# measures how mixed or uncertain the classes in a target column(node)


# Entropy
# =======

# measures of impurity in a dataset is called Entropy


# Entropy  =  -E plog(p)  >>>>> p >>>>>>>> probability of class in target   E = sigma 


# for  binary class
# ===============


# Entropy  = -(p(pass) * log_2(p(pass)  + p(fail)*log_2(p(fail)) 

# ===============================

# node >>>>>   2 types =root node , intermediate node


# node >>>>features 
# leafs >>>> target classes 

# =====================



# dataset >>>>> input,output

# using this dataset(features and target) we build a tree like structure
# using this data structure we make the predictions

# =========================================================================

# Age     Ex      piza    fit/unfit

# 30      no       yes       unfit
# 40      yes      yes        fit
# 35      no       no         fit
# 32      yes      no         fit

 
#  divide and conquer method 
# ===========

# the top down stratergy
# used to build a tree by splitting
# a dataset into smaller ,based on the features


# =================

# image in crm 
#   =====

# output >>> target
#  0 -14
# 1 - 9

# impurity always in b/w 0 and 1
# 1 >>>> target in mixed class
# 0 >>> target remain in single class


# parent entropy
# ================

# p(0)  = 14 / 23 = 0.60
# p(1) = 9 / 23 = 0.39


# Entropy(S) = -P(0)log2P(0)-P(1)log2P(1)
#     Entropy(S)=−(0.60)log
# 2
# 	​

# (0.60)−(0.39)log
# 2
# 	​

# (0.39)
# $$ \log_2(0.60)\approx -0.737 $$ $$ \log_2(0.39)\approx -1.358 $$

# Therefore:

# $$ Entropy(S)=-(0.60)(-0.737)-(0.39)(-1.358) $$ $$ =0.4422+0.5296 $$
# Entropy(S)≈0.972

#log2(o.60) = 0.737
# log2(0.39) = 1.358





""" 
Outlook     Windy     play
Sunny       False      No
Sunny       True       No
Overcast    False      Yes
Rainy       Flase      Yes
Rainy       True       No
Overcast    True       Yes 

"""


# Gini , Entropy 

# (p(yes),p(no))


# parent entropy  = -P(yes)log2(p(yes)) - p(no)log2(p(no))

# p(yes) = 3/6   , p(no) = 3/6

#                  = -(o.5)log2(0.5) - (0.5)log2(0.5)
#        log2(0.5) = -1
#                 =−(0.5)(−1)−(0.5)(−1)
#                 = 0.5+0.5
#                 = 1
# parent entropy = 1


# fetaure column
# ==================
# Outlook >>> split >>> sunny,overcast,rainy
# ======================================

# sunny >>>> no - 2 ,yes - 0

# -p(no)log2(p(no)) - p(yes)log2(p(yes))

# p(no) = 2/2 = 1 , p(yes) = 0

# log2(p(no)) = log2(1) = 0
# log2(p(yes)) = log2(0) = 0
#  = 0
# entropy(sunny) = 0

# overcast
# =====

# yes - 2 , no - 0

# p(yes) = 2/2 = 1 , p(no) = 0/2 = 0
#  = -(1)log2(1) - (0)log(0)
#   = -(1)(0)-0
#  = 0
# entropy(overcast) = 0


# rainy
# ===

# yes - 1 , no -1

# p(yes) = 1/2 = 0.5 , p(no) = 1/2 = 0.5

#  =-(o.5)log2(0.5) - p(0.5)log2(0.5)
#  = -(0.5)(-1) - (0.5)(-1)
#    = 0.5+0.5
#   = 1
# entropy(rain) = 1



# weighted_entropy
# ==========

# equation  = (sunny / total * entropy(sunny) ) +(overcast / total * entropy(overcast) ) + (rainy / total * entropy(rainy) )

#weighted_entropy_outlook = 2/6 * 0 + 2/6 * 0 + 2/6 *1
       
        #                  = 0 +0+2/6
        #                  = 0.33
        
        
#information_gain
# ==================

# information_gain_outlook = parent_entropy - weighted_entropy_outlook
                             
                            # = 1 - 0.33
                            #  = 0.67
                            
# =========================================================================

# feature column >>>> windy

# true - 3 , false -3

# true
# ======

# yes - 1 , no -2 

# p(yes) = 1/3 = 0.333
# p(no) = 2/3 = 0.667

# entropy = -(0.333)log2(0.333) - (0.667)log2(0.667)
#         = -(0.333)(-1.585) - (0.667)(-0.585)
#         = 0.528+0.390
#         =  0.918
# entropy(true) = 0.918



#false
# ====

# yes  =2 , no = 1 

# p(yes) = 2/3   = 0.667
# p(no)  = 1 /3 = 0.333


# weighted_entropy = -(0.667)log2(0.667) - (0.333)log2(0.333)
#                  =  -(0.667)(-0.585) - (0.333)(-1.585)
#                  = 0.390+0.528
#                   = 0.918   
# entropy(false) = 0.918


# weighted entropy
# ==============

# weighted_entropy_windy = 3/6 (0.918) + 3/6 (0.918)
#                         =0.5(0.918)+0.5(0.918)
#                         =0.459+0.459
#                          =Weighted Entropy=0.918​
#                          


# information gain
# ==================

# information_gain = parent_entropy - weighted entropy
#                   = 1 - 0.918
#information_gain_windy = 0.082


# here information_gain has larger value is in so we outlook set it as root node
# 0.67 > 0.082

# root_node = outlook

# outlook
# |  |  \
# s  o   r


# outlook   windy    play
# ---------------------------
# sunny    true      no
# sunny    false     no



""" 
finall tree using this algorithm 


                         Outlook
                    /       |        \
                 Sunny   Overcast     Rain
                   |         |          |
                  No        Yes        Windy
                                      /     \
                                   False     True
                                     |         |
                                    Yes        No
                                    
"""                                    

# Rainy  
# yes -1 no -1 
# entropy(Rainy)  = -p(yes)log2(p(yes))   - p(no)log2(p(no))
    #          =  -(1/2)log2(1/2) - (1/2)log2(1/2)
    #          = 1 
# =========================================================================

# Rainy , windy  = false 
# yes = 1,no =0

# ENTROPY = 0

# ========
# Rainy windy =true

# yes = 0 , no =1

# entropy = 0



#              steps 
# ================================

#selecting rootnode
# considering the categories from the root node
# sunny > entropy >>0
# overcast > entropy>>0
# rainy > entropy >>> 1 >> need a split
# rainy >> use >>windy
# windy >> false >> yes
# windy >> true >> no


 