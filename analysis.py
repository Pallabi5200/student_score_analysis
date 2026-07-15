import pandas as pd

# Load the dataset
df = pd.read_csv("students.csv")

# Print the dataset
print("Dataset:")
print(df)


# Calculate and print the average score
average_score = df['score'].mean()
print(f"\nAverage Score: {average_score:.2f}")