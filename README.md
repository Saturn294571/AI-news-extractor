# AI News Extractor v1.0 (Local Edition)

## 📖 프로젝트 목적 (Purpose)

이 프로젝트는 Reddit의 주요 AI 관련 서브레딧(Subreddit)에서 매일 상위 5개의 인기 게시글을 자동으로 수집하여, 날짜별 텍스트 파일로 로컬에 저장하는 **자동화된 '도메인 인텔리전스' 파이프라인**입니다.

매일 수동으로 AI 트렌드를 검색하는 '마찰'을 제거하고, 가장 중요한 정보를 자동으로 필터링하여 학습과 분석에만 집중할 수 있도록 돕습니다.

-   **대상 서브레딧:**
    -   `r/MachineLearning`
    -   `r/ArtificialInteligence`
    -   `r/Futurology`
    -   `r/singularity`
    -   `r/ChatGPT`
-   **결과물:** 매일 `reports/` 폴더 내에 `ai_news_YYYY-MM-DD.txt` 파일이 생성됩니다.

---

## 🚀 시작하기 (Getting Started)

이 시스템을 실행하기 위해 다음 4단계를 따르십시오.

### 1. 프로젝트 복제 (Clone)

먼저, 이 레포지토리를 당신의 로컬 컴퓨터로 복제합니다.

```bash
git clone [https://github.com/당신의_GitHub_ID/ai-news-pipeline.git](https://github.com/당신의_GitHub_ID/ai-news-pipeline.git)
cd ai-news-pipeline
````

### 2\. 환경 설정 (Setup)

이 스크립트는 Python 3가 필요하며, `praw` 라이브러리를 사용하여 Reddit API와 통신합니다.

```bash
# requirements.txt에 명시된 라이브러리 설치
pip install -r requirements.txt
```

### 3\. Reddit API 인증 (Authentication)

스크립트가 Reddit에서 데이터를 가져오려면 API '열쇠'가 필요합니다.

1.  Reddit에 로그인한 후, [https://www.reddit.com/prefs/apps](https://www.reddit.com/prefs/apps) 페이지로 이동합니다.
2.  페이지 하단의 **'are you a developer? create an app...'** 버튼을 클릭합니다.
3.  다음과 같이 앱을 등록합니다.
      * **name:** `my-ai-analyzer` (자유롭게 입력)
      * **type:** `script` 선택
      * **redirect uri:** `http://localhost:8080` (정확히 입력)
4.  앱이 생성되면, `personal use script` 바로 아래의 긴 문자열(**Client ID**)과 `secret` 옆의 긴 문자열(**Client Secret**)을 복사합니다.

### 4\. 설정 파일 생성 (Configuration)

이제 복사한 '열쇠'를 프로젝트에 알려줄 차례입니다.

1.  이 레포지토리의 `config.json.example` 파일을 복사하여 `config.json` 파일을 생성합니다.
    ```bash
    # (프로젝트 폴더 내에서)
    cp config.json.example config.json
    ```
2.  방금 생성한 `config.json` 파일을 열어, 3개의 값을 채워넣습니다.
    ```json
    {
      "CLIENT_ID": "방금 복사한 당신의 Client ID",
      "CLIENT_SECRET": "방금 복사한 당신의 Client Secret",
      "USER_AGENT": "my_ai_news_analyzer v1.0 by /u/당신의_Reddit_ID"
    }
    ```
    **(주의)**: `config.json` 파일은 `.gitignore`에 의해 GitHub에 업로드되지 않으므로, 당신의 API 키는 안전하게 로컬에만 보관됩니다.

-----

## 🏃 사용 방법 (How to Use)

모든 설정이 완료되었습니다. 프로젝트 폴더 내의 터미널에서 다음 명령어를 실행하면 됩니다.

```bash
python3 get_ai_news_v1.0.py
```

스크립트가 실행되면 `reports/` 폴더 안에 `ai_news_YYYY-MM-DD.txt` 파일이 생성된 것을 확인할 수 있습니다.

이후 매일 이 스크립트를 실행하여 최신 AI 뉴스를 자동으로 수집하십시오. (Linux/macOS 사용자는 `cron`을, Windows 사용자는 '작업 스케줄러'를 사용하여 이 스크립트의 실행을 자동화할 수 있습니다.)
