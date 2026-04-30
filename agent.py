import json

class TeachingAgent:
    def __init__(self, student_file='students.json', kb_file='knowledge_base.json'):
        with open(student_file, 'r', encoding='utf-8') as f:
            self.students = json.load(f)
        with open(kb_file, 'r', encoding='utf-8') as f:
            self.kb = json.load(f)

    def query_student(self, name):
        for stu in self.students:
            if stu["name"] == name:
                return stu
        return None

    def query_kb(self, topic):
        results = [entry["content"] for entry in self.kb if topic in entry["topic"]]
        return results if results else ["暂无相关知识库内容。"]

    def answer_question(self, student_name, question_topic):
        student_info = self.query_student(student_name)
        kb_info = self.query_kb(question_topic)
        response = f"学生信息: {student_info}\n知识库参考: {kb_info}\n"
        response += f"综合分析后建议: 根据学生的学习进度和校区理念，家长可以按教学指引进行辅导。"
        return response
