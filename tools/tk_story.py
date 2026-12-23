# 毒物劇物RPG の物語の骨組み（先生・仲間・ボスのあと・技・試験の説明）
G = 'ヤクモ'
MATE = {  # 町ごとにいっしょに歩く仲間（SPEC 5）
    'L1': 'mizuki', 'L2': 'mizuki', 'L3': 'mizuki', 'L4': 'mizuki', 'L5': 'roku',
    'C1': 'kei', 'C2': 'kei', 'T1': 'roku', 'T2': 'roku', 'N1': 'hatano', 'G1': 'kei', 'G2': 'kei',
}
NAME = dict(hero='主人公', mizuki='ミズキ', kei='ケイ', hatano='ハタノ', roku='ロク')
JOIN = {
    'L1': [['？？？', 'あの、みどり薬品の新人さんですね？ わたしはミズキ。保健所で《毒物劇物監視員》をしています。'],
           ['ミズキ', 'ドクロ化成が来てから、表示のない容器やカギのない倉庫が増えているんです。決まり……《毒物及び劇物取締法》を知っていれば防げるのに。'],
           ['ミズキ', 'いっしょに町を見回りましょう。まずは、毒物と劇物の《定義》と《登録》からですね。'], 'ミズキが仲間に加わった！'],
    'L5': [['？？？', 'ちわっす！ タンクローリーの運転手のロクっす。{n}さんのうわさ、聞いてるっす。'],
           ['ロク', 'ドクロ化成は、運び方も捨て方もめちゃくちゃっす。《運搬》と《廃棄》の決まりなら、おれにまかせるっす！'],
           ['ミズキ', '{n}さん、わたしは保健所にもどって、立入検査の準備をしますね。運ぶ決まりはロクさんがくわしいですよ。'],
           'ミズキがパーティーをはなれた。', 'ロクが仲間に加わった！'],
    'C1': [['？？？', 'やあ、きみが{n}さんだね。工業高校で化学を教えているケイだよ。'],
           ['ケイ', '毒物や劇物を正しくあつかうには、《基礎化学》がいるんだ。原子・分子・酸と塩基……ひとつずつ見ていこう。'],
           ['ロク', 'じゃあ、おれは港で積み荷の点検をしてくるっす。化学の話はケイ先生にまかせるっす！'],
           'ロクがパーティーをはなれた。', 'ケイが仲間に加わった！'],
    'N1': [['？？？', 'はじめまして、{n}さん。農業協同組合のハタノです。'],
           ['ハタノ', '畑で使う薬にも、毒物や劇物があるんですよ。《農業用品目》の性質と、あつかい方を見ていきましょう。'],
           ['ロク', '{n}さん、おれは工業団地の見回りにもどるっす。畑のことはハタノさんがくわしいっす。'],
           'ロクがパーティーをはなれた。', 'ハタノが仲間に加わった！'],
}
# 町ごとの仲間のつなぎ（JOIN がない町で仲間が替わるとき）：T1 ロク（C2 のあと）、G1 ケイ（N1 のあと）は再加入
JOIN_AGAIN = {
    'T1': [['ロク', 'お、{n}さん！ 化学を覚えたなら、次は《特定品目》の物質っす。工業団地を回るっすよ。'],
           ['ケイ', 'わたしは高校の実験室で、識別の試薬をそろえておくよ。ロクさん、たのんだよ。'],
           'ケイがパーティーをはなれた。', 'ロクが仲間に加わった！'],
    'G1': [['ケイ', '{n}さん、研究所の《一般》の物質は、わたしが案内するよ。毒物・特定毒物も出てくるからね。'],
           ['ハタノ', 'わたしは畑の見回りにもどりますね。気をつけて！'],
           'ハタノがパーティーをはなれた。', 'ケイが仲間に加わった！'],
}
# 技：町ごとに主人公の技1つ＋仲間の技1つ（kids は SKIDS。技の名前どおりの知識）。町を作るときに足す
SK = {
    'L1': ('rupe', '見きわめのルーペ', 'identify', 'toroku', '登録の照会', 'hit'),
    'L2': ('senin', '専任の名札', 'hit', 'todoke', '30日の届出', 'guard'),
    'L3': ('kagi', '盗難よけの錠', 'guard', 'akaji', '赤地に白の札', 'hit'),
    'L4': ('jojusho', '譲受書', 'hit', 'shinnaa_ken', 'シンナーの見ぬき', 'identify'),
    'L5': ('chuwa', '中和の一滴', 'hit', 'dokuhyo', '「毒」の標識', 'guard'),
    'C1': ('bunri', '蒸留の炎', 'hit', 'jiyudenshi', '自由電子の盾', 'guard'),
    'C2': ('chuwa2', '中和滴定', 'hit', 'pvnrt', 'PV＝nRT の風', 'hit'),
    'T1': ('shigeki', '刺激臭の見ぬき', 'identify', 'kishaku', '希釈の水', 'guard'),
    'T2': ('kaishu', '土砂の回収', 'hit', 'yukigas', '有機ガス用マスク', 'guard'),
    'N1': ('kunjo', 'くん蒸の見ぬき', 'identify', 'pam', 'PAM の製剤', 'heal'),
    'G1': ('sanka', '酸化処理', 'hit', 'mizuire', '水を満たした容器', 'guard'),
    'G2': ('kinsuihyo', '禁水の札', 'guard', 'shinkou', '深紅色の見ぬき', 'identify'),
}
# 技と結びつく知識（技の名前どおりの中身。主人公の技はステージ1、仲間の技はステージ3までに習う知識）
SKIDS = {
    'rupe': ['L1-DOKU-TEIGI', 'L1-TOKUTEI-TEIGI'], 'toroku': ['L1-YUKO', 'L1-TOROKU-HANBAI'],
    'senin': ['L2-SETCHI', 'L2-SENNIN'], 'todoke': ['L2-TODOKE30', 'L2-HENKO'],
    'kagi': ['L3-TONAN', 'L3-INSHOKU'], 'akaji': ['L3-HYOJI-DOKU', 'L3-HYOJI-GEKI'],
    'jojusho': ['L4-JOJUSHO', 'L4-5NEN'], 'shinnaa_ken': ['L4-TOLUENE', 'L4-33'],
    'chuwa': ['L5-CHUWA', 'L5-HAIKI-KIJUN'], 'dokuhyo': ['L5-HYOSHIKI', 'L5-HOGOGU'],
    'bunri': ['C1-BUNRI', 'C1-JUNBUSSHITSU'], 'jiyudenshi': ['C1-KINZOKU', 'C1-ION'],
    'chuwa2': ['C2-CHUWA', 'C2-SAN-TEIGI'], 'pvnrt': ['C2-JOTAI', 'C2-BOYLE'],
    'shigeki': ['T1-NH3-SEIJO', 'T1-HCL-SEIJO'], 'kishaku': ['T1-H2SO4-HATSUNETSU', 'T1-NAOH-5'],
    'kaishu': ['T2-KAISHU', 'T2-TOL-SEIJO'], 'yukigas': ['T2-MEOH-MIZU', 'T2-PHOSGENE'],
    'kunjo': ['N1-CP-SEIJO', 'N1-CP-YOTO'], 'pam': ['N1-PAM', 'N1-PAM-KAERU'],
    'sanka': ['G1-KCN-SHORI', 'G1-KCN-SAN'], 'mizuire': ['G1-P4-ROEI', 'G1-P4-HAKKA'],
    'kinsuihyo': ['G2-NA-MIZU', 'G2-NA-KAISHU'], 'shinkou': ['G2-MFA-SHINKOU', 'G2-AMIDE-AO'],
}


def world(TOWNS, ORDER, ENEMIES, Q=None):
    import tk_content as C
    Q = C.Q
    kids = lambda t, st: list(dict.fromkeys(q['knowledge_id'] for q in Q if q['town'] == t and q['stage'] == st and q['pool'] == 'practice' and q['topic'] != 'identify'))
    skills = {}
    for t in ORDER:
        a, an, at, b, bn, bt = SK[t]; mate = MATE[t]
        for sid, nm, typ, user, st in [(a, an, at, 'hero', 1), (b, bn, bt, mate, 3)]:
            k = SKIDS.get(sid) or kids(t, st)[:2] or kids(t, 1)[:2]
            allk = {}
            for q in Q:
                if q['pool'] == 'practice' and q['topic'] != 'identify': allk[q['knowledge_id']] = min(allk.get(q['knowledge_id'], 9), q['stage'])
            assert all(x in allk and allk[x] <= st for x in k), (sid, k)  # 技を覚える前に習う知識だけ
            pre = t[0]
            eff = dict(identify=dict(type='identify'), guard=dict(type='guard'),
                       heal=dict(type='heal', rate=.15, mult=2 if user != 'hero' else 1.5, text=f'「{nm}」で体勢を立て直し、弱点を突いた！'),
                       hit=dict(type='hit', on=pre, mult=2.5, base=1.5, text=f'「{nm}」で弱点を突いた！'))[typ]
            desc = dict(identify='敵の正体と弱点を見抜く。見抜いた敵は再生しなくなり、受けるダメージが1.5倍になる。',
                        guard='予告中に使うと、たいさくを誤っても大技のダメージが半分になる。',
                        heal='味方全員のHPを15%回復し、敵に強い攻撃をする。',
                        hit=f'弱点を突く強い攻撃（{C.SUBJ[pre]}の魔物には2.5倍、それ以外は1.5倍）。')[typ]
            skills[sid] = dict(name=nm, user=user, mp=2 if typ in ('identify', 'guard') else 3, kids=k, desc=desc, effect=eff)
    joins = {}
    for t, lines in list(JOIN.items()) + list(JOIN_AGAIN.items()):
        if t in TOWNS:
            j = dict(member=MATE[t], party=['hero', MATE[t]], lines=lines)
            if t != C.ORDER[0]: j.update(key=MATE[t] + t, catchUp=2)
            joins['hq' if t == C.ORDER[0] else 't' + t] = j
    bossAfter = {}
    for i, t in enumerate(ORDER):
        L = list(TOWNS[t]['boss_after'])
        bossAfter[t + '-boss'] = dict(flags=[t.lower() + 'clear'], lines=L)
        if i == len(ORDER) - 1:
            bossAfter[t + '-boss'].update(cleared=True, clearReport=True, back=dict(map='hq', x=8, y=8), roll=[
                '――おめでとう！ 「みどり薬品」の物語は、これで完結です。――',
                '主人公：{n}（Lv{lv}）\n仲間：ミズキ（保健所の毒物劇物監視員）・ケイ（化学の先生）・ハタノ（農業協同組合）・ロク（タンクローリーの運転手）\n先生：ヤクモ（みどり薬品の店主）',
                '学んだ知識 {learned}こ／習得 {mastered}こ\n判断・解答 {answers}回（正しい {rate}%）\n学習時間 {time}',
                '――おわり――',
            ], after=['（エンディングのあとも、続けられます。いまの記録を残しました）', ['ヤクモ', '{n}、ようやった。仕上げは《試験センター》の模試じゃ。受ける種類（一般・農業用品目・特定品目）を選んで、本番と同じ形で解いてみなさい。']])
    base = dict(
        hero=dict(id='hero', name='ユウ', lv=1, hp=30, mhp=30, mp=8, mmp=8, atk=9, **{'def': 4}),
        mizuki=dict(id='mizuki', name='ミズキ', lv=1, hp=26, mhp=26, mp=10, mmp=10, atk=7, bonusPrefix='L', **{'def': 5}),
        roku=dict(id='roku', name='ロク', lv=12, hp=72, mhp=72, mp=28, mmp=28, atk=17, bonusPrefix='T', **{'def': 13}),
        kei=dict(id='kei', name='ケイ', lv=14, hp=78, mhp=78, mp=32, mmp=32, atk=18, bonusPrefix='C', **{'def': 14}),
        hatano=dict(id='hatano', name='ハタノ', lv=22, hp=104, mhp=104, mp=40, mmp=40, atk=23, bonusPrefix='N', **{'def': 17}),
    )
    tut = ['nemuke']
    story = dict(
        opening=[
            '――春。みどり市の駅前にある、小さな薬品店「みどり薬品」。',
            '{n}は、この店の新人として働きはじめた。持っているのは、毒物劇物取扱者の資格をめざす気持ちだけ。',
            ['ヤクモ', '（店の奥から）おお、来たか、{n}。わしは店主のヤクモ。むかしは薬剤師として、この町の薬をあずかってきたもんじゃ。'],
            ['ヤクモ', 'じゃが最近、《ドクロ化成》という会社が来てから、ずさんなあつかいの毒物や劇物が町に出回っておる。'],
            ['ヤクモ', 'まずは店に入りなさい。左上の建物じゃ。'],
        ],
        mentor=dict(
            name=G, tutorialEnemy=tut[0] if tut else None,
            notYet='（先に、みどり薬品のヤクモさんに会おう。店は、地区の左上の建物だ）',
            intro=[
                [G, '来たか、{n}。《毒物劇物取扱責任者》は、毒物や劇物を直接あつかう店や工場ごとに置かれて、《保健衛生上の危害の防止》に当たる役目じゃ（法第7条）。'],
                [G, 'その資格を取る道のひとつが、都道府県の《毒物劇物取扱者試験》じゃ。科目は《法規》・《基礎化学》・《性質及び貯蔵その他取扱方法》・《識別及び取扱方法》。'],
                [G, 'ところで、これを持っていきなさい。わしの《見きわめのルーペ》じゃ。のぞくと、ずさんなあつかいにひそむ危険が魔物の姿で見える。'],
                [G, 'ほれ、店の中にもう1匹おる。正しい知識で答えれば、魔物は消える。やってみなさい！'],
            ],
            lose=[[G, '最初はそんなもんじゃ。休んで、もう一度来なさい。']],
            after=[
                [G, 'よし。それが、このルーペの使い方じゃ。'],
                [G, '「やくそう」を3つ持っていきなさい。まずは、この駅前通りの困りごとからじゃ。その前に、となりの《相談所》でミズキに会いなさい。それから現場を順に回るのじゃ。'],
                [G, '記録（セーブ）は、各地区の《相談所》で「記録」をすると残る。ボスに挑む前には、必ず記録しておきなさい。（記録をつけたほうがよい時は、窓口の上に💬が出る）'],
                [G, '問題を解いた「学びの記録」は自動で残る。覚えたことは消えんから安心しなさい。'],
                '{n}はやくそうを3つ受け取った。',
            ],
            idle=['あせるでない。ひとつずつじゃ。法規・化学・性質。順番に身につけなさい。', '知識は使わんとさびる。さびたら、思い出せばよい。'],
            clearedMenu=None,
        ),
        joins=joins, bossAfter=bossAfter, wildDefault=tut,
        examNote='本番・練習・弱点',
        examRule='毒物劇物取扱者試験は都道府県ごとの試験で、問題数・配点・合格の基準は県で違います。このゲームの模試は例として、4択50問（法規20・基礎化学15・性質・貯蔵10・識別5）を2時間で解き、全体の6割以上、かつ各科目4割以上を合格の目安にしています（宮城県・沖縄県などの基準）。受ける県の案内を必ず確かめてください。',
        subjects=['法規', '基礎化学', '性質・貯蔵', '識別'],
        roadmap=[['導入', 4], ['法規', 120], ['基礎化学', 60], ['性質・貯蔵・識別', 120], ['模擬試験', 30]],
    )
    return dict(base=base, memberNames=NAME, subjectByPrefix={k: v for k, v in C.SUBJ.items()}, chapterOf=dict(L=1, C=2, T=3, N=4, G=5),
                skills=skills, story=story,
                items={'yakusou': dict(name='やくそう', price=8, desc='味方1人のHPを最大HPの3割（15以上）回復'),
                       'mizu': dict(name='まほうのみず', price=15, desc='味方1人のMPを5回復'),
                       'jouyaku': dict(name='上やくそう', price=60, desc='味方1人のHPを最大HPの7割（40以上）回復（知恵の釜でも作れる）'),
                       'keshi': dict(name='けしけし草', price=0, desc='問題に答える時に使うと、まちがいの選択肢を1つ消す。ヒントを使ったあつかいになる（知恵の釜で作る）')},
                recipes={'keshi': dict(need=[['yakusou', 2]]), 'jouyaku': dict(need=[['yakusou', 2], ['mizu', 1]])})
