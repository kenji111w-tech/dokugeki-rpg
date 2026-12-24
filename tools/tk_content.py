# 毒物劇物RPGの中身（町・ステージ・魔物・問題）を、町ファイル tools/tt_*.py から集める。
# 町ファイルは下の関数（TOWN / STAGE / ENEMY / m5 / sit / ident / mock / AIKO）だけを呼ぶ。
import os, glob, json
H = os.path.dirname(os.path.abspath(__file__))
DV = '2026.12.23'
TOWNS, STAGES, ENEMIES, Q, AIKO_L = {}, {}, {}, [], []
ORDER = ['L1', 'L2', 'L3', 'L4', 'L5', 'C1', 'C2', 'T1', 'T2', 'N1', 'G1', 'G2']
# 町の頭文字→科目。T・N・G の町の「識別及び取扱方法」の問題は subject='識別' を付ける
SUBJ = dict(L='法規', C='基礎化学', T='性質・貯蔵', N='性質・貯蔵', G='性質・貯蔵', V='導入')
DB = lambda did: 'https://www.mhlw.go.jp/web/t_doc?dataId=' + did
SRC = {  # docs/FACTS.md の出典だけ
    'HO': ('毒物及び劇物取締法（厚生労働省 法令等データベース）', DB('81094000')),
    'REI': ('毒物及び劇物取締法施行令（厚生労働省 法令等データベース）', DB('81095000')),
    'KISOKU': ('毒物及び劇物取締法施行規則（厚生労働省 法令等データベース）', DB('81096000')),
    'HYOJI': ('毒物及び劇物取締法 参照条文：容器・被包への表示（厚生労働省）', 'https://www.mhlw.go.jp/content/11120000/001600672.pdf'),
    'KAISEI7': ('毒物及び劇物指定令等の一部改正について（令和7年10月29日 医薬発1029第1号）', 'https://www.pref.fukushima.lg.jp/uploaded/attachment/769583.pdf'),
    'TEIGI': ('毒物劇物の定義、検索、有害性情報（厚生労働省）', 'https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/kenkou_iryou/iyakuhin/dokugeki_database_00001.html'),
    'KISEI': ('毒物及び劇物取締法の規制の概要（厚生労働省）', 'https://www.mhlw.go.jp/stf/seisakunitsuite/bunya/kenkou_iryou/iyakuhin/dokugeki_kisei_00001.html'),
    'HAIKI1': ('毒物及び劇物の廃棄の方法に関する基準（昭和50年 薬発第1090号）', 'https://www.mhlw.go.jp/content/11120000/001567507.pdf'),
    'OKYU': ('毒物及び劇物の事故時における応急措置に関する基準（広島県）', 'https://www.pref.hiroshima.lg.jp/site/dokugeki/dokugekiokyusochi.html'),
    'BETTYO2': ('毒物及び劇物取締法施行令別表第二（名古屋市）', 'https://www.city.nagoya.jp/jigyou/eisei/1034658/1011624/1011626.html'),
    'UNSO': ('毒物劇物の運送（業務上取扱者）について（愛知県）', 'https://www.pref.aichi.jp/uploaded/attachment/629661.pdf'),
    'SHIKEN': ('毒物劇物取扱者試験の結果（宮城県）', 'https://www.pref.miyagi.jp/soshiki/yakumu/r7dokugekisikengoukakusya.html'),
    'SHIKEN2': ('毒物劇物取扱者試験の結果（福島県）', 'https://www.pref.fukushima.lg.jp/sec/21045f/r7dokugekikekka.html'),
    'MEXT': ('高等学校学習指導要領（平成30年告示）解説 理科編 理数編（文部科学省）', 'https://www.mext.go.jp/kaigisiryo/content/000235672.pdf'),
    'SI': ('SI モル（産業技術総合研究所 計量標準総合センター）', 'https://unit.aist.go.jp/nmij/public/report/si-brochure/pdf/6_SI_モル.pdf'),
    'NARA': ('毒物又は劇物についての事故時の応急措置等（奈良県。厚生労働省の運搬事故時の応急措置基準による）', 'https://www.pref.nara.jp/secure/54831/kennnai.pdf'),
    'CPYOTO': ('PRTR ファクトシート クロルピクリン（環境省）', 'https://www.prtr.env.go.jp/factsheet/factsheet/data/fc00285.html'),
    'HANBAI': ('毒物劇物を販売される方へ（名古屋市）', 'https://www.city.nagoya.jp/_res/projects/default_project/_page_/001/026/825/hannbaigyousya.pdf'),
}
_cur = {'town': None}

def TOWN(tid, name, city, region, arrive, npcs, speaker, boss_after, intro=None):
    """tid: 'L1' など。name: 営業所の名前。city: 都市名。region: 地方名。arrive: 着いたときの文（リスト）。
    npcs: [dict(look='villager'|'villager2'|'child', talk=[...])] を3人。speaker: その町で教える人の名前。
    boss_after: ボスを倒したあとの文（リスト。文字列か [話す人, せりふ]）。"""
    _cur['town'] = tid
    TOWNS[tid] = dict(id=tid, name=name, city=city, region=region, arrive=arrive, npcs=npcs, speaker=speaker, boss_after=boss_after, intro=intro or [])

def STAGE(sid, name, enemy, lesson, core=None, clue=None, boss=False, skill=None):
    """sid: 'L1-1'〜'L1-4'、ボスは 'L1-boss'。lesson: 教える文（[話す人, せりふ] のリスト。大事な数字・語は《》で囲む）。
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

def _q(id, kid, topic, stage, kind, question, choices, answer, expl, cexp, hint='', src='HO', ref='', enemy=None, pool='practice', town=None, subject=None):
    town = town or _cur['town']
    assert 0 <= answer < len(choices) and len(cexp) == len(choices), id
    assert id not in {x['id'] for x in Q}, id
    t, u = SRC[src]
    Q.append(dict(id=id, pool=pool, kind=kind, enemy=enemy, mock_set=None, subject=subject or SUBJ[town[0]], topic=topic,
        knowledge_id=kid, town=town, stage=stage, difficulty=1, question=question, choices=choices, answer=answer, shuffle='all',
        hint=hint, weakness_tag=None, explanation=expl, choice_explanations=cexp, source_title=t, source_url=u, legal_reference=ref or t,
        checked_date='2026-12-23', effective_from=None, drafted_by='Claude', checked_by=None, approved_by=None, review_status='draft', data_version=DV))

def m5(id, kid, topic, stage, question, choices, ans, expl, cexp, hint='', src='HO', ref='', subject=None):
    """4択の本番形式の問題（choices は4つ）。stage: 1〜4（ボスで出す問題は 4 まででよい）。識別の問題は subject='識別'。"""
    _q(id, kid, topic, stage, 'mcq5', question, choices, ans, expl, cexp, hint, src, ref, subject=subject)

def sit(id, kid, topic, stage, enemy, text, ch, ans, expl, ce, src='HO', ref=''):
    """戦闘の場面問題（3択）。enemy はその場面の魔物のid。"""
    _q(id, kid, topic, stage, 'situation', text, ch, ans, expl, ce, '', src, ref, enemy=enemy)

def ident(enemy, stage, kid, text, ch, ans, expl, ce, src='HO', ref=''):
    """魔物の正体を見抜く問題（3択）。"""
    _q('ID-' + enemy, kid, 'identify', stage, 'situation', text, ch, ans, expl, ce, '', src, ref, enemy=enemy)

def mock(id, kid, question, choices, ans, expl, cexp, src='HO', ref='', town=None, subject=None):
    """模試専用の4択（冒険では出ない）。識別の問題は subject='識別'。"""
    _q(id, kid, 'mock', 0, 'mcq5', question, choices, ans, expl, cexp, '', src, ref, pool='mock', town=town, subject=subject)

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
