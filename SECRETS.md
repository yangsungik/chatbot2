# API 키 보안 유지해서 입력하기

**API 키는 절대 코드나 GitHub 저장소에 넣지 마세요.** 아래 방법만 사용하세요.

---

## 1. 로컬에서 사용할 때 (내 PC)

1. 프로젝트 폴더(`chatbot`) 안에 **`.env`** 파일을 만듭니다.
2. 아래처럼 **한 줄만** 넣고 저장합니다. (실제 키로 바꾸세요.)

   ```
   GEMINI_API_KEY=여기에_발급받은_키_붙여넣기
   ```

3. **`.env`는 GitHub에 올리지 않습니다.**  
   이 프로젝트는 `.gitignore`에 `.env`가 있어서 `git add`·`git push` 해도 **저장소에 올라가지 않습니다.**

4. API 키 발급: [Google AI Studio](https://aistudio.google.com/apikey) → Create API key

---

## 2. Render에 배포했을 때

1. [Render](https://render.com) 로그인 → 해당 **Web Service** 클릭
2. 왼쪽 메뉴 **Environment** 선택
3. **Add Environment Variable** 클릭
4. **Key**: `GEMINI_API_KEY`  
   **Value**: (Google AI Studio에서 발급한 키 입력)
5. **Save Changes** → 자동으로 다시 배포됩니다.

키는 Render 서버에만 저장되고, GitHub·코드에는 노출되지 않습니다.

---

## 3. Vercel에 배포했을 때

1. [Vercel](https://vercel.com) 로그인 → 해당 프로젝트 클릭
2. 상단 **Settings** → 왼쪽 **Environment Variables**
3. **Key**: `GEMINI_API_KEY`  
   **Value**: (Google AI Studio에서 발급한 키 입력)  
   **Environment**: Production (또는 Preview 필요 시 선택)
4. **Save** 후 **Redeploy** 하면 적용됩니다.

키는 Vercel에만 저장되고, GitHub·코드에는 노출되지 않습니다.

---

## 4. 절대 하지 말 것

| 하지 말 것 | 이유 |
|------------|------|
| `app.py`, `main.py` 등 코드 안에 키 적기 | GitHub에 올라가면 누구나 볼 수 있음 |
| `.env` 파일을 `git add` 하기 | 실수로 올리면 키 노출 (`.gitignore`에 있어도 `git add -f .env` 하면 올라감) |
| 채팅·이슈·메일·스크린샷으로 키 공유 | 기록에 남아 유출됨 |
| GitHub Secrets에 키 넣고 코드에서 읽어 쓰기 | Secrets는 Actions 등에서만 쓰고, 배포 서버(Render/Vercel)는 각 플랫폼 **Environment** 사용 |

---

## 5. 키가 노출됐다면

1. [Google AI Studio](https://aistudio.google.com/apikey) 접속
2. 해당 API 키 **삭제** 또는 **Regenerate**(재발급)
3. 새 키를 **코드가 아닌** 위 1~3번 방법으로만 다시 입력

---

**요약**: 로컬은 **`.env`** 파일, 배포는 **Render/Vercel 환경 변수**에만 넣고, **GitHub에는 키를 올리지 않습니다.**
