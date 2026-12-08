# AI Poet ✒️

주제, 분위기, 형식, 언어를 선택하면 OpenAI API로 시를 생성하는 Streamlit 앱입니다.

## 로컬 실행

1. Python 설치 후 `pip install -r requirements.txt` 실행.
2. 로컬에서만 `.env` 파일을 만들고 `OPENAI_API_KEY=본인에게_허용된_API_키`를 설정합니다.
3. `streamlit run app.py` 실행.

## Streamlit Community Cloud 배포

1. GitHub 저장소에 app.py, requirements.txt, .gitignore, README.md만 올립니다.
2. https://share.streamlit.io 에서 GitHub 계정으로 연결한 후 Create app을 선택합니다.
3. 저장소, 브랜치(main), Main file path(app.py)를 지정합니다.
4. Advanced settings > Secrets에 아래처럼 입력합니다. 예시 값을 실제 허용된 키로 교체합니다.

```toml
OPENAI_API_KEY = "여기에_허용된_API_키"
OPENAI_MODEL = "gpt-4o-mini"
```

수업에서 지정한 모델이 있으면 OPENAI_MODEL을 변경하세요. 필요하면 Secrets에 `APP_PASSWORD = "별도의_앱_접속_비밀번호"`를 추가해 접근을 제한하고 교수님에게만 비밀번호를 전달하세요.

5. Save 후 Deploy를 누릅니다. 실제 생성된 streamlit.app 주소에서 시 생성 기능을 확인합니다.
6. 과제에 실제 배포 주소를 제출합니다.

## 주의

- `.env`, `.streamlit/secrets.toml`, API 키 자체는 GitHub에 절대 올리지 않습니다. 웹에서 직접 업로드할 때도 반드시 제외합니다.
- 공유 API 키는 담당 교수님의 허락 범위에서 사용합니다. 외부 공개 앱은 키를 직접 노출하지 않아도 타인이 호출해 사용량이 증가할 수 있습니다. 가능한 경우 접근을 제한하세요.
- API 호출에는 사용량에 따른 비용이 발생할 수 있습니다.
