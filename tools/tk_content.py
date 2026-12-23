# 宅建RPGの中身（町・ステージ・魔物・問題）を、町ごとのファイル tools/tt_*.py から集める。
# 町ファイルは下の関数（TOWN / STAGE / ENEMY / m5 / sit / ident / mock / AIKO）だけを呼ぶ。
import os, glob, json
H = os.path.dirname(os.path.abspath(__file__))
DV = '2026.12.06'
TOWNS, STAGES, ENEMIES, Q, AIKO_L = {}, {}, {}, [], []
ORDER = ['K1', 'K2', 'K3', 'K4', 'K5', 'K6', 'K7', 'G1', 'G2', 'G3', 'G4', 'G5', 'G6', 'G7', 'H1', 'H2', 'H3', 'Z1', 'Z2']
SUBJ = dict(K='権利関係', G='宅建業法', H='法令上の制限', Z='税・その他', V='導入')
EG = lambda lid: 'https://laws.e-gov.go.jp/law/' + lid
SRC = {
    'MINPO': ('民法（e-Gov法令検索）', EG('129AC0000000089')),
    'SHAKUCHI': ('借地借家法（e-Gov法令検索）', EG('403AC0000000090')),
    'KUBUN': ('建物の区分所有等に関する法律（e-Gov法令検索）', EG('337AC0000000069')),
    'TOKI': ('不動産登記法（e-Gov法令検索）', EG('416AC0000000123')),
    'GYOHO': ('宅地建物取引業法（e-Gov法令検索）', EG('327AC1000000176')),
    'GYOREI': ('宅地建物取引業法施行令（e-Gov法令検索）', EG('339CO0000000383')),
    'GYOKI': ('宅地建物取引業法施行規則（e-Gov法令検索）', EG('332M50004000012')),
    'HOSHU': ('宅地建物取引業者が宅地又は建物の売買等に関して受けることができる報酬の額（国土交通省告示）', 'https://www.mlit.go.jp/totikensangyo/const/sosei_const_tk3_000080.html'),
    'KAKUHO': ('特定住宅瑕疵担保責任の履行の確保等に関する法律（e-Gov法令検索）', EG('419AC0000000066')),
    'TOSHI': ('都市計画法（e-Gov法令検索）', EG('343AC0000000100')),
    'TOSHIREI': ('都市計画法施行令（e-Gov法令検索）', EG('344CO0000000158')),
    'KENCHIKU': ('建築基準法（e-Gov法令検索）', EG('325AC0000000201')),
    'KOKUDO': ('国土利用計画法（e-Gov法令検索）', EG('349AC1000000092')),
    'NOCHI': ('農地法（e-Gov法令検索）', EG('327AC0000000229')),
    'MORIDO': ('宅地造成及び特定盛土等規制法（e-Gov法令検索）', EG('336AC0000000191')),
    'KUKAKU': ('土地区画整理法（e-Gov法令検索）', EG('329AC0000000119')),
    'CHIHOZEI': ('地方税法（e-Gov法令検索）', EG('325AC0000000226')),
    'TOROKUZEI': ('登録免許税法・租税特別措置法（e-Gov法令検索）', EG('342AC0000000035')),
    'INSHI': ('印紙税法（e-Gov法令検索）', EG('342AC0000000023')),
    'SOZEI': ('租税特別措置法（e-Gov法令検索）', EG('332AC0000000026')),
    'KOJI': ('地価公示法（e-Gov法令検索）', EG('344AC0000000049')),
    'KANTEI': ('不動産鑑定評価基準（国土交通省）', 'https://www.mlit.go.jp/totikensangyo/totikensangyo_fr4_000215.html'),
    'KIKO': ('独立行政法人住宅金融支援機構法（e-Gov法令検索）', EG('417AC0000000082')),
    'KEIHYO': ('不当景品類及び不当表示防止法・不動産の表示に関する公正競争規約', EG('337AC0000000134')),
    'TOCHI': ('宅建試験 出題分野：土地・建物（一般知識）', 'https://www.retio.or.jp/exam/'),
    'EXAM': ('宅地建物取引士資格試験の案内（不動産適正取引推進機構）', 'https://www.retio.or.jp/exam/'),
}
_cur = {'town': None}

def TOWN(tid, name, city, region, arrive, npcs, speaker, boss_after, intro=None):
    """tid: 'K1' など。name: 営業所の名前。city: 都市名。region: 地方名。arrive: 着いたときの文（リスト）。
    npcs: [dict(look='villager'|'villager2'|'child', talk=[...])] を3人。speaker: その町で教える人の名前。
    boss_after: ボスを倒したあとの文（リスト。文字列か [話す人, せりふ]）。"""
    _cur['town'] = tid
    TOWNS[tid] = dict(id=tid, name=name, city=city, region=region, arrive=arrive, npcs=npcs, speaker=speaker, boss_after=boss_after, intro=intro or [])

def STAGE(sid, name, enemy, lesson, core=None, clue=None, boss=False, skill=None):
    """sid: 'K1-1'〜'K1-4'、ボスは 'K1-boss'。lesson: 教える文（[話す人, せりふ] のリスト。大事な数字・語は《》で囲む）。
    core: 2回目以降に読む短いまとめ。clue: (名前, 文) の手がかり。"""
    STAGES[sid] = dict(name=name, enemy=enemy, lesson=lesson, core=core or lesson[-3:], clue=dict(name=clue[0], text=clue[1]) if clue else None, boss=boss, skill=skill)

def ENEMY(eid, name, weak, look, boss=False, tags=None, art=None):
    """eid: ローマ字の短いid。name: カタカナの魔物名（名前で中身がわかる）。weak: 弱点の分野（短く）。
    look: 見た目の説明。tags: 体に書く大きなキーワード・数字（1〜3個、各6文字以内）。
    art: 絵の指定 dict(b=形, c='#色', m=表情, p=[小物])。
      形 b：truck（トラック）doc（書類）clock（時計）sign（丸い標識）cone（三角コーン）tire（タイヤ）bottle（びん）box（荷物の箱）
            ghost（おばけ）blob（まるい生き物）stamp（はんこ）phone（電話・タブレット）car（乗用車）
      表情 m：smile / smug（にやり）/ o（おどろき）。小物 p：crown（王冠・ボス）zzz（眠い）sweat（あせ）x（大きな×）smoke（けむり）horn（つの）"""
    ENEMIES[eid] = dict(name=name, weak=weak, look=look, boss=boss, tags=tags or [], area=_cur['town'], art=art or dict(b='blob'))

def _q(id, kid, topic, stage, kind, question, choices, answer, expl, cexp, hint='', src='MINPO', ref='', enemy=None, pool='practice', town=None, subject=None):
    town = town or _cur['town']
    assert 0 <= answer < len(choices) and len(cexp) == len(choices), id
    assert id not in {x['id'] for x in Q}, id
    t, u = SRC[src]
    Q.append(dict(id=id, pool=pool, kind=kind, enemy=enemy, mock_set=None, subject=subject or SUBJ[town[0]], topic=topic,
        knowledge_id=kid, town=town, stage=stage, difficulty=1, question=question, choices=choices, answer=answer, shuffle='all',
        hint=hint, weakness_tag=None, explanation=expl, choice_explanations=cexp, source_title=t, source_url=u, legal_reference=ref or t,
        checked_date='2026-12-05', effective_from=None, drafted_by='Claude', checked_by=None, approved_by=None, review_status='draft', data_version=DV))

def m5(id, kid, topic, stage, question, choices, ans, expl, cexp, hint='', src='MINPO', ref=''):
    """4択の本番形式の問題（choices は4つ）。stage: 1〜4（ボスで出す問題は 4 まででよい）。"""
    _q(id, kid, topic, stage, 'mcq5', question, choices, ans, expl, cexp, hint, src, ref)

def sit(id, kid, topic, stage, enemy, text, ch, ans, expl, ce, src='MINPO', ref=''):
    """戦闘の場面問題（3択）。enemy はその場面の魔物のid。"""
    _q(id, kid, topic, stage, 'situation', text, ch, ans, expl, ce, '', src, ref, enemy=enemy)

def ident(enemy, stage, kid, text, ch, ans, expl, ce, src='MINPO', ref=''):
    """魔物の正体を見抜く問題（3択）。"""
    _q('ID-' + enemy, kid, 'identify', stage, 'situation', text, ch, ans, expl, ce, '', src, ref, enemy=enemy)

def mock(id, kid, question, choices, ans, expl, cexp, src='MINPO', ref='', town=None):
    """模試専用の4択（冒険では出ない）。"""
    _q(id, kid, 'mock', 0, 'mcq5', question, choices, ans, expl, cexp, '', src, ref, pool='mock', town=town)

def AIKO(topic, word, ans):
    """合言葉（ひっかけの読み方）：topic はその町の問題の topic、word は問題に出る言葉、ans は見分け方（1〜2文）。町あたり4〜5個。"""
    AIKO_L.append(dict(id='AK%s%02d' % (_cur['town'], len([a for a in AIKO_L if a['town'] == _cur['town']]) + 1), town=_cur['town'], topic=topic, word=word, ans=ans))

def load():
    for p in sorted(glob.glob(os.path.join(H, 'tt_*.py'))):
        exec(open(p).read(), globals())
    TOPIC = {}
    for x in Q:
        if x['pool'] == 'practice' and x['topic'] != 'identify': TOPIC.setdefault(x['knowledge_id'], x['topic'])
    for x in Q:
        if x['pool'] == 'mock': x['topic'] = TOPIC.get(x['knowledge_id'], x['subject'])
    return TOWNS, STAGES, ENEMIES, Q

if __name__ == '__main__':
    load()
    from collections import Counter
    print(len(TOWNS), 'towns', len(STAGES), 'stages', len(ENEMIES), 'enemies', len(Q), 'questions', Counter((x['town'], x['pool']) for x in Q))
