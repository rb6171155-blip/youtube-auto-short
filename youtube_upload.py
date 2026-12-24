import re
import os
import sys
import google.auth.transport.requests
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload
from googleapiclient.errors import HttpError

# ==============================================================================
# アップロード公開設定スイッチ
# ==============================================================================
# ENABLE_SCHEDULED_PUBLISH:
#   False: 本番「一般公開（public）」モード（予約公開 publishAt を無効化して即時一般公開）
#   True : 本番運用用「24時間後予約公開（publishAt + private）」モード
ENABLE_SCHEDULED_PUBLISH = True

# デフォルトのプライバシーステータス（ENABLE_SCHEDULED_PUBLISH = True 時に適用）
DEFAULT_PRIVACY_STATUS = 'public'
# ==============================================================================

CLIENT_ID = os.environ.get('YOUTUBE_CLIENT_ID')
CLIENT_SECRET = os.environ.get('YOUTUBE_CLIENT_SECRET')
REFRESH_TOKEN = os.environ.get('YOUTUBE_REFRESH_TOKEN')
PUBLISH_AT = os.environ.get('YOUTUBE_PUBLISH_AT', '')
PRIVACY_STATUS = os.environ.get('YOUTUBE_PRIVACY_STATUS', DEFAULT_PRIVACY_STATUS)
VIDEO_PATH = os.environ.get('VIDEO_PATH', os.path.join('test_output', 'shorts_test.mp4'))
VIDEO_TITLE = os.environ.get('YOUTUBE_VIDEO_TITLE', '医療法人 西田医院 #Shorts')
VIDEO_DESCRIPTION = os.environ.get('YOUTUBE_VIDEO_DESCRIPTION', '医療法人 西田医院公式 YouTube Shorts\n\n#西田医院 #リハビリ #介護 #医療 #Shorts')

def get_authenticated_service():
    if not CLIENT_ID or not CLIENT_SECRET or not REFRESH_TOKEN:
        print("Error: Missing required YouTube OAuth credentials in environment variables.", file=sys.stderr)
        sys.exit(1)

    try:
        credentials = Credentials(
            token=None,
            refresh_token=REFRESH_TOKEN,
            token_uri="https://oauth2.googleapis.com/token",
            client_id=CLIENT_ID,
            client_secret=CLIENT_SECRET,
            scopes=["https://www.googleapis.com/auth/youtube.upload"]
        )

        request = google.auth.transport.requests.Request()
        credentials.refresh(request)
        return build('youtube', 'v3', credentials=credentials)
    except Exception as e:
        print(f"Error authenticating with YouTube API: {e}", file=sys.stderr)
        sys.exit(1)

def upload_video(youtube, file_path, publish_at=None, title=VIDEO_TITLE, description=VIDEO_DESCRIPTION, privacy_status=DEFAULT_PRIVACY_STATUS):
    if not os.path.exists(file_path):
        print(f"Error: Video file not found at {file_path}", file=sys.stderr)
        sys.exit(1)

    # 予約公開(publishAt)が指定されている場合、YouTube API仕様によりprivacyStatusは必ずprivateである必要がある
    if publish_at:
        privacy_status = 'private'

    print(f"Target video file: {file_path}")
    print(f"Target privacyStatus: {privacy_status}")
    if publish_at:
        print(f"Scheduled publish time (publishAt): {publish_at}")
    else:
        print("Scheduled publish (publishAt): Disabled (Instant Upload)")

    # #Shortsタグが含まれていることを確認
    if '#Shorts' not in title and '#shorts' not in title:
        title = f"{title} #Shorts"
    if '#Shorts' not in description and '#shorts' not in description:
        description = f"{description}\n\n#Shorts"

    # 指定ハッシュタグ（自動予約投稿されるYouTube動画の説明文末尾に追加、重複防止・順序厳守）
    REQUIRED_HASHTAGS = [
        "#八幡西区", "#木屋瀬", "#北九州", "#リハビリ", "#痛み",
        "#腰痛", "#膝痛", "#肩痛", "#関節痛", "#通所リハビリ",
        "#デイケア", "#通所介護", "#小規模多機能", "#介護",
        "#介護施設", "#地域医療", "#求人", "#介護求人",
        "#医療求人", "#北九州求人", "#木屋瀬求人", "#Shorts"
    ]
    existing_tags = set(re.findall(r'#[^\s#]+', description))
    tags_to_add = [tag for tag in REQUIRED_HASHTAGS if tag not in existing_tags]
    if tags_to_add:
        description = f"{description.rstrip()}\n\n{' '.join(tags_to_add)}"

    body = {
        'snippet': {
            'title': title,
            'description': description,
            'tags': ['Shorts', '西田医院', 'リハビリ', '介護', '医療']
        },
        'status': {
            'privacyStatus': privacy_status,
            'selfDeclaredMadeForKids': False
        }
    }

    # publishAt が明示指定された場合のみ追加
    if publish_at:
        body['status']['publishAt'] = publish_at

    try:
        media = MediaFileUpload(file_path, chunksize=-1, resumable=True, mimetype='video/mp4')
        request = youtube.videos().insert(
            part=','.join(body.keys()),
            body=body,
            media_body=media
        )

        print(f"Starting video upload to YouTube (privacyStatus: {privacy_status})...")
        response = None
        while response is None:
            status, response = request.next_chunk()
            if status:
                print(f"Uploaded {int(status.progress() * 100)}%")

        video_id = response.get('id')
        status_info = response.get('status', {})
        snippet_info = response.get('snippet', {})

        print(f"Upload successful. Video ID: {video_id}")
        print(f"Uploaded Video Title: {snippet_info.get('title')}")
        print(f"Confirmed Privacy Status: {status_info.get('privacyStatus')}")
        if 'publishAt' in status_info:
            print(f"Confirmed publishAt: {status_info.get('publishAt')}")

        return response
    except HttpError as e:
        print(f"YouTube API HTTP Error: {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"Unexpected error during upload: {e}", file=sys.stderr)
        sys.exit(1)


# --- 予約公開スロット割り当て（2026-12-24） ---
# GitHub Actionsの開始遅れ（数時間）に左右されず、公開時刻を
# 毎日 09:00 / 12:30 / 20:00 JST に合わせるため、アップロード時に
# 次の空きスロットを publishAt として予約する。
# 割り当て済みスロットは state/publish_schedule.json に記録し、
# 同じスロットへの重複割り当てと過去時刻への予約を防ぐ。
import json
from datetime import datetime, timedelta, timezone

JST = timezone(timedelta(hours=9))
PUBLISH_SLOTS_JST = [(9, 0), (12, 30), (20, 0)]
PUBLISH_STATE_PATH = os.path.join('state', 'publish_schedule.json')

def next_publish_slot(now=None, last_assigned=None):
    now = now or datetime.now(timezone.utc)
    # アップロード完了前に公開時刻が来ないよう30分の余裕を取る
    earliest = now + timedelta(minutes=30)
    if last_assigned is not None and last_assigned >= earliest:
        earliest = last_assigned + timedelta(minutes=1)
    day = earliest.astimezone(JST).date()
    for offset in range(0, 8):
        d = day + timedelta(days=offset)
        for hh, mm in PUBLISH_SLOTS_JST:
            slot = datetime(d.year, d.month, d.day, hh, mm, tzinfo=JST)
            if slot > earliest:
                return slot
    raise RuntimeError('no publish slot found')

def assign_publish_slot():
    last = None
    if os.path.exists(PUBLISH_STATE_PATH):
        try:
            data = json.load(open(PUBLISH_STATE_PATH))
            if data.get('last_publish_at'):
                last = datetime.fromisoformat(data['last_publish_at'])
        except Exception:
            last = None
    slot = next_publish_slot(last_assigned=last)
    os.makedirs('state', exist_ok=True)
    with open(PUBLISH_STATE_PATH, 'w') as f:
        json.dump({'last_publish_at': slot.isoformat()}, f, ensure_ascii=False, indent=2)
    return slot.astimezone(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ')


def main():
    youtube = get_authenticated_service()

    # スイッチフラグによるモード判定
    if ENABLE_SCHEDULED_PUBLISH:
        target_publish_at = PUBLISH_AT if PUBLISH_AT else assign_publish_slot()
        target_privacy_status = 'private'
        print("[MODE] Scheduled Publish Mode ACTIVE (publishAt enabled, privacyStatus: private)")
    else:
        target_publish_at = None
        target_privacy_status = PRIVACY_STATUS if PRIVACY_STATUS else DEFAULT_PRIVACY_STATUS
        print(f"[MODE] Public Instant Upload Mode ACTIVE (publishAt disabled, privacyStatus: {target_privacy_status})")

    upload_video(
        youtube=youtube,
        file_path=VIDEO_PATH,
        publish_at=target_publish_at,
        title=VIDEO_TITLE,
        description=VIDEO_DESCRIPTION,
        privacy_status=target_privacy_status
    )

if __name__ == '__main__':
    main()