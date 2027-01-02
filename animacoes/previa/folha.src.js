import { cria, NOMES } from "./cena.js";
let C, tam = [0, 0];
window.inicia = async (w, h) => { if (!C) C = cria(document.getElementById("c"), w, h); C.r.setSize(w, h, false); C.cam.aspect = w / h; C.cam.updateProjectionMatrix(); tam = [w, h]; return true; };
window.carrega = async (id, url, neon) => { await C.carrega(id, url, neon); return true; };
// quadro: { corpo: [15 x 12], pecas: { nome: [12] }, fio: [a, b, c] | null }
window.quadro = (id, q, v) => { if (q.v) v = [v[0], v[1], q.v[2], q.v[3]]; C.so(id); NOMES.forEach((n, i) => C.poe(n, q.corpo[i])); for (const n in q.pecas) C.poe(n, q.pecas[n], id); if (id) for (const n in C.itens[id].pecas) C.itens[id].pecas[n].visible = !(q.some || []).includes(n); C.estica(...(q.fio || [null, null, [0, 0, 0]])); C.olha(v[0], v[1], v[2], v[3]); C.desenha(); };
window.folha = (id, qs, vistas, cols) => { const [w, h] = tam, linhas = Math.ceil(qs.length / cols) * vistas.length, o = document.createElement("canvas"); o.width = w * cols; o.height = h * linhas; const g = o.getContext("2d"); qs.forEach((q, i) => vistas.forEach((v, j) => { window.quadro(id, q, v); const x = (i % cols) * w, y = (Math.floor(i / cols) * vistas.length + j) * h; g.drawImage(C.r.domElement, x, y); if (j === 0 && q.rotulo) { g.font = "bold 17px sans-serif"; g.fillStyle = "#000a"; g.fillRect(x, y, g.measureText(q.rotulo).width + 12, 24); g.fillStyle = "#ffe2a0"; g.fillText(q.rotulo, x + 6, y + 18); } })); return o.toDataURL("image/jpeg", .9); };
window.foto = () => C.r.domElement.toDataURL("image/jpeg", .9);
window.pronto = true;
