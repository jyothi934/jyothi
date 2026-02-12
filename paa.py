# Import pandas library
import pandas as pd

# Create a dictionary of student data
data = {
    "Student_ID": [101, 102, 103, 104, 105],
    "Name": ["Amit", "Bhavya", "Chandan", "Divya", "Esha"],
    "Marks": [85, 78, 92, 88, 76],
    "Branch": ["BCA", "BCA", "BCA", "BCA", "BCA"]
}

# Create DataFrame
df = pd.DataFrame(data)

# Display the DataFrame
print("Student Data:")
print(df)

# Display first 3 rows
print("\nFirst 3 Records:")
print(df.head(3))

# Display last 2 rows
print("\nLast 2 Records:")
print(df.tail(2))

# Find average marks
average_marks = df["Marks"].mean()
print("\nAverage Marks:", average_marks)

# Find highest marks
highest_marks = df["Marks"].max()
print("Highest Marks:", highest_marks)

# Find lowest marks
lowest_marks = df["Marks"].min()
print("Lowest Marks:", lowest_marks)

# Students scoring more than 80
print("\nStudents Scoring More Than 80:")
print(df[df["Marks"] > 80])
