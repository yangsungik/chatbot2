# Google 뉴스 요약 챗봇

구글 검색(Google News RSS)을 이용해 **뉴스 10건**을 가져와 요약해서 보여주는 챗봇입니다.  
**제미나이(Gemini)** API를 설정하면 수집한 뉴스를 제미나이로 요약해 기존 요약을 대체합니다.

## 기능

- **주제 입력** → 해당 주제로 뉴스 10건 검색 후 요약 출력
- **엔터만 입력** → 한국 최신 뉴스 10건 요약 출력
- **제미나이(Gemini) 요약**: `.env`에 `GEMINI_API_KEY` 설정 시 수집한 뉴스를 제미나이로 요약해 대체
- API 키 없이 **Google News RSS**로 동작 (기본)
- 선택 사항: **Google Custom Search API** 키를 설정하면 주제별 웹 검색 결과도 사용 가능

## 설치

```bash
cd chatbot
pip install -r requirements.txt
```

## 실행

### 🌐 웹에서 URL로만 사용하기 (로컬 서버 없음)

**Render.com 무료 배포** — 한 번 배포하면 브라우저에서 주소만 열면 됩니다. (run.bat·python 실행 불필요)

1. **GitHub에 프로젝트 올리기**
   - [GitHub](https://github.com) 로그인 → New repository 생성
   - 이 폴더(`chatbot`) 안의 파일들을 올립니다. (또는 Cursor/VS Code에서 GitHub에 Publish)

2. **Render에서 서비스 만들기**
   - [Render](https://render.com) 가입 후 로그인
   - **New +** → **Web Service**
   - **Connect account** 로 방금 만든 GitHub 저장소 연결
   - 저장소 선택 후:
     - **Name**: `news-chatbot` (아무 이름 가능)
     - **Build Command**: `pip install -r requirements.txt`
     - **Start Command**: `gunicorn -w 1 -b 0.0.0.0:$PORT app:app`
     - **Instance Type**: Free
   - **Create Web Service** 클릭

3. **배포 완료 후**
   - 상단에 `https://news-chatbot-xxxx.onrender.com` 같은 주소가 생깁니다.
   - 이 주소를 브라우저에 넣으면 **웹에서 바로** 뉴스 요약 챗봇을 사용할 수 있습니다.
   - (제미나이 요약을 쓰려면 Render 대시보드 → Environment에서 `GEMINI_API_KEY` 추가)

---

### 로컬에서 웹으로 이용하기

**방법 1 — 한 번에 실행 (Windows)**  
폴더에서 **run.bat** 을 더블클릭 → 서버 실행 후 브라우저가 **http://127.0.0.1:5000** 으로 열립니다.

**방법 2 — 터미널에서 실행**

```bash
python app.py
```

이후 브라우저에서 **http://127.0.0.1:5000** 에 접속한 뒤, 주제를 입력하고 「뉴스 가져오기」를 누르면 됩니다.

### 터미널(CLI)에서 이용

```bash
python main.py
```

## 사용법

**웹**
1. 브라우저에서 http://localhost:5000 접속
2. 주제 입력 후 **뉴스 가져오기** 클릭 (비우면 최신 뉴스 10건)
3. 예: `인공지능`, `주식`, `날씨` 등

**CLI**
1. 실행 후 **주제**를 입력하면 해당 주제 뉴스 10건을 검색해 요약합니다.
2. **엔터만** 누르면 한국 최신 뉴스 10건을 보여줍니다.
3. **종료**: `종료`, `quit`, `exit`, `q` 입력

## 환경 변수 (선택) — API 키 보안

API 키는 **코드·GitHub에 넣지 말고** 아래처럼만 입력하세요. 자세한 단계는 **[SECRETS.md](SECRETS.md)** 를 보세요.

- **로컬**: 프로젝트 폴더에 `.env` 파일을 만들고 다음처럼 설정합니다.

| 변수 | 설명 |
|------|------|
| `GOOGLE_API_KEY` | Google Custom Search API 키 (선택) |
| `GOOGLE_CX` | Programmable Search Engine ID (선택) |
| `GEMINI_API_KEY` | 제미나이(Gemini) API 키. 설정 시 수집 뉴스를 제미나이로 요약·대체 (선택, [발급](https://aistudio.google.com/apikey)) |

설정하지 않아도 **Google News RSS**로 뉴스 검색이 동작합니다. 제미나이 요약을 쓰려면 `GEMINI_API_KEY`만 설정하면 됩니다.

**보안 (API 키 입력 방법)**  
- **로컬**: 프로젝트 폴더에 `.env` 파일을 만들고 `GEMINI_API_KEY=키값` 한 줄만 넣어 사용하세요. `.env`는 `.gitignore`에 있어 **GitHub에 올라가지 않습니다.**  
- **배포 (Render / Vercel)**: 코드나 GitHub에 키를 넣지 말고, 각 서비스 대시보드의 **Environment Variables**에 `GEMINI_API_KEY`만 추가하세요.  
- 자세한 단계: **[SECRETS.md](SECRETS.md)** 참고.

## 프로젝트 구조

```
chatbot/
├── app.py              # 웹 앱 (Flask) — 브라우저에서 이용
├── main.py             # CLI 챗봇 진입점
├── news_search.py      # Google 뉴스 검색 (RSS / Custom Search)
├── gemini_summarizer.py # 제미나이(Gemini) 뉴스 요약·대체
├── static/
│   └── index.html      # 웹 화면 (단일 HTML, CSS/JS 포함)
├── requirements.txt
├── render.yaml       # Render.com 배포 설정 (선택)
├── run.bat           # Windows 한 번에 실행 (로컬용)
├── .env.example
└── README.md
```

## 요구 사항

- Python 3.9+
