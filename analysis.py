import pandas as pd

# Load the dataset
df = pd.read_csv("students.csv")

# Print the dataset
print("Dataset:")
print(df)


# Calculate and print the average score
average_score = df['score'].mean()
highest_score = df["score"].max()
lowest_score = df["score"].min()

# Print the results
print(f"\nAverage Score: {average_score:.2f}")
print(f"Highest Score: {highest_score}")
print(f"Lowest Score:  {lowest_score}")