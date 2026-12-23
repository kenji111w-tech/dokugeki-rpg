# 攻略サイトの、このゲームだけの設定（tools/guide/build.py が読む）
GAME = '宅建RPG'
GOAL = 'ゲームの目的：駅前の小さな不動産屋「ひだまり不動産」の新人として、町の相談やトラブルを解決しながら、宅建士の知識を学ぶ。'
FLOW = '進め方：相談所の現場に入る → 授業を聞く → 魔物と戦う（問題に答える）→ 手がかりを集める → ボスを倒す → ひだまり市の道を通って次の相談所へ。'
IDENTIFY = 'まことの鏡'   # 正体を見抜くとくぎ（ほかに 契約の解除・欠格の見ぬき・広告の規制・監督処分・農地法）
GUARD = '時効の砂時計'     # 予告中に身構えるとくぎ（ほかに 登記の盾・遺留分・営業保証金・クーリング・オフ・開発許可・公正な表示）
TUTORIAL = 'はじまり（チュートリアル）'
WHERE_TUTORIAL = 'チュートリアルなど'
ASK = 'こまったら、ひだまり不動産の店主マモルや、町の人に話しかけると、次に行く所を教えてくれます。'
EXIT_NOTE = 'ひだまり市の道の行き先（相談所）は、前の相談所のボスを倒すと行けるようになります。'
CHART_SKIP = ('city',)
INN = '休憩室'
SHOP = '売店'
SPELL = '4択'

REGIONS = [
    ('K', '権利関係の相談所', '民法（意思表示・代理・時効・物権変動・抵当権・債務不履行・相続など）・借地借家法・区分所有・不動産登記法。', ['hq', 'city', 'tK2', 'tK3', 'tK4', 'tK5', 'tK6', 'tK7']),
    ('G', '宅建業法の相談所', '免許・宅建士・営業保証金と保証協会・媒介契約・重要事項説明・37条書面・報酬・8種制限・監督処分。', ['tG1', 'tG2', 'tG3', 'tG4', 'tG5', 'tG6', 'tG7']),
    ('H', '法令上の制限の相談所', '都市計画法（区域・用途地域・開発許可）・建築基準法・国土利用計画法・農地法・土地区画整理法・盛土規制法。', ['tH1', 'tH2', 'tH3']),
    ('Z', '税・その他の相談所', '不動産取得税・固定資産税・登録免許税・印紙税・譲渡所得・地価公示と鑑定評価・景表法・住宅金融支援機構・土地と建物。', ['tZ1', 'tZ2']),
]

STUDY_GROUPS = [('権利関係', ['K1', 'K2', 'K3', 'K4', 'K5', 'K6', 'K7']), ('宅建業法', ['G1', 'G2', 'G3', 'G4', 'G5', 'G6', 'G7']),
                ('法令上の制限', ['H1', 'H2', 'H3']), ('税・その他', ['Z1', 'Z2'])]

# 攻略サイトの図（ステージIDごと）。数字は docs/FACTS.md（報酬告示）で確かめたもの
def _fee_fig():
    x0, w = 20, 300
    X = lambda m: x0 + m * w / 600
    segs = [(0, 200, '5.5%', '#f9d9b5'), (200, 400, '4.4%', '#fbe9a8'), (400, 600, '3.3%', '#d8ecb8')]
    o = ['<svg viewBox="0 0 340 118" role="img" aria-label="売買の媒介の報酬の上限の段階" style="width:100%;max-width:520px;display:block;margin:8px auto">',
         '<style>.s{font:11px sans-serif;fill:#333}.b{font:bold 13px sans-serif;fill:#222}</style>',
         f'<text class="s" x="{x0}" y="12">代金（税抜き）を3つに分けて、それぞれに率をかけて足す</text>']
    for a, b, lab, col in segs:
        hgt = {'5.5%': 60, '4.4%': 48, '3.3%': 36}[lab]
        o.append(f'<rect x="{X(a):.1f}" y="{84-hgt}" width="{X(b)-X(a):.1f}" height="{hgt}" fill="{col}" stroke="#666"/>')
        o.append(f'<text class="b" x="{(X(a)+X(b))/2:.1f}" y="{84-hgt/2+5:.0f}" text-anchor="middle">{lab}</text>')
    for m, t in ((0, '0'), (200, '200万円'), (400, '400万円'), (600, 'それ以上 →')):
        o.append(f'<text class="s" x="{X(m):.1f}" y="102" text-anchor="{"start" if m == 0 else "end" if m == 600 else "middle"}">{t}</text>')
    o.append('</svg>')
    return ''.join(o)

FIGURES = {
    'G7-1': [('図：売買の媒介の報酬の上限（依頼者の一方から）', _fee_fig(), '率は消費税込み（課税事業者）。代金は税抜きで計算。400万円超なら「代金×3%＋6万円」に1.1をかける速算式と同じ結果になります。代理は2倍まで。')],
}
# 絵と要点（data/pics.json。ゲームの「絵で見る」と同じ絵）
import json as _json, pathlib as _pl
_R = _pl.Path(__file__).resolve().parents[2]
_PICS = {f['id']: f for f in _json.loads((_R / 'data' / 'pics.json').read_text())}
for _sid, _st in _json.loads((_R / 'data' / 'world.json').read_text())['stages'].items():
    for _k in _st.get('pics', []):
        _f = _PICS[_k]; FIGURES.setdefault(_sid, []).append((f"絵：{_f['name']}（{_f['short']}）", _f['svg'], f"ひとことで：{_f['analogy']}　覚えるポイント：{_f['point']}"))
