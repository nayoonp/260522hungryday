import random
import streamlit as st

st.set_page_config(page_title="사칙연산 게임", page_icon="🧮")

st.title("🧮 사칙연산 게임")
st.write("간단한 사칙연산 문제를 풀면서 점수를 올려보세요!")

if "score" not in st.session_state:
    st.session_state.score = 0
if "total" not in st.session_state:
    st.session_state.total = 0
if "question" not in st.session_state:
    st.session_state.question = ""
if "answer" not in st.session_state:
    st.session_state.answer = None
if "feedback" not in st.session_state:
    st.session_state.feedback = ""
if "current" not in st.session_state:
    st.session_state.current = None

operations = {
    "전체": ["+", "-", "×", "÷"],
    "+": ["+"],
    "-": ["-"],
    "×": ["×"],
    "÷": ["÷"],
}

with st.sidebar:
    st.header("설정")
    selected = st.selectbox("연산 선택", options=list(operations.keys()), index=0)
    max_value = st.slider("숫자 최대값", min_value=5, max_value=50, value=20)
    show_answer = st.checkbox("정답 바로 보기", value=False)
    if st.button("게임 초기화"):
        st.session_state.score = 0
        st.session_state.total = 0
        st.session_state.feedback = ""
        st.session_state.question = ""
        st.session_state.answer = None
        st.session_state.current = None

st.metric("정답 수", st.session_state.score, delta=None)
st.metric("도전한 문제", st.session_state.total, delta=None)

col1, col2 = st.columns([3, 1])
with col1:
    st.subheader("문제")
    if st.session_state.question:
        st.markdown(f"### {st.session_state.question}")
    else:
        st.info("문제를 생성하려면 아래 버튼을 누르세요.")
with col2:
    if st.button("다음 문제") or st.session_state.question == "":
        generate = True
    else:
        generate = False


def generate_question():
    op = random.choice(operations[selected])
    if op == "+":
        a = random.randint(1, max_value)
        b = random.randint(1, max_value)
        question = f"{a} + {b} = ?"
        answer = a + b
    elif op == "-":
        a = random.randint(1, max_value)
        b = random.randint(1, a)
        question = f"{a} - {b} = ?"
        answer = a - b
    elif op == "×":
        a = random.randint(1, max_value)
        b = random.randint(1, max_value)
        question = f"{a} × {b} = ?"
        answer = a * b
    else:
        b = random.randint(1, max_value)
        c = random.randint(1, max_value)
        a = b * c
        question = f"{a} ÷ {b} = ? (소수 둘째 자리까지)"
        answer = round(a / b, 2)
    st.session_state.current = {
        "op": op,
        "answer": answer,
        "question": question,
    }
    st.session_state.question = question
    st.session_state.answer = None
    st.session_state.feedback = ""

if generate:
    generate_question()

with st.form(key="answer_form"):
    answer_input = st.text_input("정답을 입력하세요", value="", max_chars=20)
    submitted = st.form_submit_button("제출")

if submitted and st.session_state.current is not None:
    if answer_input.strip() == "":
        st.warning("답을 입력해주세요.")
    else:
        try:
            if st.session_state.current["op"] == "÷":
                user_answer = round(float(answer_input), 2)
            else:
                user_answer = int(answer_input)

            correct_answer = st.session_state.current["answer"]
            st.session_state.total += 1

            if user_answer == correct_answer:
                st.session_state.score += 1
                st.session_state.feedback = "✅ 정답입니다! 잘했어요."
            else:
                st.session_state.feedback = f"❌ 틀렸어요. 정답은 {correct_answer} 입니다."

            if show_answer:
                st.info(f"정답: {correct_answer}")

        except ValueError:
            st.error("숫자를 올바르게 입력해주세요. 나눗셈은 소수 둘째 자리까지 입력하세요.")

if st.session_state.feedback:
    st.write(st.session_state.feedback)

if st.session_state.question and st.session_state.current is not None and not submitted:
    st.write("답을 제출하면 결과가 표시됩니다.")

st.write("---")
st.write("### 규칙")
st.write("- +, -, ×, ÷ 문제를 풀어요.")
st.write("- ÷의 경우 소수 둘째 자리까지 맞춰야 합니다.")
st.write("- `다음 문제` 버튼으로 새로운 문제를 생성해요.")
