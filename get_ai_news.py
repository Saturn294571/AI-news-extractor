import praw
import datetime
import json
import os
import sys

# --- v1.0 (Local Edition) ---
# 이 스크립트는 Google Drive 업로드 기능이 없습니다.
# Reddit에서 뉴스를 가져와 로컬 'reports' 폴더에 날짜별로 저장합니다.

# --- 1단계: 설정 파일 및 디렉토리 정의 ---
BASE_DIR = os.path.dirname(os.path.abspath(__file__))
CONFIG_FILE = os.path.join(BASE_DIR, "config.json")
OUTPUT_DIR = os.path.join(BASE_DIR, "reports") # 결과물 저장 폴더

def load_config():
    """config.json 파일에서 Reddit API 자격 증명을 로드합니다."""
    if not os.path.exists(CONFIG_FILE):
        print(f"오류: '{CONFIG_FILE}'을 찾을 수 없습니다.")
        sys.exit(1)
        
    with open(CONFIG_FILE, "r") as f:
        config = json.load(f)
    
    required_keys = ["CLIENT_ID", "CLIENT_SECRET", "USER_AGENT"]
    if not all(key in config for key in required_keys):
        print(f"오류: config.json 파일에 {required_keys} 키가 모두 필요합니다.")
        sys.exit(1)
        
    return config
# --------------------------------

SUBREDDITS = ['MachineLearning', 'ArtificialIntelligence', 'Futurology', 'singularity', 'ChatGPT']
POST_LIMIT = 5 # 각 서브레딧당 수집할 게시글 수

def fetch_top_posts(config):
    """Reddit에서 상위 게시글을 가져와 날짜별 텍스트 파일로 저장합니다."""
    
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    
    today_str = datetime.date.today().strftime("%Y-%m-%d")
    output_filename = os.path.join(OUTPUT_DIR, f"ai_news_{today_str}.txt")
    
    if os.path.exists(output_filename):
        print(f"성공: '{output_filename}' 파일은 이미 오늘 생성되었습니다.")
        return

    try:
        reddit = praw.Reddit(
            client_id=config["CLIENT_ID"],
            client_secret=config["CLIENT_SECRET"],
            user_agent=config["USER_AGENT"],
        )
        print("Reddit API 인증 성공...")
        
        all_posts_content = [f"--- AI 뉴스 분석 리포트 ({today_str}) ---\n", "출처: Reddit Daily Top 5\n"]
        has_at_least_one_success = False

        for sub_name in SUBREDDITS:
            try:
                print(f"r/{sub_name} 에서 데이터 가져오는 중...")
                subreddit = reddit.subreddit(sub_name)
                top_posts = subreddit.top(time_filter="day", limit=POST_LIMIT)
                
                all_posts_content.append(f"\n--- [r/{sub_name}] ---\n")
                
                count = 0
                for i, post in enumerate(top_posts):
                    all_posts_content.append(f"#{i+1}: {post.title.strip()}")
                    all_posts_content.append(f"(Upvotes: {post.score}, Comments: {post.num_comments})")
                    all_posts_content.append(f"URL: {post.url}")
                    
                    if post.selftext:
                        summary = (post.selftext[:500] + '...') if len(post.selftext) > 500 else post.selftext
                        all_posts_content.append(f"본문 요약: {summary.strip()}\n")
                    else:
                        all_posts_content.append("\n")
                    count += 1
                
                if count > 0:
                    has_at_least_one_success = True
                print(f"r/{sub_name} 에서 {count}개 포스트 가져오기 성공.")

            except Exception as e:
                print(f"!!!!!!!! 오류: r/{sub_name} 접근 중 오류 발생: {e} !!!!!!!!")
                all_posts_content.append(f"\n--- [r/{sub_name}] (오류로 인해 스킵됨) ---\n")

        if has_at_least_one_success:
            with open(output_filename, "w", encoding="utf-8") as f:
                f.write("\n".join(all_posts_content))
            print(f"\n성공: '{output_filename}' 파일이 생성되었습니다.")
        else:
            print("\n실패: 모든 서브레딧에서 데이터를 가져오지 못했습니다.")

    except Exception as e:
        print(f"!!!!!!!! 치명적 오류 (Reddit): {e} !!!!!!!!")
        print("API 자격 증명이 유효한지 config.json 파일을 다시 확인하세요.")

if __name__ == "__main__":
    BASE_DIR = os.path.dirname(os.path.abspath(__file__))
    os.chdir(BASE_DIR) 
    
    config = load_config()
    if config:
        fetch_top_posts(config)
    else:
        print("설정 파일 로드 실패. 스크립트 종료.")