
import pandas as pd
import matplotlib.pyplot as plt

def convert_to_dataframe(student_list):
    data = []

    for s in student_list:
        row = {
            "StudentID": s.student_id,
            "Name": s.name,
            "Age": s.age,
            "Gender": s.gender,
            "Class": s.class_name,
            "Math": s.subjects["Math"],
            "Science": s.subjects["Science"],
            "English": s.subjects["English"],
            "AvgMarks": s.get_average_marks(),
            "Grade": s.get_grade(),
            "Attendance": s.attendance
        }
        data.append(row)

    return pd.DataFrame(data)

def generate_charts(df):
    df.groupby("Class")["AvgMarks"].mean().plot(kind='bar')
    plt.title("Average Marks per Class")
    plt.xlabel("Class")
    plt.ylabel("Avg Marks")
    plt.show()

    df["Grade"].value_counts().plot(kind='pie', autopct='%1.1f%%')
    plt.title("Grade Distribution")
    plt.show()
