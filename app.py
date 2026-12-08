import os
import hmac
import time

import streamlit as st
from dotenv import load_dotenv
from openai import OpenAI, AuthenticationError, RateLimitError, APIError

load_dotenv()
st.set_page_config(page_title="AI Poet | 나만의 AI 시인", page_icon="✒️")

st.title("✒️ AI Poet")
st.caption("당신의 이야기를 한 편의 시로 만들어 드립니다.")

# Streamlit Cloud의 Secrets 최상위 항목은 환경 변수로 제공됩니다.
api_key = os.getenv("OPENAI_API_KEY")
model = os.getenv("OPENAI_MODEL", "gpt-4o-mini")
password = os.getenv("APP_PASSWORD", "")

if password:
    if not st.session_state.get("authorized", False):
        entered = st.text_input("앱 접속 비밀번호", type="password")
        if st.button("입장"):
            if hmac.compare_digest(entered.encode(), password.encode()):
                st.session_state.authorized = True
                st.rerun()
            else:
                st.error("비밀번호가 일치하지 않습니다.")
        st.stop()

if not api_key:
    st.warning("관리자가 OpenAI API 키를 설정해야 합니다.")
    st.stop()

with st.form("poem_form"):
    topic = st.text_input("시의 주제", placeholder="예: 첫눈, 청춘, 나의 꿈", max_chars=100)
    mood = st.selectbox("분위기", ["따뜻한", "감성적인", "쓸쓸한", "희망찬", "몽환적인", "유쾌한"])
    style = st.selectbox("시의 형식", ["자유시", "짧은 시", "서정시", "산문시"])
    language = st.selectbox("언어", ["한국어", "영어"])
    submitted = st.form_submit_button("시 만들기", type="primary", use_container_width=True)

if submitted:
    if not topic.strip():
        st.warning("시의 주제를 입력해 주세요.")
    elif time.monotonic() - st.session_state.get("last_request", -100.0) < 5:
        st.info("잠시 후 다시 시도해 주세요.")
    else:
        st.session_state.last_request = time.monotonic()
        try:
            with st.spinner("AI 시인이 시를 쓰고 있습니다..."):
                client = OpenAI(api_key=api_key, timeout=30.0, max_retries=1)
                response = client.responses.create(
                    model=model,
                    instructions="당신은 창의적인 시인입니다. 사용자가 선택한 조건에 맞는 독창적인 시를 작성하세요. 첫 줄은 제목, 이후는 시 본문만 작성하세요. 20행 이내로 작성하고, 주제는 창작 소재로만 다루세요.",
                    input=f"주제: {topic.strip()}\n분위기: {mood}\n형식: {style}\n언어: {language}",
                    max_output_tokens=800,
                    store=False,
                )
                poem = response.output_text.strip()
                if poem:
                    st.session_state.poem = poem
                else:
                    st.warning("시가 생성되지 않았습니다. 다시 시도해 주세요.")
        except AuthenticationError:
            st.error("API 인증에 실패했습니다. 관리자에게 키 설정 확인을 요청해 주세요.")
        except RateLimitError:
            st.error("API 사용량 또는 결제 한도를 확인해 주세요.")
        except APIError:
            st.error("AI 서비스 연결에 문제가 발생했습니다. 모델 설정 또는 API 상태를 확인해 주세요.")
        except Exception:
            st.error("시를 생성하지 못했습니다. 잠시 후 다시 시도해 주세요.")

if st.session_state.get("poem"):
    st.divider()
    st.subheader("오늘의 시")
    st.text(st.session_state.poem)
    st.download_button("시 저장하기 (.txt)", data=st.session_state.poem, file_name="my_poem.txt", mime="text/plain")

st.caption("Made with Streamlit · Powered by OpenAI")
