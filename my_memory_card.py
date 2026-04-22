#создай приложение для запоминания информац
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QApplication, QWidget, QPushButton, QLabel, QVBoxLayout, QRadioButton,QHBoxLayout, QGroupBox, QButtonGroup
from random import shuffle
class Question():
    def __init__(self, question, right_answer, wrong1, wrong2, wrong3):
        self.question = question
        self.right_answer = right_answer
        self.wrong1 = wrong1
        self.wrong2 = wrong2
        self.wrong3 = wrong3
CURRENT_QUESTION = -1
TOTAL = 0
SCORE = 0
question_list = [
  Question('Сколько сейчас градусов?', '0 C', '+5 C', '+10 C', '-10 C'),
  Question('В какой стране проходили летние Олимпийские игры 2016 года?' ,'Китай','Ирландия','Бразилия', 'Италия'),
  Question('Какая самая горячая планета?', 'Венера', 'Сатурн', 'Меркурий', 'Марс'),
  Question('Сколько костей в теле человека?', '206','205', '201', '209'),
  Question('На каком языке говорит больше всего людей на Земле?', 'китайский', 'испанский', 'арабский', 'английский'),
  Question('Какой океан самый большой в мире?', 'Тихий', 'Индийский', 'антлантический', 'северный ледовитый'),
  Question('Кто написал Моно Лизу?', 'Леонардо да Винчи', 'Винсет Ван Гог', 'Пабло Пиккасо', ' Клод Моне'),
  Question('Какая самая длиная река в мире?', 'Нил', 'Амазонка', 'Конго', 'Гудзон'),
  Question('Сколько дней в Феврале в високосный год?', '29', '28', '30', '31'),
  Question('Сколько градусов в круге?', '360', '180', '150', '90')
]
app = QApplication([])
main_win = QWidget()

current_question = 'Какой национальности не существует?' 
main_win.setWindowTitle('Memory card')
main_win.resize(400, 200)

question = QLabel(current_question)
result = QLabel('Не правильно')
right_answer = QLabel('Правильный ответ')
button = QPushButton('Ответить')
answer_1 = QRadioButton('Ответ 1')
answer_2 = QRadioButton('Ответ 2')
answer_3 = QRadioButton('Ответ 3')
answer_4 = QRadioButton('Ответ 4')
answers = [answer_1, answer_2, answer_3, answer_4]
RadioGroupBox = QGroupBox('Варианты ответов')
AnsGroupBox = QGroupBox('Результат текста')
RadioGroup = QButtonGroup()
def start_test():
    if button.text() == 'Ответить' :
        check_answer()
    else:
        show_question()
def ask(q:Question):
    shuffle(answers)
    answers[0].setText(q.right_answer)
    answers[1].setText(q.wrong1)
    answers[2].setText(q.wrong2)
    answers[3].setText(q.wrong3)


    question.setText(q.question)
    right_answer.setText(q.right_answer)
def next_answer():
    global CURRENT_QUESTION, TOTAL, SCORE
    CURRENT_QUESTION += 1 
    if CURRENT_QUESTION == len(question_list):
        CURRENT_QUESTION = 0
        print('Статистика')
        print('Всего вопросов:', TOTAL)
        print('Правильные ответы:', SCORE)
        print('')
        TOTAL = 0
        SCORE = 0
    TOTAL += 1
    return question_list[CURRENT_QUESTION]
    
def show_question():
    RadioGroupBox.show()
    AnsGroupBox.hide()
    question = next_answer()
    ask(question)


    RadioGroup.setExclusive(False)
    answer_1.setChecked(False)
    answer_2.setChecked(False)
    answer_3.setChecked(False)
    answer_4.setChecked(False)
    RadioGroup.setExclusive(True)
    button.setText('Ответить')

show_question()

def show_result():
   RadioGroupBox.show()
   AnsGroupBox.hide()

   button.setText('следущий вопрос')
def show_correct(is_correct):
    if is_correct:
        result.setText('Правильно')
    else:
        result.setText('Не правильно')
    show_result()
def check_answer():
    global SCORE
    right_answer = answers[0]
    if right_answer.isChecked():
        SCORE += 1
        show_correct(is_correct=True)
    else:
        show_correct(is_correct=False)
RadioGroup.addButton(answer_1)
RadioGroup.addButton(answer_2)
RadioGroup.addButton(answer_3)
RadioGroup.addButton(answer_4)

RadioGroupBox.show()
AnsGroupBox.hide()
button.clicked.connect(start_test)

answer_layout_1 = QHBoxLayout()
answer_layout_2 = QHBoxLayout()
layout_quest = QVBoxLayout()
layout_ans = QVBoxLayout()
main_layout = QVBoxLayout()

answer_layout_1.addWidget(answer_1)
answer_layout_1.addWidget(answer_2 )

answer_layout_2.addWidget(answer_3)
answer_layout_2.addWidget(answer_4)
layout_quest.addLayout(answer_layout_1)
layout_quest.addLayout(answer_layout_2)

layout_ans.addWidget(result)
layout_ans.addWidget(right_answer)

RadioGroupBox.setLayout(layout_quest)
AnsGroupBox.setLayout(layout_ans)


main_layout.addWidget(question)
main_layout.addWidget(RadioGroupBox)
main_layout.addWidget(AnsGroupBox)
main_layout.addWidget(button)

main_win.setLayout(main_layout)
main_win.show()
app.exec_()