<프로젝트 소개>

저는 평소 어떤 종류의 공부든 거의 pdf 자료를 보고 합니다. 하지만 대부분 요약본이 아닌 전체본이라 보니 내용을 하나씩 보며 일일히 정리하면서 중요한 내용을 요악하기엔 시간이 많이 들었던 경험이 있었습니다.

그래서 이 시간을 아끼고, 아낀 시간에 하나라도 더 공부를 하기 위해서 pdf 파일의 내용를 요약 정리를 빠르게 할수 있는 프로그램을 만들어보고 싶었습니다.




<사용 기술>

Gemini를 활용 하였고 PDF 파일의 내용을 요약해줍니다. Gemini는 3.8 flash를 사용하였습니다.

Python, streamlit (웹 애플리케이션과 UI 구축),  PyPDF2 (파일 입출력과 문서 텍스트를 추출), Google Gemini API (생성형 AI 기반 요약)을 사용하였습니다.




<실행 방법>

1. api key를 먼저 https://aistudio.google.com/ 에서 발급. 

2. app.py 소스코드에 들어간 후, 발급받은 api key를 6번째 줄 genai.configure(api_key="user_api_key")에 user_api_key 문구를 지운 후 붙혀넣음.

3. 하단 Terminal을 들어간 후에 streamlit run app.py 를 입력후 엔터하면 streamlit 이라는 pdf 파일을 업로드가 가능한 인터넷 창이 하나가 뜸.

4. 요약을 하고싶은 pdf 파일을 업로드 하면 결과가 뜸.