# 仲間（data/characters.json）、合言葉（data/aikotoba.json）、出題範囲表（data/syllabus.json）を作る
import json, os
import tk_content as C
H = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(H, '..', 'data')
TOWNS, STAGES, ENEMIES, Q = C.load()
CH = dict(
    members=dict(
        ritsu=dict(name='リツ', role='権利関係の案内役（若手の弁護士）', subject='権利関係', kuchiguse='まず、だれとだれの話かを図にしましょう。',
                   tips=['「善意」は知らない、「悪意」は知っている、という意味なんです。', '不動産の物権は、登記をしなければ第三者に対抗できません（民法177条）。', '民法の問題は、AとBとCの関係を図にして確かめましょう。']),
        mina=dict(name='ミナ', role='宅建業法の案内役（先輩の宅建士）', subject='宅建業法', kuchiguse='業法は、宅建業者が守る取引のルールですよ。',
                  tips=['「業者間の取引」では、8種制限は使わないんですよ。', '「知事」と「大臣」、「登録」と「免許」の入れかえに注意してね。', '期間の数字（2週間・30日・5年）はセットで覚えましょう。']),
        tsuchiya=dict(name='ツチヤ', role='法令上の制限の案内役（市役所の都市計画課）', subject='法令上の制限', kuchiguse='まず、どの区域かを確かめよう。',
                      tips=['「許可」か「届出」か、「事前」か「事後」かを区別しよう。', '面積の数字（1,000㎡・2,000㎡・5,000㎡）は区域とセットだよ。', '建ぺい率と容積率は、計算の手順を覚えよう。']),
        kaneda=dict(name='カネダ', role='税・その他の案内役（信用金庫の若手）', subject='税・その他', kuchiguse='数字は、うそをつかないっす。',
                    tips=['だれが、いつ、いくらにかかる税か。この3つで整理するっす。', '特例は「住宅」「床面積」「期間」の条件をセットで覚えるっす。']),
        roshi=dict(name='マモル', role='先生（ひだまり不動産の店主・元宅建士）', subject='', kuchiguse='家は、人のくらしそのものじゃ。',
                   tips=['問題は最後まで読みなさい。「誤っているもの」を選ぶ問題に気をつけるのじゃ。', '「必ず」「すべて」は、例外が1つでもあれば誤りじゃ。', '合格点は毎年変わる。過去10年は33〜38点じゃ。']),
    ),
    subjectMember={'権利関係': 'ritsu', '宅建業法': 'mina', '法令上の制限': 'tsuchiya', '税・その他': 'kaneda'},
    boss={},
)
json.dump(CH, open(os.path.join(D, 'characters.json'), 'w'), ensure_ascii=False, indent=1)

AK = dict(tips=[
    dict(id='AK001', town='V0', topic='*', word='「すべて」「必ず」「いかなる場合も」「決して」', ans='言い切る言葉がある選択肢は、例外が1つでもあれば誤りになる。'),
    dict(id='AK002', town='V0', topic='*', word='「誤っているものはどれか」', ans='問題の最後を必ず読む。正しいものを探すのか、誤っているものを探すのかで、答えが逆になる。'),
    dict(id='AK003', town='V0', topic='*', word='「正しいものはいくつあるか」（個数問題）', ans='宅建試験には、正しい（誤っている）ものの数を答える問題もある。1つずつ正誤を決めてから数える。'),
] + C.AIKO_L)
json.dump(AK, open(os.path.join(D, 'aikotoba.json'), 'w'), ensure_ascii=False, indent=1)

SY = dict(items=[])
n = {}
for t in C.ORDER:
    if t not in TOWNS: continue
    topics = {}
    for q in Q:
        if q['town'] == t and q['pool'] in ('practice', 'mock') and q['topic'] not in ('identify', '試験のしくみ'):
            topics.setdefault(q['topic'], set()).add(q['knowledge_id'])
    for tp, kids in topics.items():
        k = t[0]; n[k] = n.get(k, 0) + 1
        SY['items'].append(dict(id=f'{k}-{n[k]:02d}', subject=C.SUBJ[k], area=TOWNS[t]['name'], item=tp, kid_prefixes=sorted(kids)))
json.dump(SY, open(os.path.join(D, 'syllabus.json'), 'w'), ensure_ascii=False, indent=1)
print('chars ok', len(AK['tips']), 'tips', len(SY['items']), 'syllabus items')
