// 覚え方（まちがえた直後の1行メモと、メニューの「まとめ表」）
// 数字は questions.json の解説（docs/FACTS.md で確かめ済み）と同じもの。町を作るときに足していく。
export const TABLES = [
];
const T = (table, text) => ({ table, text });
const TIP = {
};

// ---- ここから共通（どのゲームも同じ） ----
// 模試・識別の問題は topic が mock / identify なので、同じ知識（knowledge_id）の問題の topic を使う
let kidTopic = null;
export function initOboe(questions) {
  kidTopic = {};
  questions.forEach(q => { if (q.topic !== 'mock' && q.topic !== 'identify' && q.knowledge_id && !kidTopic[q.knowledge_id]) kidTopic[q.knowledge_id] = q.topic; });
}
export function oboeFor(q) {
  let tp = q.topic;
  if ((tp === 'mock' || tp === 'identify') && kidTopic) tp = kidTopic[q.knowledge_id] || tp;
  return TIP[tp] || null;
}
export const tableById = id => TABLES.find(t => t.id === id);
// 場面（町・番号）に合う表。n を省くと町全体。多く出てくる順
export function tablesFor(questions, town, n) {
  const c = {};
  questions.forEach(q => { if (q.town !== town || (n != null && String(q.stage) !== String(n))) return; const o = oboeFor(q); if (o && o.table) c[o.table] = (c[o.table] || 0) + 1; });
  return Object.keys(c).sort((a, b) => c[b] - c[a]);
}
