import os
import json
import random

STATE_FILE_PATH = os.path.join(os.path.dirname(__file__), 'state', 'theme_state.json')
TEST_STATE_FILE_PATH = os.path.join(os.path.dirname(__file__), 'state', 'test_theme_state.json')

CTA_VARIATIONS = [
    "詳しくはプロフィールへ。",
    "気になる方はプロフィールをご覧ください。",
    "詳しくはプロフィールからご確認ください。",
    "西田医院の取り組みはプロフィールから。"
]

THEMES = [
    {
        "theme_id": "puppy_kitten_01",
        "category": "子犬・子猫と学ぶ健康習慣",
        "animal": "kitten",
        "title": "朝起きて、まず伸びをしていますか #Shorts",
        "variations": [
            {
                "pattern_id": "PATTERN_PUPPY_KITTEN",
                "hook_type": "SCENE",
                "structure_type": "HOOK → EXPLANATION → CTA",
                "angle": "子猫の背景で健康習慣を伝える",
                "animal": "kitten",
                "title": "朝起きて、まず伸びをしていますか #Shorts",
                "narration_template": "猫は起きたらまず体を伸ばします。私たちも朝、ゆっくり伸びをするだけで、固まった体がほぐれやすくなります。{cta}",
                "bg_query": "cute kitten playing",
                "bg_queries": [
                    "cute kitten playing",
                    "little kitten playing",
                    "kitten playing home",
                    "baby kitten cute"
                ]
            }
        ]
    },
    {
        "theme_id": "puppy_kitten_02",
        "category": "子犬・子猫と学ぶ健康習慣",
        "animal": "puppy",
        "title": "階段で息切れするようになったら #Shorts",
        "variations": [
            {
                "pattern_id": "PATTERN_PUPPY_KITTEN",
                "hook_type": "SCENE",
                "structure_type": "HOOK → EXPLANATION → CTA",
                "angle": "子犬の背景で健康習慣を伝える",
                "animal": "puppy",
                "title": "階段で息切れするようになったら #Shorts",
                "narration_template": "犬は階段も元気に駆け上がります。最近息切れが増えたら、体力のサインかもしれません。無理のない運動から始めましょう。{cta}",
                "bg_query": "cute puppy playing",
                "bg_queries": [
                    "cute puppy playing",
                    "little puppy running",
                    "puppy playing grass",
                    "baby puppy cute"
                ]
            }
        ]
    },
    {
        "theme_id": "puppy_kitten_03",
        "category": "子犬・子猫と学ぶ健康習慣",
        "animal": "puppy",
        "title": "退院後の体力づくり、何から始める #Shorts",
        "variations": [
            {
                "pattern_id": "PATTERN_PUPPY_KITTEN",
                "hook_type": "SCENE",
                "structure_type": "HOOK → EXPLANATION → CTA",
                "angle": "子犬の背景で健康習慣を伝える",
                "animal": "puppy",
                "title": "退院後の体力づくり、何から始める #Shorts",
                "narration_template": "退院したあと、体力が戻らないと不安ですよね。西田医院の通所リハビリでは、専門職と一緒に少しずつ体力を取り戻します。{cta}",
                "bg_query": "cute puppy playing",
                "bg_queries": [
                    "cute puppy playing",
                    "little puppy running",
                    "puppy playing grass",
                    "baby puppy cute"
                ]
            }
        ]
    },
    {
        "theme_id": "puppy_kitten_04",
        "category": "子犬・子猫と学ぶ健康習慣",
        "animal": "kitten",
        "title": "膝が痛くて買い物がおっくうな日 #Shorts",
        "variations": [
            {
                "pattern_id": "PATTERN_PUPPY_KITTEN",
                "hook_type": "SCENE",
                "structure_type": "HOOK → EXPLANATION → CTA",
                "angle": "子猫の背景で健康習慣を伝える",
                "animal": "kitten",
                "title": "膝が痛くて買い物がおっくうな日 #Shorts",
                "narration_template": "猫は軽やかに跳びますが、膝の痛みは日常を重くします。痛む場所だけでなく、歩き方や筋力まで見直すリハビリがあります。{cta}",
                "bg_query": "cute kitten playing",
                "bg_queries": [
                    "cute kitten playing",
                    "little kitten playing",
                    "kitten playing home",
                    "baby kitten cute"
                ]
            }
        ]
    },
    {
        "theme_id": "puppy_kitten_05",
        "category": "子犬・子猫と学ぶ健康習慣",
        "animal": "puppy",
        "title": "腰をかばって歩いていませんか #Shorts",
        "variations": [
            {
                "pattern_id": "PATTERN_PUPPY_KITTEN",
                "hook_type": "SCENE",
                "structure_type": "HOOK → EXPLANATION → CTA",
                "angle": "子犬の背景で健康習慣を伝える",
                "animal": "puppy",
                "title": "腰をかばって歩いていませんか #Shorts",
                "narration_template": "腰をかばう歩き方は、別の場所にも負担をかけます。姿勢と体の使い方を見直すことが、腰痛と向き合う第一歩です。{cta}",
                "bg_query": "cute puppy playing",
                "bg_queries": [
                    "cute puppy playing",
                    "little puppy running",
                    "puppy playing grass",
                    "baby puppy cute"
                ]
            }
        ]
    },
    {
        "theme_id": "puppy_kitten_06",
        "category": "子犬・子猫と学ぶ健康習慣",
        "animal": "kitten",
        "title": "子どもの発熱、夜中に不安なとき #Shorts",
        "variations": [
            {
                "pattern_id": "PATTERN_PUPPY_KITTEN",
                "hook_type": "SCENE",
                "structure_type": "HOOK → EXPLANATION → CTA",
                "angle": "子猫の背景で健康習慣を伝える",
                "animal": "kitten",
                "title": "子どもの発熱、夜中に不安なとき #Shorts",
                "narration_template": "子どもが熱を出すと、夜中でも心配になりますよね。西田医院は小児科もあります。気になる症状は、まずご相談ください。{cta}",
                "bg_query": "cute kitten playing",
                "bg_queries": [
                    "cute kitten playing",
                    "little kitten playing",
                    "kitten playing home",
                    "baby kitten cute"
                ]
            }
        ]
    },
    {
        "theme_id": "puppy_kitten_07",
        "category": "子犬・子猫と学ぶ健康習慣",
        "animal": "puppy",
        "title": "何科に行くか迷ったら #Shorts",
        "variations": [
            {
                "pattern_id": "PATTERN_PUPPY_KITTEN",
                "hook_type": "SCENE",
                "structure_type": "HOOK → EXPLANATION → CTA",
                "angle": "子犬の背景で健康習慣を伝える",
                "animal": "puppy",
                "title": "何科に行くか迷ったら #Shorts",
                "narration_template": "どこが悪いのか分からない、そんなときこそ、まず相談できる場所を。内科・小児科・整形外科のある西田医院へどうぞ。{cta}",
                "bg_query": "cute puppy playing",
                "bg_queries": [
                    "cute puppy playing",
                    "little puppy running",
                    "puppy playing grass",
                    "baby puppy cute"
                ]
            }
        ]
    },
    {
        "theme_id": "puppy_kitten_08",
        "category": "子犬・子猫と学ぶ健康習慣",
        "animal": "kitten",
        "title": "血圧の薬、つい飲み忘れてしまう #Shorts",
        "variations": [
            {
                "pattern_id": "PATTERN_PUPPY_KITTEN",
                "hook_type": "SCENE",
                "structure_type": "HOOK → EXPLANATION → CTA",
                "angle": "子猫の背景で健康習慣を伝える",
                "animal": "kitten",
                "title": "血圧の薬、つい飲み忘れてしまう #Shorts",
                "narration_template": "猫は決まった時間にごはんをねだります。お薬も時間を決めて習慣に。飲み忘れが続くときは、主治医に相談してみてください。{cta}",
                "bg_query": "cute kitten playing",
                "bg_queries": [
                    "cute kitten playing",
                    "little kitten playing",
                    "kitten playing home",
                    "baby kitten cute"
                ]
            }
        ]
    },
    {
        "theme_id": "puppy_kitten_09",
        "category": "子犬・子猫と学ぶ健康習慣",
        "animal": "puppy",
        "title": "ふらつきが増えたら転倒予防を #Shorts",
        "variations": [
            {
                "pattern_id": "PATTERN_PUPPY_KITTEN",
                "hook_type": "SCENE",
                "structure_type": "HOOK → EXPLANATION → CTA",
                "angle": "子犬の背景で健康習慣を伝える",
                "animal": "puppy",
                "title": "ふらつきが増えたら転倒予防を #Shorts",
                "narration_template": "犬は元気に走り回りますが、私たちは転ぶと大けがにつながります。足腰の筋力とバランスを、日々の運動で守りましょう。{cta}",
                "bg_query": "cute puppy playing",
                "bg_queries": [
                    "cute puppy playing",
                    "little puppy running",
                    "puppy playing grass",
                    "baby puppy cute"
                ]
            }
        ]
    },
    {
        "theme_id": "puppy_kitten_10",
        "category": "子犬・子猫と学ぶ健康習慣",
        "animal": "kitten",
        "title": "歩く速度が遅くなった気がしたら #Shorts",
        "variations": [
            {
                "pattern_id": "PATTERN_PUPPY_KITTEN",
                "hook_type": "SCENE",
                "structure_type": "HOOK → EXPLANATION → CTA",
                "angle": "子猫の背景で健康習慣を伝える",
                "animal": "kitten",
                "title": "歩く速度が遅くなった気がしたら #Shorts",
                "narration_template": "横断歩道を渡りきるのが大変になっていませんか。歩く速さは体力の目安です。無理のない運動で、歩き続けられる足腰を。{cta}",
                "bg_query": "cute kitten playing",
                "bg_queries": [
                    "cute kitten playing",
                    "little kitten playing",
                    "kitten playing home",
                    "baby kitten cute"
                ]
            }
        ]
    },
    {
        "theme_id": "puppy_kitten_11",
        "category": "子犬・子猫と学ぶ健康習慣",
        "animal": "puppy",
        "title": "産前産後の腰の痛み、我慢していませんか #Shorts",
        "variations": [
            {
                "pattern_id": "PATTERN_PUPPY_KITTEN",
                "hook_type": "SCENE",
                "structure_type": "HOOK → EXPLANATION → CTA",
                "angle": "子犬の背景で健康習慣を伝える",
                "animal": "puppy",
                "title": "産前産後の腰の痛み、我慢していませんか #Shorts",
                "narration_template": "赤ちゃんのお世話で腰がつらい時期ですよね。西田医院の外来リハビリは、産前産後の体の不調にも対応しています。{cta}",
                "bg_query": "cute puppy playing",
                "bg_queries": [
                    "cute puppy playing",
                    "little puppy running",
                    "puppy playing grass",
                    "baby puppy cute"
                ]
            }
        ]
    },
    {
        "theme_id": "puppy_kitten_12",
        "category": "子犬・子猫と学ぶ健康習慣",
        "animal": "kitten",
        "title": "交通事故のあとの首の痛み #Shorts",
        "variations": [
            {
                "pattern_id": "PATTERN_PUPPY_KITTEN",
                "hook_type": "SCENE",
                "structure_type": "HOOK → EXPLANATION → CTA",
                "angle": "子猫の背景で健康習慣を伝える",
                "animal": "kitten",
                "title": "交通事故のあとの首の痛み #Shorts",
                "narration_template": "事故のあと、首や肩の痛みが残ることがあります。自賠責保険でのリハビリも可能です。早めにご相談ください。{cta}",
                "bg_query": "cute kitten playing",
                "bg_queries": [
                    "cute kitten playing",
                    "little kitten playing",
                    "kitten playing home",
                    "baby kitten cute"
                ]
            }
        ]
    },
    {
        "theme_id": "puppy_kitten_13",
        "category": "子犬・子猫と学ぶ健康習慣",
        "animal": "puppy",
        "title": "肩が上がらなくなってきたら #Shorts",
        "variations": [
            {
                "pattern_id": "PATTERN_PUPPY_KITTEN",
                "hook_type": "SCENE",
                "structure_type": "HOOK → EXPLANATION → CTA",
                "angle": "子犬の背景で健康習慣を伝える",
                "animal": "puppy",
                "title": "肩が上がらなくなってきたら #Shorts",
                "narration_template": "洗濯物を干すのがつらい、そんな肩の悩みはありませんか。関節の動きと筋肉の使い方を整えるリハビリで、日常を取り戻しましょう。{cta}",
                "bg_query": "cute puppy playing",
                "bg_queries": [
                    "cute puppy playing",
                    "little puppy running",
                    "puppy playing grass",
                    "baby puppy cute"
                ]
            }
        ]
    },
    {
        "theme_id": "puppy_kitten_14",
        "category": "子犬・子猫と学ぶ健康習慣",
        "animal": "kitten",
        "title": "家での運動、なかなか続かない #Shorts",
        "variations": [
            {
                "pattern_id": "PATTERN_PUPPY_KITTEN",
                "hook_type": "SCENE",
                "structure_type": "HOOK → EXPLANATION → CTA",
                "angle": "子猫の背景で健康習慣を伝える",
                "animal": "kitten",
                "title": "家での運動、なかなか続かない #Shorts",
                "narration_template": "一人だと運動は続きにくいものです。通所リハビリなら、専門職と仲間と一緒に、楽しみながら運動習慣がつくれます。{cta}",
                "bg_query": "cute kitten playing",
                "bg_queries": [
                    "cute kitten playing",
                    "little kitten playing",
                    "kitten playing home",
                    "baby kitten cute"
                ]
            }
        ]
    },
    {
        "theme_id": "puppy_kitten_15",
        "category": "子犬・子猫と学ぶ健康習慣",
        "animal": "puppy",
        "title": "デイサービスって、何をするところ #Shorts",
        "variations": [
            {
                "pattern_id": "PATTERN_PUPPY_KITTEN",
                "hook_type": "SCENE",
                "structure_type": "HOOK → EXPLANATION → CTA",
                "angle": "子犬の背景で健康習慣を伝える",
                "animal": "puppy",
                "title": "デイサービスって、何をするところ #Shorts",
                "narration_template": "通所介護は、体を動かして、笑って、元気をもらう場所です。日々の生活を元気にする時間を、湧水館で過ごしませんか。{cta}",
                "bg_query": "cute puppy playing",
                "bg_queries": [
                    "cute puppy playing",
                    "little puppy running",
                    "puppy playing grass",
                    "baby puppy cute"
                ]
            }
        ]
    },
    {
        "theme_id": "puppy_kitten_16",
        "category": "子犬・子猫と学ぶ健康習慣",
        "animal": "kitten",
        "title": "家族の介護、休む時間が取れない #Shorts",
        "variations": [
            {
                "pattern_id": "PATTERN_PUPPY_KITTEN",
                "hook_type": "SCENE",
                "structure_type": "HOOK → EXPLANATION → CTA",
                "angle": "子猫の背景で健康習慣を伝える",
                "animal": "kitten",
                "title": "家族の介護、休む時間が取れない #Shorts",
                "narration_template": "介護する家族にも、休む時間が必要です。小規模多機能なら、通い・泊まり・訪問をひとつの窓口で柔軟に使えます。{cta}",
                "bg_query": "cute kitten playing",
                "bg_queries": [
                    "cute kitten playing",
                    "little kitten playing",
                    "kitten playing home",
                    "baby kitten cute"
                ]
            }
        ]
    },
    {
        "theme_id": "puppy_kitten_17",
        "category": "子犬・子猫と学ぶ健康習慣",
        "animal": "puppy",
        "title": "退院後、家での生活が心配なとき #Shorts",
        "variations": [
            {
                "pattern_id": "PATTERN_PUPPY_KITTEN",
                "hook_type": "SCENE",
                "structure_type": "HOOK → EXPLANATION → CTA",
                "angle": "子犬の背景で健康習慣を伝える",
                "animal": "puppy",
                "title": "退院後、家での生活が心配なとき #Shorts",
                "narration_template": "退院したあとの暮らし、誰に相談すればいいか迷いますよね。居宅介護支援の専門職が、介護の計画づくりをお手伝いします。{cta}",
                "bg_query": "cute puppy playing",
                "bg_queries": [
                    "cute puppy playing",
                    "little puppy running",
                    "puppy playing grass",
                    "baby puppy cute"
                ]
            }
        ]
    },
    {
        "theme_id": "puppy_kitten_18",
        "category": "子犬・子猫と学ぶ健康習慣",
        "animal": "kitten",
        "title": "土曜の午後も診療が始まります #Shorts",
        "variations": [
            {
                "pattern_id": "PATTERN_PUPPY_KITTEN",
                "hook_type": "SCENE",
                "structure_type": "HOOK → EXPLANATION → CTA",
                "angle": "子猫の背景で健康習慣を伝える",
                "animal": "kitten",
                "title": "土曜の午後も診療が始まります #Shorts",
                "narration_template": "お知らせです。2027年1月9日から、西田医院は土曜の午後も診療します。平日は忙しい方も、どうぞご利用ください。{cta}",
                "bg_query": "cute kitten playing",
                "bg_queries": [
                    "cute kitten playing",
                    "little kitten playing",
                    "kitten playing home",
                    "baby kitten cute"
                ]
            }
        ]
    },
    {
        "theme_id": "puppy_kitten_19",
        "category": "子犬・子猫と学ぶ健康習慣",
        "animal": "puppy",
        "title": "寒い朝、布団から出るのがつらい #Shorts",
        "variations": [
            {
                "pattern_id": "PATTERN_PUPPY_KITTEN",
                "hook_type": "SCENE",
                "structure_type": "HOOK → EXPLANATION → CTA",
                "angle": "子犬の背景で健康習慣を伝える",
                "animal": "puppy",
                "title": "寒い朝、布団から出るのがつらい #Shorts",
                "narration_template": "寒い朝は体が固まっています。起き上がる前に、手足をゆっくり動かしてから。急に起き上がるより、体にやさしい習慣です。{cta}",
                "bg_query": "cute puppy playing",
                "bg_queries": [
                    "cute puppy playing",
                    "little puppy running",
                    "puppy playing grass",
                    "baby puppy cute"
                ]
            }
        ]
    },
    {
        "theme_id": "puppy_kitten_20",
        "category": "子犬・子猫と学ぶ健康習慣",
        "animal": "kitten",
        "title": "猫背になっていませんか #Shorts",
        "variations": [
            {
                "pattern_id": "PATTERN_PUPPY_KITTEN",
                "hook_type": "SCENE",
                "structure_type": "HOOK → EXPLANATION → CTA",
                "angle": "子猫の背景で健康習慣を伝える",
                "animal": "kitten",
                "title": "猫背になっていませんか #Shorts",
                "narration_template": "猫の背中はしなやかです。丸まった姿勢は、肩こりや腰痛のもと。姿勢と歩き方の見直しを、リハビリでお手伝いします。{cta}",
                "bg_query": "cute kitten playing",
                "bg_queries": [
                    "cute kitten playing",
                    "little kitten playing",
                    "kitten playing home",
                    "baby kitten cute"
                ]
            }
        ]
    },
    {
        "theme_id": "puppy_kitten_21",
        "category": "子犬・子猫と学ぶ健康習慣",
        "animal": "puppy",
        "title": "ペットボトルのふたが開けにくい #Shorts",
        "variations": [
            {
                "pattern_id": "PATTERN_PUPPY_KITTEN",
                "hook_type": "SCENE",
                "structure_type": "HOOK → EXPLANATION → CTA",
                "angle": "子犬の背景で健康習慣を伝える",
                "animal": "puppy",
                "title": "ペットボトルのふたが開けにくい #Shorts",
                "narration_template": "握る力が弱くなると、日常の小さなことが大変になります。握る運動は、全身の筋力を保つ第一歩にもなります。{cta}",
                "bg_query": "cute puppy playing",
                "bg_queries": [
                    "cute puppy playing",
                    "little puppy running",
                    "puppy playing grass",
                    "baby puppy cute"
                ]
            }
        ]
    },
    {
        "theme_id": "puppy_kitten_22",
        "category": "子犬・子猫と学ぶ健康習慣",
        "animal": "kitten",
        "title": "もの忘れが増えた気がしたら #Shorts",
        "variations": [
            {
                "pattern_id": "PATTERN_PUPPY_KITTEN",
                "hook_type": "SCENE",
                "structure_type": "HOOK → EXPLANATION → CTA",
                "angle": "子猫の背景で健康習慣を伝える",
                "animal": "kitten",
                "title": "もの忘れが増えた気がしたら #Shorts",
                "narration_template": "年齢のせいと片付けず、体を動かしながら頭も使う習慣を。湧水館リハビットセンターでは、脳トレと運動を組み合わせています。{cta}",
                "bg_query": "cute kitten playing",
                "bg_queries": [
                    "cute kitten playing",
                    "little kitten playing",
                    "kitten playing home",
                    "baby kitten cute"
                ]
            }
        ]
    },
    {
        "theme_id": "puppy_kitten_23",
        "category": "子犬・子猫と学ぶ健康習慣",
        "animal": "puppy",
        "title": "冬の乾燥、咳が長引くとき #Shorts",
        "variations": [
            {
                "pattern_id": "PATTERN_PUPPY_KITTEN",
                "hook_type": "SCENE",
                "structure_type": "HOOK → EXPLANATION → CTA",
                "angle": "子犬の背景で健康習慣を伝える",
                "animal": "puppy",
                "title": "冬の乾燥、咳が長引くとき #Shorts",
                "narration_template": "乾燥する季節は、のどや咳の不調が増えます。長引く咳は、我慢せずに受診を。内科でしっかり診察します。{cta}",
                "bg_query": "cute puppy playing",
                "bg_queries": [
                    "cute puppy playing",
                    "little puppy running",
                    "puppy playing grass",
                    "baby puppy cute"
                ]
            }
        ]
    },
    {
        "theme_id": "puppy_kitten_24",
        "category": "子犬・子猫と学ぶ健康習慣",
        "animal": "kitten",
        "title": "手洗いは、猫の毛づくろいのように #Shorts",
        "variations": [
            {
                "pattern_id": "PATTERN_PUPPY_KITTEN",
                "hook_type": "SCENE",
                "structure_type": "HOOK → EXPLANATION → CTA",
                "angle": "子猫の背景で健康習慣を伝える",
                "animal": "kitten",
                "title": "手洗いは、猫の毛づくろいのように #Shorts",
                "narration_template": "猫はこまめに毛づくろいをします。私たちも、帰宅後の手洗いをこまめに。感染症予防の基本は、毎日の小さな習慣です。{cta}",
                "bg_query": "cute kitten playing",
                "bg_queries": [
                    "cute kitten playing",
                    "little kitten playing",
                    "kitten playing home",
                    "baby kitten cute"
                ]
            }
        ]
    },
    {
        "theme_id": "puppy_kitten_25",
        "category": "子犬・子猫と学ぶ健康習慣",
        "animal": "puppy",
        "title": "子どもの咳が止まらない夜 #Shorts",
        "variations": [
            {
                "pattern_id": "PATTERN_PUPPY_KITTEN",
                "hook_type": "SCENE",
                "structure_type": "HOOK → EXPLANATION → CTA",
                "angle": "子犬の背景で健康習慣を伝える",
                "animal": "puppy",
                "title": "子どもの咳が止まらない夜 #Shorts",
                "narration_template": "夜中に子どもの咳が続くと、心配で眠れませんよね。症状が気になるときは、小児科のある西田医院へご相談ください。{cta}",
                "bg_query": "cute puppy playing",
                "bg_queries": [
                    "cute puppy playing",
                    "little puppy running",
                    "puppy playing grass",
                    "baby puppy cute"
                ]
            }
        ]
    },
    {
        "theme_id": "puppy_kitten_26",
        "category": "子犬・子猫と学ぶ健康習慣",
        "animal": "kitten",
        "title": "整骨院とリハビリ、何が違うの #Shorts",
        "variations": [
            {
                "pattern_id": "PATTERN_PUPPY_KITTEN",
                "hook_type": "SCENE",
                "structure_type": "HOOK → EXPLANATION → CTA",
                "angle": "子猫の背景で健康習慣を伝える",
                "animal": "kitten",
                "title": "整骨院とリハビリ、何が違うの #Shorts",
                "narration_template": "医師の診断のもと、専門職が体の動きを評価して行うのが医療のリハビリです。痛みの原因から見直したい方はご相談を。{cta}",
                "bg_query": "cute kitten playing",
                "bg_queries": [
                    "cute kitten playing",
                    "little kitten playing",
                    "kitten playing home",
                    "baby kitten cute"
                ]
            }
        ]
    },
    {
        "theme_id": "puppy_kitten_27",
        "category": "子犬・子猫と学ぶ健康習慣",
        "animal": "puppy",
        "title": "赤いロープで、痛くない運動 #Shorts",
        "variations": [
            {
                "pattern_id": "PATTERN_PUPPY_KITTEN",
                "hook_type": "SCENE",
                "structure_type": "HOOK → EXPLANATION → CTA",
                "angle": "子犬の背景で健康習慣を伝える",
                "animal": "puppy",
                "title": "赤いロープで、痛くない運動 #Shorts",
                "narration_template": "レッドコードは、赤いロープに体を預けて行う運動です。痛みのある方でも無理なく、体幹やバランスを鍛えられます。{cta}",
                "bg_query": "cute puppy playing",
                "bg_queries": [
                    "cute puppy playing",
                    "little puppy running",
                    "puppy playing grass",
                    "baby puppy cute"
                ]
            }
        ]
    },
    {
        "theme_id": "puppy_kitten_28",
        "category": "子犬・子猫と学ぶ健康習慣",
        "animal": "kitten",
        "title": "筋肉の滑りをよくする手技、ISR #Shorts",
        "variations": [
            {
                "pattern_id": "PATTERN_PUPPY_KITTEN",
                "hook_type": "SCENE",
                "structure_type": "HOOK → EXPLANATION → CTA",
                "angle": "子猫の背景で健康習慣を伝える",
                "animal": "kitten",
                "title": "筋肉の滑りをよくする手技、ISR #Shorts",
                "narration_template": "体の動かしにくさは、筋肉同士の滑りが悪くなることでも起こります。ISRという手技で、その滑りを整えていきます。{cta}",
                "bg_query": "cute kitten playing",
                "bg_queries": [
                    "cute kitten playing",
                    "little kitten playing",
                    "kitten playing home",
                    "baby kitten cute"
                ]
            }
        ]
    },
    {
        "theme_id": "puppy_kitten_29",
        "category": "子犬・子猫と学ぶ健康習慣",
        "animal": "puppy",
        "title": "木屋瀬で、駐車場15台の医院です #Shorts",
        "variations": [
            {
                "pattern_id": "PATTERN_PUPPY_KITTEN",
                "hook_type": "SCENE",
                "structure_type": "HOOK → EXPLANATION → CTA",
                "angle": "子犬の背景で健康習慣を伝える",
                "animal": "puppy",
                "title": "木屋瀬で、駐車場15台の医院です #Shorts",
                "narration_template": "西田医院は北九州市八幡西区木屋瀬にあります。無料駐車場は15台分。お車でも通いやすい場所です。{cta}",
                "bg_query": "cute puppy playing",
                "bg_queries": [
                    "cute puppy playing",
                    "little puppy running",
                    "puppy playing grass",
                    "baby puppy cute"
                ]
            }
        ]
    },
    {
        "theme_id": "puppy_kitten_30",
        "category": "子犬・子猫と学ぶ健康習慣",
        "animal": "kitten",
        "title": "医療と介護をつなぐ、湧水館です #Shorts",
        "variations": [
            {
                "pattern_id": "PATTERN_PUPPY_KITTEN",
                "hook_type": "SCENE",
                "structure_type": "HOOK → EXPLANATION → CTA",
                "angle": "子猫の背景で健康習慣を伝える",
                "animal": "kitten",
                "title": "医療と介護をつなぐ、湧水館です #Shorts",
                "narration_template": "治療の先にある、笑顔の暮らしを支えたい。西田医院と湧水館は、医療と介護をひとつにつないで、あなたらしい毎日を守ります。{cta}",
                "bg_query": "cute kitten playing",
                "bg_queries": [
                    "cute kitten playing",
                    "little kitten playing",
                    "kitten playing home",
                    "baby kitten cute"
                ]
            }
        ]
    }
]

# カテゴリー巡回（Round-Robin）順への自動再編成
# 同じカテゴリーを連続させず、1つずつカテゴリーをローテーションさせる
def _interleave_themes_by_category(themes_list):
    categories = []
    by_cat = {}
    for t in themes_list:
        c = t.get('category', '')
        if c not in by_cat:
            categories.append(c)
            by_cat[c] = []
        by_cat[c].append(t)
    
    interleaved = []
    max_len = max(len(v) for v in by_cat.values()) if by_cat else 0
    for i in range(max_len):
        for c in categories:
            if i < len(by_cat[c]):
                interleaved.append(by_cat[c][i])
    return interleaved

THEMES = _interleave_themes_by_category(THEMES)

# デフォルト設定の補完
for _t in THEMES:
    if "variations" in _t and len(_t["variations"]) > 0:
        _v0 = _t["variations"][0]
        if "narration" not in _t:
            _t["narration"] = _v0["narration_template"].format(cta=CTA_VARIATIONS[0])
        if "bg_query" not in _t:
            _t["bg_query"] = _v0["bg_query"]
        if "pattern_id" not in _t:
            _t["pattern_id"] = _v0.get("pattern_id", "PATTERN_SURPRISE")
        if "hook_type" not in _t:
            _t["hook_type"] = _v0.get("hook_type", "SURPRISE")
        if "structure_type" not in _t:
            _t["structure_type"] = _v0.get("structure_type", "HOOK → EXPLANATION → CTA")
        if "angle" not in _t:
            _t["angle"] = _v0.get("angle", "")

DEFAULT_THEME = THEMES[0]

def apply_variation_to_theme(theme, pattern_index=None, cta_index=None):
    """
    テーマ辞書に指定またはランダムなバリエーションとCTAを適用して返す
    """
    t_copy = dict(theme)
    variations = t_copy.get('variations', [])
    if not variations:
        return t_copy

    if pattern_index is not None and 0 <= pattern_index < len(variations):
        v = variations[pattern_index]
    else:
        v = random.choice(variations)

    if cta_index is not None and 0 <= cta_index < len(CTA_VARIATIONS):
        cta = CTA_VARIATIONS[cta_index]
    else:
        cta = random.choice(CTA_VARIATIONS)

    template = v.get('narration_template', v.get('narration', ''))
    if '{cta}' in template:
        t_copy['narration'] = template.format(cta=cta)
    else:
        t_copy['narration'] = template

    # 背景クエリの選定（字幕内容に最も合致する第一優先クエリを先頭とし、優先順位リストを保持）
    bg_candidates = v.get('bg_queries', [v.get('bg_query', 'medical consultation doctor clinic')])
    t_copy['bg_query'] = bg_candidates[0] if bg_candidates else v.get('bg_query', 'medical clinic')
    t_copy['bg_queries'] = bg_candidates

    t_copy['pattern_id'] = v.get('pattern_id', 'PATTERN_SURPRISE')
    t_copy['hook_type'] = v.get('hook_type', 'SURPRISE')
    t_copy['structure_type'] = v.get('structure_type', 'HOOK → EXPLANATION → CTA')
    t_copy['angle'] = v.get('angle', '')
    t_copy['cta'] = cta
    t_copy['animal'] = v.get('animal', theme.get('animal', ''))

    # タイトルのバリエーション個別化（既存のtitleとangle情報のみを利用）
    if 'title' in v:
        t_copy['title'] = v['title']
    else:
        orig_title = theme.get('title', '')
        base_title = orig_title.replace('#Shorts', '').strip()
        angle = v.get('angle', '').strip()
        sub = angle
        for suffix in ['という視点', 'の視点', 'という気づき', 'の気づき', 'という誤解の解消', 'の誤解の解消',
                       'へのアプローチ', 'の維持', 'のステップ', 'の答え', 'の解消', 'という安心', 'という仕組み', 'という事実と専門手技']:
            if sub.endswith(suffix):
                sub = sub[:-len(suffix)].strip()
                break
        if sub:
            custom_title = f"{base_title}｜{sub} #Shorts"
            t_copy['title'] = custom_title
        else:
            t_copy['title'] = orig_title

    return t_copy

def get_theme_by_id(theme_id, pattern_index=None, cta_index=None):
    for t in THEMES:
        if t["theme_id"] == theme_id:
            return apply_variation_to_theme(t, pattern_index, cta_index)
    return apply_variation_to_theme(DEFAULT_THEME, pattern_index, cta_index)

def get_all_themes():
    return [apply_variation_to_theme(t) for t in THEMES]

# ==============================================================================
# 本番運用用：子犬・子猫30シナリオ確定順次ローテーション選択エンジン (3本/日・10日1巡)
# ==============================================================================
def select_next_theme(state_file=STATE_FILE_PATH):
    env_theme_id = os.environ.get('THEME_ID', '').strip()
    if env_theme_id:
        for t in THEMES:
            if t['theme_id'] == env_theme_id:
                print(f"[THEME] Selected theme from environment THEME_ID: {env_theme_id}")
                theme_obj = apply_variation_to_theme(t, pattern_index=0)
                theme_obj['is_manual'] = True
                return theme_obj
        print(f"[THEME WARNING] THEME_ID '{env_theme_id}' not found in THEMES. Falling back to rotation.")

    total_themes = len(THEMES)  # 30（子犬・子猫台本）
    total_scenarios = sum(len(t.get('variations', [])) for t in THEMES)  # 30

    if not os.path.exists(state_file):
        selected = THEMES[0]
        theme_obj = apply_variation_to_theme(selected, pattern_index=0)
        theme_obj['scenario_index'] = 0
        theme_obj['theme_index'] = 0
        theme_obj['variation_index'] = 0
        return theme_obj

    try:
        with open(state_file, 'r', encoding='utf-8') as f:
            data = json.load(f)

        if 'last_scenario_index' in data:
            last_scenario_index = data.get('last_scenario_index', -1)
        else:
            # 既存state（last_theme_index: 0〜23）との後方互換性
            last_scenario_index = data.get('last_theme_index', data.get('last_index', -1))

        next_scenario_index = (last_scenario_index + 1) % total_scenarios
        # シナリオ番号をテーマ番号・バリエーション番号へ順に割り当てる
        _acc = 0
        next_theme_index = 0
        next_variation_index = 0
        for _i, _t in enumerate(THEMES):
            _n = len(_t.get('variations', []))
            if next_scenario_index < _acc + _n:
                next_theme_index = _i
                next_variation_index = next_scenario_index - _acc
                break
            _acc += _n

        selected = THEMES[next_theme_index]
        theme_obj = apply_variation_to_theme(selected, pattern_index=next_variation_index)
        theme_obj['scenario_index'] = next_scenario_index
        theme_obj['theme_index'] = next_theme_index
        theme_obj['variation_index'] = next_variation_index

        print(f"[PRODUCTION MODE] Puppy/Kitten Rotation: Scenario {next_scenario_index+1}/{total_scenarios} "
              f"(Theme {next_theme_index+1}/{total_themes} [{selected['theme_id']}], Variation {next_variation_index+1}/{len(selected.get('variations', []))})")
        return theme_obj
    except Exception as e:
        print(f"[THEME ERROR] Failed to read theme state: {e}. Falling back to initial scenario.")
        selected = THEMES[0]
        theme_obj = apply_variation_to_theme(selected, pattern_index=0)
        theme_obj['scenario_index'] = 0
        theme_obj['theme_index'] = 0
        theme_obj['variation_index'] = 0
        return theme_obj

def commit_theme_state(theme, state_file=STATE_FILE_PATH):
    # 手動指定時（THEME_ID）は自動ローテーションの進行ポインタを保護するためスキップ
    if theme.get('is_manual', False) or 'scenario_index' not in theme:
        print(f"[THEME STATE SKIP] Manual execution for theme_id={theme.get('theme_id')}. Skipping rotation state commit to preserve automatic puppy/kitten rotation.")
        return True

    scenario_index = theme.get('scenario_index', 0)
    theme_index = theme.get('theme_index', scenario_index % len(THEMES))
    variation_index = theme.get('variation_index', scenario_index // len(THEMES))
    theme_id = theme.get('theme_id')

    os.makedirs(os.path.dirname(state_file), exist_ok=True)
    state_data = {
        'last_scenario_index': scenario_index,
        'last_theme_index': theme_index,
        'last_index': theme_index,
        'variation_index': variation_index,
        'last_theme_id': theme_id,
        'category': theme.get('category', ''),
        'title': theme.get('title', ''),
        'pattern_id': theme.get('pattern_id', 'PATTERN_A'),
        'hook_type': theme.get('hook_type', 'SURPRISE'),
        'updated_at': os.environ.get('GITHUB_RUN_ID', 'local_run')
    }

    try:
        with open(state_file, 'w', encoding='utf-8') as f:
            json.dump(state_data, f, ensure_ascii=False, indent=2)
        print(f"[THEME STATE COMMITTED] Successfully updated state to scenario_index={scenario_index} (theme_index={theme_index}, variation={variation_index}, {theme_id})")
        return True
    except Exception as e:
        print(f"[THEME ERROR] Failed to write theme state: {e}")
        return False

# ==============================================================================
# テスト専用：多次元アンチリピート・シャッフルプール選択エンジン
# ==============================================================================
def select_random_test_theme(state_file=TEST_STATE_FILE_PATH):
    """
    全テーマをランダムシャッフルし、全テーマを使い切るまで重複なく1つずつ取り出す。
    さらに、直近の履歴から「同じHOOK TYPE」「同じSTRUCTURE」「同じBG QUERY」が連続しないように
    多次元アンチリピート制御を行ってバリエーションを選定する。
    """
    all_ids = [t['theme_id'] for t in THEMES]
    remaining_ids = []
    cycle = 1
    last_history = {}

    if os.path.exists(state_file):
        try:
            with open(state_file, 'r', encoding='utf-8') as f:
                state_data = json.load(f)
                remaining_ids = state_data.get('remaining_theme_ids', [])
                cycle = state_data.get('cycle_count', 1)
                last_history = state_data.get('last_history', {})
        except Exception:
            remaining_ids = []

    if not remaining_ids:
        remaining_ids = list(all_ids)
        random.shuffle(remaining_ids)
        if os.path.exists(state_file):
            cycle += 1

    selected_id = remaining_ids.pop(0)
    raw_theme = None
    for t in THEMES:
        if t['theme_id'] == selected_id:
            raw_theme = t
            break
    if raw_theme is None:
        raw_theme = DEFAULT_THEME

    # 多次元アンチリピートによるバリエーション選定
    variations = raw_theme.get('variations', [])
    last_hook = last_history.get('hook_type')
    last_structure = last_history.get('structure_type')
    last_bg_query = last_history.get('bg_query')
    last_cta = last_history.get('cta')

    # 直前と異なる hook_type, structure_type を優先探索
    candidate_indices = []
    for idx, v in enumerate(variations):
        score = 0
        if v.get('hook_type') != last_hook:
            score += 2
        if v.get('structure_type') != last_structure:
            score += 2
        if v.get('bg_query') != last_bg_query:
            score += 1
        candidate_indices.append((score, idx))

    candidate_indices.sort(key=lambda x: x[0], reverse=True)
    best_pattern_index = candidate_indices[0][1]

    # 直前と異なる CTA を選定
    available_ctas = [i for i, c in enumerate(CTA_VARIATIONS) if c != last_cta]
    best_cta_index = random.choice(available_ctas) if available_ctas else 0

    selected_theme = apply_variation_to_theme(raw_theme, best_pattern_index, best_cta_index)

    # 履歴と状態を保存
    os.makedirs(os.path.dirname(state_file), exist_ok=True)
    try:
        with open(state_file, 'w', encoding='utf-8') as f:
            json.dump({
                'cycle_count': cycle,
                'last_selected_id': selected_id,
                'last_history': {
                    'theme_id': selected_id,
                    'hook_type': selected_theme.get('hook_type'),
                    'structure_type': selected_theme.get('structure_type'),
                    'bg_query': selected_theme.get('bg_query'),
                    'cta': selected_theme.get('cta')
                },
                'remaining_theme_ids': remaining_ids,
                'remaining_count': len(remaining_ids),
                'total_themes': len(THEMES)
            }, f, ensure_ascii=False, indent=2)
    except Exception as e:
        print(f"[TEST THEME ERROR] Failed to save test theme state: {e}")

    print("[TEST MODE]")
    print(f"theme selection mode: SHUFFLE_POOL (Cycle {cycle})")
    print(f"theme_id: {selected_theme['theme_id']}")
    print(f"category: {selected_theme['category']}")
    print(f"title: {selected_theme['title']}")
    print(f"hook_type: {selected_theme.get('hook_type')}")
    print(f"structure: {selected_theme.get('structure_type')}")
    print(f"angle: {selected_theme.get('angle')}")
    print(f"bg_query: {selected_theme.get('bg_query')}")
    print(f"cta: {selected_theme.get('cta')}")
    print(f"remaining in pool: {len(remaining_ids)}/{len(THEMES)}")

    return selected_theme
