
from models.student import Student
from models.classroom import Classroom
from analysis.eda import convert_to_dataframe, generate_charts


# ------------------------

students = [
    Student("Aarav", 15, "M", 101, "10A", {"Math": 85, "Science": 80, "English": 84}, 90),
    Student("Riya", 14, "F", 102, "10A", {"Math": 70, "Science": 75, "English": 71}, 65),
    Student("Kabir", 15, "M", 103, "10A", {"Math": 78, "Science": 72, "English": 69}, 88),
    Student("Ananya", 14, "F", 104, "10A", {"Math": 90, "Science": 88, "English": 92}, 95),

    Student("Aman", 15, "M", 201, "10B", {"Math": 92, "Science": 85, "English": 87}, 70),
    Student("Neha", 14, "F", 202, "10B", {"Math": 88, "Science": 84, "English": 87}, 92),
    Student("Ishaan", 15, "M", 203, "10B", {"Math": 75, "Science": 70, "English": 72}, 80),
    Student("Sara", 14, "F", 204, "10B", {"Math": 82, "Science": 78, "English": 80}, 85),
]


student_list = students

# ------------------------
# Step 2: Convert to DataFrame
# ------------------------
df = convert_to_dataframe(student_list)

print("\nDataset Info:")
print(df.info())

print("\nSummary Statistics:")
print(df.describe())

# Overall averages
print("\nOverall Average Marks:", df["AvgMarks"].mean())
print("Overall Average Attendance:", df["Attendance"].mean())

# Group by Class
print("\nClass-wise Average Marks:")
print(df.groupby("Class")["AvgMarks"].mean())

# Group by Gender
print("\nGender-wise Average Marks:")
print(df.groupby("Gender")["AvgMarks"].mean())

# Low Attendance
print("\nLow Attendance (<75%):")
print(df[df["Attendance"] < 75][["Name", "Class", "Attendance", "AvgMarks"]])

# Grade A Students
print("\nGrade A Performers:")
print(df[df["Grade"] == "A"][["Name", "Class", "AvgMarks", "Grade"]])

# Top 3 Students
print("\nTop 3 Students:")
print(df.sort_values("AvgMarks", ascending=False).head(3)[["Name", "Class", "AvgMarks", "Grade"]])

# ------------------------
# Optional Charts
# ------------------------
generate_charts(df)
