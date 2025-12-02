from models.person import Person

class Student(Person):
    def __init__(self, name, age, gender, student_id, class_name, subjects, attendance):
        super().__init__(name, age, gender)
        self.student_id = student_id
        self.class_name = class_name
        self.subjects = subjects
        self.attendance = attendance

    def get_average_marks(self):
        total_marks = sum(self.subjects.values())
        return total_marks / len(self.subjects)

    def get_grade(self):
        avg = self.get_average_marks()
        if avg >= 85:
            return 'A'
        elif avg >= 70:
            return 'B'
        elif avg >= 50:
            return 'C'
        else:
            return 'D'
