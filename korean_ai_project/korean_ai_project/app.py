import os
import streamlit as st
from openai import OpenAI

st.set_page_config(page_title="Korean AI", page_icon="🇰🇷", layout="centered")

st.title("🇰🇷 Korean AI")
st.write("안녕! 무엇이든 편하게 물어봐 😊")

api_key = st.secrets.get("OPENAI_API_KEY", os.getenv("OPENAI_API_KEY", ""))
if not api_key:
    st.info("아직 AI 연결 설정이 필요해요. 배포한 뒤 Streamlit의 Secrets에 OPENAI_API_KEY를 추가해 주세요.")
    st.stop()

client = OpenAI(api_key=api_key)

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

prompt = st.chat_input("궁금한 것을 입력해 봐!")
if prompt:
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("생각하고 있어요..."):
            try:
                response = client.responses.create(
                    model=os.getenv("OPENAI_MODEL", "gpt-6"),
                    instructions="너는 Korean AI야. 친절하고 재미있게, 쉬운 한국어로 답해 줘.",
                    input=prompt,
                )
                answer = response.output_text
            except Exception as exc:
                answer = "오류가 발생했어요. API 키와 모델 설정을 확인해 주세요.\n\n" + str(exc)
            st.markdown(answer)

    st.session_state.messages.append({"role": "assistant", "content": answer})
