import streamlit as st

st.set_page_config(page_title="Тренажёр английской грамматики", page_icon="📘")
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&display=swap');

.stApp {
background-color: #F4F8FD;
color: #263B55;
font-family: 'Inter', sans-serif;
}

h1, h2, h3 {
color: #17365D !important;
font-family: 'Inter', sans-serif !important;
font-weight: 700 !important;
}

.stMarkdown, .stText {
font-family: 'Inter', sans-serif;
}

div[data-testid="stExpander"] {
background-color: #FFFFFF;
border: 1px solid #D5E3F3;
border-radius: 12px;
}

div[data-testid="stForm"] {
background-color: #FFFFFF;
border: 1px solid #D5E3F3;
border-radius: 14px;
padding: 20px;
}

.stButton > button,
.stFormSubmitButton > button {
background-color: #3979C8;
color: white;
border-radius: 9px;
border: none;
font-family: 'Inter', sans-serif;
font-weight: 600;
}

.stButton > button:hover,
.stFormSubmitButton > button:hover {
background-color: #285F9F;
color: white;
border: none;
}

</style>
""", unsafe_allow_html=True)

topics = {
    "1": {
        "title": "Настоящие времена",
        "tenses": [
            {
                "name": "Present Simple",
                "description": "Используется для привычек, фактов и регулярных действий.",
                "formula": "Утверждение: подлежащее + глагол (для he/she/it — глагол + s)",
                "example": "She works every day. — Она работает каждый день.",
            },
            {
                "name": "Present Continuous",
                "description": "Используется для действий, происходящих сейчас или в текущий период.",
                "formula": "Подлежащее + am/is/are + глагол с окончанием -ing",
                "example": "They are studying now. — Они сейчас занимаются.",
            },
            {
                "name": "Present Perfect",
                "description": "Используется для действий, связанных с настоящим результатом, или жизненного опыта.",
                "formula": "Подлежащее + have/has + третья форма глагола",
                "example": "I have finished my homework. — Я закончил домашнюю работу.",
            },
            {
                "name": "Present Perfect Continuous",
                "description": "Подчёркивает длительность действия, начавшегося в прошлом и продолжающегося сейчас.",
                "formula": "Подлежащее + have/has been + глагол с окончанием -ing",
                "example": "She has been reading for an hour. — Она читает уже час.",
            },
        ],
        "exercises": [
            {
                "question": "He ___ to work by bus every day.",
                "options": ["go", "goes", "is going"],
                "answer": "goes",
            },
            {
                "question": "Look! The children ___ in the garden.",
                "options": ["play", "are playing", "have played"],
                "answer": "are playing",
            },
            {
                "question": "I ___ this film three times.",
                "options": ["see", "am seeing", "have seen"],
                "answer": "have seen",
            },
            {
                "question": "We ___ English for two years.",
                "options": [
                    "study",
                    "are studying",
                    "have been studying",
                ],
                "answer": "have been studying",
            },
        ],
    },
    "2": {
        "title": "Прошедшие времена",
        "tenses": [
            {
                "name": "Past Simple",
                "description": "Используется для завершённых действий в прошлом.",
                "formula": "Подлежащее + глагол во второй форме или с окончанием -ed",
                "example": "We visited London last year. — Мы посетили Лондон в прошлом году.",
            },
            {
                "name": "Past Continuous",
                "description": "Используется для действия, которое происходило в определённый момент прошлого.",
                "formula": "Подлежащее + was/were + глагол с окончанием -ing",
                "example": "I was cooking at six o’clock. — Я готовил в шесть часов.",
            },
            {
                "name": "Past Perfect",
                "description": "Показывает, что действие завершилось до другого момента или действия в прошлом.",
                "formula": "Подлежащее + had + третья форма глагола",
                "example": "She had left before I arrived. — Она ушла до того, как я приехал.",
            },
            {
                "name": "Past Perfect Continuous",
                "description": "Подчёркивает длительность действия до определённого момента в прошлом.",
                "formula": "Подлежащее + had been + глагол с окончанием -ing",
                "example": "He had been waiting for an hour before the bus came. — Он ждал уже час, прежде чем приехал автобус.",
            },
        ],
        "exercises": [
            {                "question": "They ___ their grandparents last weekend.",
                "options": ["visit", "visited", "had visited"],
                "answer": "visited",
            },
            {
                "question": "At 8 p.m. yesterday, I ___ dinner.",
                "options": ["cooked", "was cooking", "had cooked"],
                "answer": "was cooking",
            },
            {
                "question": "The train ___ before we reached the station.",
                "options": ["left", "was leaving", "had left"],
                "answer": "had left",
            },
            {
                "question": "She was tired because she ___ all day.",
                "options": [
                    "worked",
                    "was working",
                    "had been working",
                ],
                "answer": "had been working",
            },
        ],
    },
    "3": {
        "title": "Пассивный залог (Passive Voice)",
        "tenses": [
            {
                "name": "Present Simple Passive",
                "description": "Используется, когда действие совершается над предметом или человеком в настоящем времени.",
                "formula": "Подлежащее + am/is/are + третья форма глагола (V3).",
                "example": "English is spoken in many countries. — На английском говорят во многих странах."
            },
            {
                "name": "Past Simple Passive",
                "description": "Используется для описания действий, которые были совершены над предметом или человеком в прошлом.",
                "formula": "Подлежащее + was/were + третья форма глагола (V3).",
                "example": "The window was broken yesterday. — Окно было разбито вчера."
            },
            {
                "name": "Future Simple Passive",
                "description": "Используется для описания действий, которые будут совершены над предметом или человеком в будущем.",
                "formula": "Подлежащее + will be + третья форма глагола (V3).",
                "example": "The work will be finished tomorrow. — Работа будет закончена завтра."
            },
            {
                "name": "Present Perfect Passive",
                "description": "Используется, когда действие уже совершено и важен его результат в настоящем.",
                "formula": "Подлежащее + have/has been + третья форма глагола (V3).",
                "example": "The letter has been written. — Письмо написано."
            }
        ],
        "exercises": [
            {
                "question": "English ___ in many countries.",
                "options": ["speaks", "is spoken", "spoke"],
                "answer": "is spoken"
            },
            {
                "question": "The house ___ last year.",
                "options": ["was built", "is built", "will build"],
                "answer": "was built"
            },
            {
                "question": "The homework ___ tomorrow.",
                "options": ["is done", "was done", "will be done"],
                "answer": "will be done"
            },
            {
                "question": "The room ___ already.",
                "options": ["has been cleaned", "is cleaning", "cleaned"],
                "answer": "has been cleaned"
            }
        ]
    },
}

st.title("📘 Тренажёр английской грамматики")
st.write("Выберите тему, повторите правила и проверьте себя.")

topic_key = st.selectbox(
    "Выберите тему",
    options=list(topics.keys()),
    format_func=lambda key: topics[key]["title"],
)

topic = topics[topic_key]

st.header(topic["title"])

st.subheader("Правила")
for tense in topic["tenses"]:
    with st.expander(tense["name"]):
        st.write(tense["description"])
        st.markdown(f"**Формула:** {tense['formula']}")
        st.markdown(f"**Пример:** {tense['example']}")

st.subheader("Проверка знаний")

with st.form(key=f"quiz_form_{topic_key}"):
    for i, exercise in enumerate(topic["exercises"]):
        st.markdown(f"**{i + 1}. {exercise['question']}**")
        st.radio(
            "Выберите ответ:",
            options=exercise["options"],
            index=None,
            key=f"answer_{topic_key}_{i}",
            label_visibility="collapsed",
        )

    submitted = st.form_submit_button("Проверить ответы")

if submitted:
    answers = [
        st.session_state.get(f"answer_{topic_key}_{i}")
        for i in range(len(topic["exercises"]))
    ]

    if any(answer is None for answer in answers):
        st.warning("Ответьте на все вопросы, прежде чем проверять результат.")
    else:
        score = sum(
            answer == exercise["answer"]
            for answer, exercise in zip(answers, topic["exercises"])
        )
        st.session_state[f"result_{topic_key}"] = (score, answers)

result = st.session_state.get(f"result_{topic_key}")

if result:
    score, answers = result
    st.subheader(f"Результат: {score} из {len(topic['exercises'])}")

    for i, (answer, exercise) in enumerate(zip(answers, topic["exercises"])):
        if answer == exercise["answer"]:
            st.success(f"Вопрос {i + 1}: правильно — {answer}")
        else:
            st.error(
                f"Вопрос {i + 1}: ваш ответ — {answer}. "
                f"Правильный ответ — {exercise['answer']}."
            )
