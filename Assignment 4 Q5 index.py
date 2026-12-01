import numpy as np 
import pandas as pd

#creat a sample dataset.

data = {

       'student_id': [1, 2, 3, 4, 5, 6, 7, 8, 9, 10],
       "exam_score": [72, 85, 90, 78, 88, 95, 67, 80, 92, 75],
       }
df = pd.DataFrame(data) 
#select the numerical feature column

score = df["exam_score"]

#compute descriptive statistics using numpy and pandas.

mean_value = np.mean(score)
median_value = np.median(score)
std_dev = score.std()  #sample standard deviation (ddof=1)
variance = score.var()  #sample variance (ddof=1)
q1 = np.percentile(score, 25) #25th percentile (Q1)
q2 = np.percentile(score, 50) #50th percentile (Q2)
q3 = np.percentile(score, 75) #75th percentile (Q3)

print(F"mean: {mean_value :.2f}")
print(F"median: {median_value :.2f}")
print(F"standard deviation: {std_dev :.2f}")
print(F"variance: {variance :.2f}")
print(f"quartiles: Q1={q1}, Q2={q2}, Q3={q3}")