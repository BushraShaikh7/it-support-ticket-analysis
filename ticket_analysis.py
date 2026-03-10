# STAGE 1 : CUSTOMER IT TICKET SUPPORT ANALYSIS

import pandas as pd 
import matplotlib.pyplot as plt

#Importing Dataset
df=pd.read_csv("dataset-tickets-multi-lang-4-20k.csv")

# Pritning the shape, columns of the dataset
print(df.shape)
print(df.columns)

#print few rows from the dataset
print(df.head())

#finding missing values
print(df.isnull().sum())

#finding duplicate values
print(df.duplicated().sum())

#distribution of ticket priority
print(df["priority"].value_counts())

#find percentage of these tickets each
count = df["priority"].value_counts()
total_rows=len(df)
percentage = count/total_rows*100
print(percentage)

#distribution of col type
print(df["type"].value_counts())

#percentage of type col
count=df["type"].value_counts()
total_rows=len(df)
percentage=count/total_rows*100
print(percentage)

#distribution for queue col
print(df["queue"].value_counts())

#counting tag_1 col
print(df["tag_1"].value_counts())

# Plotting Ticket Priority Distribution 
priority_counts = df["priority"].value_counts()
priority_counts.plot(kind="bar")

plt.title("Ticket Priority Distribution")
plt.xlabel("Priority Level")
plt.ylabel("Number of Tickets")

plt.tight_layout()
plt.savefig("priority_distribution.png")
plt.close()

#Plotting High Priority Tickets by Queue
high_priority = df[df["priority"] == "high"]
high_queue_counts = high_priority["queue"].value_counts()
high_queue_counts.plot(kind="bar")

plt.title("High Priority Tickets by Queue")
plt.xlabel("Support Queue")
plt.ylabel("Number of High Priority Tickets")

plt.tight_layout()
plt.savefig("high_priority_by_queue.png")
plt.close()