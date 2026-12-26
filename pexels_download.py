"""
Pexels子犬・子猫背景動画取得モジュール (Puppy/Kitten Background Video Downloader)

【設計方針】
1. 台本（ナレーション・字幕・テーマ順序・タイトル）は一切変更せず100%維持する。
2. 背景動画は犬・猫だけ（子犬・子猫を優先し、難しい時は大人の犬・猫も可）。
   台本の animal（puppy/kitten）に合わせ、URLスラッグまたはタグに
   puppy/puppies/dog/dogs（犬）・kitten/kittens/cat/cats（猫）の語が
   明確に含まれる動画だけを採用する。検索結果をそのまま信じない。
3. 人物・他の動物・物体・CG等を示す語がスラッグ/タグにある動画は除外する。
4. 縦型（高さ>幅・高さ1280以上）のMP4があり、長さ15秒以上の動画だけを採用する。
5. 条件に合う動画がなければ、無関係な動画で代用せず失敗として止める（投稿しない）。
6. 過去に使用した動画IDを state/used_video_ids.json に記録し、重複使用を避ける
   （未使用が無い場合のみ、条件を満たす既使用動画の再利用を許す）。
"""

import os
import sys
import json
import random
import re
import requests
from themes import get_theme_by_id, select_next_theme

PEXELS_API_KEY = os.environ.get('PEXELS_API_KEY')
OUTPUT_DIR = 'test_output'
CURRENT_THEME_JSON = os.path.join(OUTPUT_DIR, 'current_theme.json')
STATE_DIR = 'state'
USED_VIDEOS_JSON = os.path.join(STATE_DIR, 'used_video_ids.json')
MAX_USED_HISTORY = 300

# ==============================================================================
# 子犬・子猫検索キーワードプール（台本の animal に合わせて使い分ける）
# ==============================================================================
ANIMAL_QUERY_POOLS = {
    "puppy": [
        "cute puppy playing",
        "little puppy running",
        "puppy playing grass",
        "baby puppy cute",
        "puppy playing home",
        "happy puppy outdoors",
        "dog playing outdoors",
        "happy dog running",
    ],
    "kitten": [
        "cute kitten playing",
        "little kitten playing",
        "kitten playing home",
        "baby kitten cute",
        "kitten playing grass",
        "happy kitten indoors",
        "cat playing home",
        "happy cat indoors",
    ],
}

# 採用に必須の語（スラッグまたはタグに含まれること）。
# 子犬・子猫（puppy/kitten）を優先し、大人の犬・猫（dog/cat）も可とする。
PREFERRED_ANIMAL_WORDS = {
    "puppy": {"puppy", "puppies"},
    "kitten": {"kitten", "kittens"},
}
REQUIRED_ANIMAL_WORDS = {
    "puppy": {"puppy", "puppies", "dog", "dogs"},
    "kitten": {"kitten", "kittens", "cat", "cats"},
}

# ==============================================================================
# 不適切映像の除外キーワード（人物・医療・ジム・人工物・CG等）
# ==============================================================================
EXCLUSION_WORDS = [
    # 人物・顔・手・医療
    "doctor", "patient", "nurse", "hospital", "clinic", "medical", "surgery",
    "face", "portrait", "woman", "women", "man", "men", "girl", "boy", "person", "people",
    "model", "talking", "elderly", "senior", "human", "hand", "hands", "feet", "head",
    "child", "children", "kid", "kids", "owner", "holding", "hugging", "kissing",
    "body", "legs", "arms", "fingers", "selfie", "couple", "family", "mother", "father",

    # 子犬・子猫以外の動物
    "horse", "horses", "bird", "birds", "parrot", "fish", "rabbit", "hamster",
    "snake", "frog", "bear", "lion", "tiger", "elephant", "monkey", "pig", "cow",
    "sheep", "goat", "deer", "fox", "wolf", "duck", "chicken", "turtle", "spider",
    "insect", "butterfly", "bee", "shark", "whale", "dolphin", "penguin", "owl",
    "squirrel", "mouse", "rat", "lizard", "crocodile", "giraffe", "zebra", "kangaroo",
    "panda", "koala", "camel", "donkey", "pony", "goose", "swan", "peacock",

    # フィットネス・スポーツ・乗り物・機械・都市
    "gym", "fitness", "workout", "exercise", "training", "sports", "yoga",
    "car", "traffic", "office", "computer", "phone", "laptop", "train", "machine",
    "factory", "desk", "screen", "technology", "urban", "city", "street", "building",

    # CG・アニメーション・不適切映像・物体のみの映像
    "animation", "animated", "cartoon", "3d", "cg", "render", "abstract", "neon",
    "commercial", "dark", "nightclub", "horror", "blood", "fire", "smoke", "creepy",
    "toy", "plush", "statue", "drawing", "painting", "costume", "mascot",
]

def load_used_video_ids():
    """過去に使用した動画IDリストをロードする"""
    if os.path.exists(USED_VIDEOS_JSON):
        try:
            with open(USED_VIDEOS_JSON, 'r', encoding='utf-8') as f:
                data = json.load(f)
                return set(data.get('used_ids', []))
        except Exception as e:
            print(f"[PEXELS WARNING] Failed to read {USED_VIDEOS_JSON}: {e}")
    return set()

def save_used_video_id(video_id):
    """採用された動画IDを記録し保存する"""
    os.makedirs(STATE_DIR, exist_ok=True)
    used_ids = list(load_used_video_ids())
    if video_id in used_ids:
        used_ids.remove(video_id)
    used_ids.append(video_id)
    
    # 履歴上限の保持
    if len(used_ids) > MAX_USED_HISTORY:
        used_ids = used_ids[-MAX_USED_HISTORY:]
        
    try:
        with open(USED_VIDEOS_JSON, 'w', encoding='utf-8') as f:
            json.dump({'used_ids': used_ids, 'max_history': MAX_USED_HISTORY}, f, ensure_ascii=False, indent=2)
        print(f"[PEXELS STATE] Recorded used video ID {video_id} (Total history: {len(used_ids)})")
    except Exception as e:
        print(f"[PEXELS WARNING] Failed to save {USED_VIDEOS_JSON}: {e}")

def _video_words(video):
    """URLスラッグとタグから単語集合を取り出す"""
    url = video.get("url", "").lower()
    slug = url.split("/video/")[-1].rsplit("-", 1)[0] if "/video/" in url else url
    words = set(re.findall(r'[a-z0-9]+', slug.lower()))
    tags = video.get("tags", [])
    if isinstance(tags, list):
        for t in tags:
            words |= set(re.findall(r'[a-z0-9]+', str(t).lower()))
    return slug, words

def check_animal_video(video, animal):
    """
    子犬・子猫動画として採用できるか判定する。
    - 必須: スラッグ/タグに puppy/puppies/dog/dogs（犬）または kitten/kittens/cat/cats（猫）を含む
    - 除外: 人物・他の動物・物体・CG等を示す語を含む
    """
    slug, words = _video_words(video)
    required = REQUIRED_ANIMAL_WORDS.get(animal, set())
    if not (words & required):
        return False, f"No required {animal} word in slug/tags: '{slug}'"
    for ng in EXCLUSION_WORDS:
        if ng in words:
            return False, f"NG word '{ng}' in slug/tags: '{slug}'"
    return True, "OK"

def check_exclusion(video):
    """後方互換: 除外語のみの判定"""
    slug, words = _video_words(video)
    for ng in EXCLUSION_WORDS:
        if ng in words:
            return False, f"NG word '{ng}' in slug/tags: '{slug}'"
    return True, "OK"

def get_target_theme_and_sync():
    """
    台本テーマを選択し、test_output/current_theme.json に保存して後続パイプラインと同期する。
    （台本本文・タイトル・音声設定等は一切変更しない）
    """
    env_theme_id = os.environ.get('THEME_ID', '').strip()
    if env_theme_id:
        theme = get_theme_by_id(env_theme_id)
        print(f"[PEXELS DOWNLOAD] Using specified THEME_ID: {env_theme_id}")
    else:
        theme = select_next_theme()
        print(f"[PEXELS DOWNLOAD] Using current rotation theme: {theme.get('theme_id')}")

    if not theme:
        print("[PEXELS ERROR] Failed to determine theme.", file=sys.stderr)
        sys.exit(1)

    os.makedirs(OUTPUT_DIR, exist_ok=True)
    try:
        with open(CURRENT_THEME_JSON, 'w', encoding='utf-8') as f:
            json.dump(theme, f, ensure_ascii=False, indent=2)
        print(f"[PEXELS SYNC] Saved selected theme to {CURRENT_THEME_JSON}")
    except Exception as e:
        print(f"[PEXELS WARNING] Could not save current_theme.json: {e}")

    print(f"[PEXELS DOWNLOAD] Target theme: '{theme.get('theme_id')}' ({theme.get('title')})")
    print(f"[PEXELS DOWNLOAD] Narration: \"{theme.get('narration')}\"")
    return theme

def select_best_video_file(video):
    """動画からShortsに最適な縦型MP4ファイルを選択する（縦型でなければ採用しない）"""
    candidates = []
    for vf in video.get('video_files', []):
        if vf.get('file_type') != 'video/mp4':
            continue
        w, h = vf.get('width') or 0, vf.get('height') or 0
        # 縦型9:16に合うこと: 高さ1280以上かつ高さ>幅
        if h >= 1280 and h > w:
            candidates.append(vf)
    if not candidates:
        return None
    # 1080x1920に最も近いものを優先
    candidates.sort(key=lambda vf: abs((vf.get('height') or 0) - 1920))
    return candidates[0]

def fetch_animal_background_video(output_file_path, animal):
    """
    台本の animal（puppy/kitten）に合う子犬・子猫動画だけを取得する。
    条件に合う動画がなければ、無関係な動画で代用せず失敗として止める。
    """
    if animal not in ANIMAL_QUERY_POOLS:
        print(f"[PEXELS ERROR] Unknown animal '{animal}'. Aborting (no substitute video).", file=sys.stderr)
        sys.exit(1)

    api_key = os.environ.get('PEXELS_API_KEY')
    if not api_key:
        try:
            import winreg
            with winreg.OpenKey(winreg.HKEY_CURRENT_USER, "Environment") as key:
                api_key, _ = winreg.QueryValueEx(key, "PEXELS_API_KEY")
                os.environ["PEXELS_API_KEY"] = api_key
        except Exception:
            pass

    if not api_key:
        print("[PEXELS ERROR] PEXELS_API_KEY is not set.", file=sys.stderr)
        sys.exit(1)

    headers = {"Authorization": api_key}
    used_video_ids = load_used_video_ids()
    print(f"[PEXELS {animal.upper()}] Loaded {len(used_video_ids)} previously used video IDs.")

    queries = list(ANIMAL_QUERY_POOLS[animal])
    random.shuffle(queries)

    unused_candidates = []
    used_candidates = []
    seen_ids = set()

    for q in queries:
        for page in (1, 2, 3):
            print(f"[PEXELS SEARCH] Searching {animal} query: '{q}' page {page} (portrait mode)...")
            url = (f"https://api.pexels.com/videos/search?query={requests.utils.quote(q)}"
                   f"&per_page=80&page={page}&orientation=portrait")
            try:
                res = requests.get(url, headers=headers, timeout=15)
                res.raise_for_status()
                videos = res.json().get('videos', [])
            except Exception as e:
                print(f"[PEXELS WARNING] Search error for query '{q}' page {page}: {e}. Trying next...")
                continue
            if not videos:
                break
            for v in videos:
                v_id = v.get('id')
                if v_id in seen_ids:
                    continue
                seen_ids.add(v_id)
                # 条件1: 15秒以上の長さ（15秒Shortsに足りること）
                if v.get('duration', 0) < 15:
                    continue
                # 条件2: 子犬・子猫の必須語あり＋人物/他の動物/物体等の除外語なし
                is_ok, reason = check_animal_video(v, animal)
                if not is_ok:
                    print(f"  [EXCLUDED] Video {v_id}: {reason}")
                    continue
                # 条件3: 縦型MP4ファイルが存在すること
                vf = select_best_video_file(v)
                if not vf:
                    print(f"  [EXCLUDED] Video {v_id}: no portrait MP4 (height>=1280, height>width)")
                    continue
                _, _words = _video_words(v)
                _preferred = bool(_words & PREFERRED_ANIMAL_WORDS.get(animal, set()))
                if v_id in used_video_ids:
                    used_candidates.append((v, vf, q, _preferred))
                else:
                    unused_candidates.append((v, vf, q, _preferred))
            # 未使用候補が十分集まったら探索を打ち切る
            if len(unused_candidates) >= 10:
                break
        if len(unused_candidates) >= 10:
            break

    # 優先順位: 未使用の子犬・子猫 > 未使用の大人 > 既使用の子犬・子猫 > 既使用の大人。
    # 背景映像の重複を避けるため、既使用の子犬・子猫より未使用の大人を優先する
    # （2026-12-26 ユーザー指摘：動画が重複した）。
    # 無関係動画への妥協はしない。
    pool = ([c for c in unused_candidates if c[3]] or unused_candidates
            or [c for c in used_candidates if c[3]] or used_candidates)
    if not pool:
        print(f"[PEXELS ERROR] No suitable {animal} video found "
              f"(required word + no NG words + portrait + >=15s). "
              f"Aborting without substitute video; this post is skipped.", file=sys.stderr)
        sys.exit(1)

    selected_video, chosen_file, matched_query, is_preferred = random.choice(pool)
    download_url = chosen_file.get('link')
    video_id = selected_video.get('id')
    video_url = selected_video.get('url')
    dur = selected_video.get('duration')
    w, h = chosen_file.get('width'), chosen_file.get('height')

    print(f"[PEXELS SUCCESS] Animal: {animal} (puppy/kitten preferred: {is_preferred}), Query: '{matched_query}'")
    print(f"[PEXELS SUCCESS] Video ID: {video_id}, Duration: {dur}s, Resolution: {w}x{h}")
    print(f"[PEXELS SUCCESS] Video URL: {video_url}")
    print(f"Downloading {animal} video from Pexels API...")

    res = requests.get(download_url, stream=True, timeout=30)
    res.raise_for_status()

    os.makedirs(os.path.dirname(output_file_path), exist_ok=True)
    with open(output_file_path, 'wb') as f:
        for chunk in res.iter_content(chunk_size=8192):
            if chunk:
                f.write(chunk)

    file_size = os.path.getsize(output_file_path)
    print(f"Download complete: {os.path.abspath(output_file_path)} ({file_size:,} bytes)")
    save_used_video_id(video_id)

def main():
    theme = get_target_theme_and_sync()
    animal = theme.get('animal', '')
    output_file_path = os.path.join(OUTPUT_DIR, 'pexels_test.mp4')
    fetch_animal_background_video(output_file_path, animal)

if __name__ == '__main__':
    main()
