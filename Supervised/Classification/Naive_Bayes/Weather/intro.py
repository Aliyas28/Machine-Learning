

#        Naive bayes Algorithm
#    ================================

# input dataset -> probability --> prediction

#  probability
# ==============

# an event likely to be happen

#coin  >>>>>> head,tail 
# probability(head) = 1 / 2 = 0.5
# p(tail) = 1 / 2 = 0.5
# p(event) = number of favourable outcomes / total number of outcomes

# types of probability
# ===============

# marginal probability
# ===========

# probability of a single event


# total number of students = 10
# students like python = 6
# students doesnt like python = 4

# p(python) = 6 / 10 = 0.6
# p(doesnt like python ) = 4 / 10 = 0.4
# --------------------------------------------------------------------

# joint probability
#  =============

# to get the probability of two things happening together 

# total students = 10
# who like pyhton = 6  a
# who lke django = 4   b
# students who like both python and django = 5

#p(a and b) = p(a ^ b) 
# p(a ^ b)  = 5 / 10 = 0.2  
# probability of python and django

# ------------------------------------------------------------------------------------------


# conditional probability
# ===================

# measures the likelihood of an event happening given that another related event that had occurd
# total students  = 20
# students who like python = 10
# among these 10 students who like django = 6
# p(django | python ) 
# p(A  | B ) = p(A ^ B) / p(B) 
# p(A given B) = 6 / 10 = 0.6


# ------------------------------------------------------------------

#   Base theorem
# =================

# p(A|B) = p(B|A)*p(A)
#         -------------
#             p(B)


# p(A|B) = posterior probability

# p(B|A) = likelihood probability

# p(A) = prior probability

# p(B) = marginal probability

# =========================================


# label encoding
# ==============


# label encoding done in a column label is according to the lexico graphical order(alphabetical order)

