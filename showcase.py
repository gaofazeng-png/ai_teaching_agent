from agent import TeachingAgent

agent = TeachingAgent()

# 模拟家长提问
student_name = "张三"
question_topic = "作业辅导"

answer = agent.answer_question(student_name, question_topic)
print("=== 家长问题模拟 ===")
print(f"学生: {student_name}, 问题: {question_topic}")
print("=== 系统生成回答 ===")
print(answer)
