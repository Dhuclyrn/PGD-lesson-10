import pgzrun
import time

WIDTH = 870
HEIGHT = 650
TITLE = "quiz"

marquee_box = Rect(0, 0, 880, 80)
question_box = Rect(0, 0, 650, 150)
timer_box = Rect(0, 0, 150, 150)
skip_box = Rect(0, 0, 150, 330)
answer_box1 = Rect(0, 0, 300, 150)
answer_box2 = Rect(0, 0, 300, 150)
answer_box3 = Rect(0, 0, 300, 150)
answer_box4 = Rect(0, 0, 300, 150)

marquee_box.move_ip(0, 0)
question_box.move_ip(20, 100)
timer_box.move_ip(700, 100)
skip_box.move_ip(700, 270)
answer_box1.move_ip(20, 270)
answer_box2.move_ip(370, 270)
answer_box3.move_ip(20, 450)
answer_box4.move_ip(370, 450)

score = 0
time_left = 10
is_gameover = False
question_file_name = "questions.txt"
marquee_message = ""
answer_boxes = [answer_box1,answer_box2,answer_box3,answer_box4]
questions = []
question_count = 0 #Total number of qn
question_index = 0 #current qn

def draw():
    global marquee_message
    screen.clear()
    screen.fill((70, 23, 143))

    screen.draw.filled_rect(marquee_box, (70, 23, 143))
    screen.draw.filled_rect(question_box, "light coral")
    screen.draw.filled_rect(skip_box, "light blue")
    screen.draw.filled_rect(timer_box, "lightgreen")
    screen.draw.filled_rect(answer_box1, (226, 27, 60))
    screen.draw.filled_rect(answer_box2,(19, 104, 206))
    screen.draw.filled_rect(answer_box3,(216, 158, 0))
    screen.draw.filled_rect(answer_box4, (38, 137, 12))

    marquee_message = f"Welcome to Quiz..Q: {question_index} of {question_count}"
    screen.draw.textbox(marquee_message, marquee_box, color = "white")
    screen.draw.textbox(str(time_left), timer_box, color = "white" )
    screen.draw.textbox("Skip!", skip_box, color = "white")
    screen.draw.textbox(question[0].strip(),question_box, color = "white")

    index = 1
    for answer_box in answer_boxes:
        screen.draw.textbox(question[index].strip(),answer_box, color = "white")
        index += 1

def move_marquee():
    marquee_box.x = marquee_box.x - 2
    if marquee_box.right < 0:
        marquee_box.left = WIDTH

def update():
    move_marquee()

def read_question_file():
    global question_count, questions
    q_file = open(question_file_name,"r")
    for question in q_file:
        questions.append(question)
        question_count += 1
    q_file.close()

def read_next_question():
    global question_index
    question_index += 1
    return questions.pop(0).split("|")

def on_mouse_down(pos):
    index = 1
    for box in answer_boxes:
        if box.collidepoint(pos):
            if index is int(question[5]):
                correct_answer()
            else:
                game_over()
        index = index + 1
    if skip_box.collidepoint(pos):
        skip_question()

def correct_answer():
    global score, question, questions, time_left
    score += 1
    if questions:
        question = read_next_question()
        time_left = 10
    else:
        game_over()

def game_over():
    global question, time_left, is_gameover
    message = f"Game over!\nYou got {score} questions correct!"

    question = [message, "-", "-", "-", "-", 5]
    time_left = 0
    is_gameover = True

def skip_question():
    global question, time_left
    if questions and not is_gameover:
        question = read_next_question()
        time_left = 10 
    else:
        game_over()

def timer():
    global time_left
    if time_left:
        time_left = time_left - 1
    else:
        game_over()



clock.schedule_interval(timer,1)






read_question_file()
question = read_next_question()


pgzrun.go()


