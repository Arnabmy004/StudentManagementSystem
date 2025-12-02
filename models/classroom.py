
class Classroom:
    def __init__(self, class_name):
        self.class_name = class_name
        self.students = []

    def add_student(self, student):
        self.students.append(student)

    def get_class_average(self):
        if not self.students:
            return 0
        return sum(s.get_average_marks() for s in self.students) / len(self.students)

    def get_topper(self):
        if not self.students:
            return None
        return max(self.students, key=lambda s: s.get_average_marks())
