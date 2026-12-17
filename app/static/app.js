async function getJSON(url, options) {
  const r = await fetch(url, options);
  if (!r.ok) throw new Error("Request failed: " + r.status);
  return r.json();
}
function node(tag, text, className) {
  const el = document.createElement(tag);
  el.textContent = text;
  if (className) el.className = className;
  return el;
}
async function showTrend() {
  const root = document.getElementById("trend");
  root.replaceChildren(node("p", "加载中…"));
  try {
    const code = document.getElementById("metric").value;
    const data = await getJSON("/api/demo/compare", {method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify({code})});
    root.replaceChildren();
    if (!data.points.length) return root.append(node("p", "没有经过核验的可比数据。"));
    data.points.forEach(p => {
      const line = node("div", p.date + "  —  " + p.value + " " + p.unit + "  |  " + p.source_id, "datum");
      root.append(line);
    });
  } catch (_) { root.replaceChildren(node("p", "暂时无法读取演示数据。")); }
}
async function showList(path, id, format) {
  const root = document.getElementById(id);
  try {
    const data = await getJSON(path);
    root.replaceChildren();
    data.data.forEach(item => root.append(node("div", format(item), "datum")));
  } catch (_) { root.replaceChildren(node("p", "加载失败。")); }
}
document.getElementById("metric").addEventListener("change", showTrend);
showTrend();
showList("/api/demo/tasks","tasks",x=>x.title+" · "+x.status);
showList("/api/demo/referrals","referrals",x=>x.specialty+" · "+x.source);
