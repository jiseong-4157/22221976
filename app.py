import streamlit as st
from PyPDF2 import PdfReader
import google.generativeai as genai

# Gemini API 키 입력
genai.configure(api_key="user_api_key")

model = genai.GenerativeModel("gemini-3.8-flash")

st.title("PDF 요약")

uploaded_file = st.file_uploader("PDF 파일을 업로드하세요", type="pdf")

if uploaded_file is not None:

    pdf = PdfReader(uploaded_file)

    text = ""

    for page in pdf.pages:
        page_text = page.extract_text()

        if page_text:
            text += page_text

    st.subheader("문서 분석 중...")

    prompt = f"""
    다음 PDF 문서 내용을 한국어로 핵심만 요약해줘.

    조건:
    1. 5줄 이내
    2. 핵심 개념 중심
    3. 학생이 공부하기 쉽게 작성

    문서 내용:
    {text[:10000]}
    """

    response = model.generate_content(prompt)

    st.subheader("AI 요약 결과")

    st.write(response.text)