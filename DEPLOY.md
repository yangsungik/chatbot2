# 웹에서 주소만으로 사용하기 (배포)

로컬에서 서버를 켜지 않고, **브라우저에서 URL만 열어서** 뉴스 요약 챗봇을 쓰는 방법입니다.

---

## 1. GitHub에 코드 올리기

1. [github.com](https://github.com) 에 로그인
2. **New** → **New repository** → 이름 예: `news-chatbot` → **Create repository**
3. 아래 중 편한 방법으로 이 `chatbot` 폴더 내용을 저장소에 올립니다.
   - **방법 A**: Cursor/VS Code에서 **Source Control** → **Publish to GitHub** → 이 폴더 선택
   - **방법 B**: [GitHub Desktop](https://desktop.github.com) 설치 후 이 폴더 추가 → Publish

---

## 2. Render에서 웹 서비스 만들기

1. [render.com](https://render.com) 가입 후 로그인
2. **New +** → **Web Service**
3. **Connect account** 에서 GitHub 연결 (처음이면 GitHub 권한 허용)
4. 저장소 목록에서 **news-chatbot** (또는 방금 만든 저장소 이름) 선택 → **Connect**
5. 다음처럼 입력:
   - **Name**: `news-chatbot` (원하는 이름)
   - **Region**: Singapore 또는 가까운 지역
   - **Branch**: `main`
   - **Runtime**: `Python 3`
   - **Build Command**: `pip install -r requirements.txt`
   - **Start Command**: `gunicorn -w 1 -b 0.0.0.0:$PORT app:app`
   - **Instance Type**: **Free**
6. **Create Web Service** 클릭

---

## 3. 사용하기

- 배포가 끝나면 상단에 **Your service is live at** 아래에 URL이 나옵니다.  
  예: `https://news-chatbot-xxxx.onrender.com`
- 이 주소를 브라우저 주소창에 넣으면 **웹에서 바로** 뉴스 요약 챗봇을 사용할 수 있습니다.
- 주제 입력 후 **뉴스 가져오기** 를 누르면 됩니다.

---

## 4. API 키 보안 유지 (필수)

**API 키는 절대 코드나 GitHub에 넣지 마세요.** 배포 시에는 아래처럼만 사용하세요.

### ✅ 안전한 방법 (Render 환경 변수)

1. Render 대시보드에서 해당 서비스 클릭
2. 왼쪽 메뉴 **Environment** 선택
3. **Add Environment Variable** 클릭
4. **Key**: `GEMINI_API_KEY`  
   **Value**: (Google AI Studio에서 발급한 키를 여기에만 입력)
5. **Save Changes** → 서비스가 자동으로 다시 배포됩니다.

이렇게 하면 키는 Render 서버에만 저장되고, GitHub·코드·브라우저에는 노출되지 않습니다.

### ❌ 하지 말아야 할 것

- `app.py`, `main.py` 등 코드 안에 API 키 적기
- `.env` 파일을 GitHub에 올리기 (이 프로젝트는 `.gitignore`에 `.env`가 있어 올라가지 않음)
- 채팅·메일·스크린샷으로 API 키 공유하기

### 키가 노출되었다면

- [Google AI Studio](https://aistudio.google.com/apikey) → 해당 키 **삭제** 또는 **Regenerate**
- 새 키를 발급한 뒤 Render **Environment**에 새로 입력
