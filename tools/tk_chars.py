# 仲間（data/characters.json）、合言葉（data/aikotoba.json）、出題範囲表（data/syllabus.json）を作る
import json, os
import tk_content as C
H = os.path.dirname(os.path.abspath(__file__)); D = os.path.join(H, '..', 'data')
TOWNS, STAGES, ENEMIES, Q = C.load()
CH = dict(
    members=dict(
        mizuki=dict(name='ミズキ', role='法規の案内役（保健所の毒物劇物監視員）', subject='法規', kuchiguse='まず、だれが、何をする決まりかを確かめましょう。',
                    tips=['届出の期限は、取扱責任者を置いたときも変えたときも《30日以内》なんです（法第7条）。', '販売業の登録は《6年》ごと、製造業・輸入業は《5年》ごとに更新ですよ（法第4条）。']),
        kei=dict(name='ケイ', role='基礎化学の案内役（工業高校の化学の先生）', subject='基礎化学', kuchiguse='式にして考えてみよう。',
                 tips=['単位をそろえてから計算しよう。', '問題が「正しいもの」と「誤っているもの」のどちらを聞いているか、最後まで読もう。']),
        hatano=dict(name='ハタノ', role='農業用品目の案内役（農業協同組合の職員）', subject='性質・貯蔵', kuchiguse='畑の薬も、決まりどおりにあつかいましょう。',
                    tips=['農業用の硫酸タリウムや燐化亜鉛の劇物は、《あせにくい黒色》で着色しますよ（施行令第39条・施行規則第12条）。']),
        roku=dict(name='ロク', role='運搬と特定品目の案内役（タンクローリーの運転手）', subject='性質・貯蔵', kuchiguse='積む前に、表示と書面を確かめるっす。',
                  tips=['1回5,000kg以上を車で運ぶときは、標識・保護具2人分以上・書面がいるっす（施行令第40条の5）。', '標識は0.3メートル平方の板に、黒地に白で「毒」っす（施行規則第13条の5）。']),
        roshi=dict(name='ヤクモ', role='先生（みどり薬品の店主・元薬剤師）', subject='', kuchiguse='毒も薬も、あつかい方しだいじゃ。',
                   tips=['問題は最後まで読みなさい。「誤っているもの」を選ぶ問題もあるのじゃ。', '試験は都道府県ごとじゃ。受ける県の案内を、必ず自分で確かめなさい。']),
    ),
    subjectMember={'法規': 'mizuki', '基礎化学': 'kei', '性質・貯蔵': 'roku', '識別': 'kei'},
    boss={},
)
json.dump(CH, open(os.path.join(D, 'characters.json'), 'w'), ensure_ascii=False, indent=1)

AK = dict(tips=[
    dict(id='AK001', town='V0', topic='*', word='「すべて」「必ず」「いかなる場合も」', ans='言い切る言葉がある選択肢は、例外が1つでもあれば誤りになる。'),
    dict(id='AK002', town='V0', topic='*', word='「誤っているものはどれか」', ans='問題の最後を必ず読む。正しいものを探すのか、誤っているものを探すのかで、答えが逆になる。'),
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
