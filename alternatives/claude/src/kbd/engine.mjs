// Parts-catalogue exploded view of a 90° V8 block (original drawing, not a copy of any maker's catalogue),
// built with the anatomy skill's kit (wheresryan22/anatomy, MIT). Parts lie apart over a faint floor grid,
// dashed assembly lines show where each one goes, and numbered callouts run along the top and bottom.
import { writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
const KIT = process.env.ANATOMY_KIT || "/home/claude/ext/anatomy/kit";
const k = await import(KIT + "/iso-kit.mjs");
const G = await import(KIT + "/lathe.mjs");
const HERE = dirname(fileURLToPath(import.meta.url));

const W = 700, H = 500;
const P = k.fitProjection([[-620, -300, -420], [780, 300, -420], [-620, -300, 480], [780, 300, 480], [-620, 300, -420], [780, -300, 480]], W, H, { pad: 30, azimuth: 63 });
const at = (p) => k.iso(p, P);
const depth = (p) => k.depthOf(p, P);
const S = (paths, style = {}) => k.solidSvg(paths, { tone: "mid", ...style });
const L = (d, style) => k.lineSvg(d, style);
const X = [1, 0, 0], Y = [0, 1, 0], Z = [0, 0, 1];
const frame = (o, a) => G.frameAlong(o, a);
const C = Math.SQRT1_2;
const BANK = { L: { dir: [-C, C], across: [C, C] }, R: { dir: [C, C], across: [-C, C] } };
const yz = (b, s, a) => [b.dir[0] * s + b.across[0] * a, b.dir[1] * s + b.across[1] * a];
const bankAxis = (b) => [0, b.dir[0], b.dir[1]];
const bankFrame = (o, b) => G.frameOf(o, bankAxis(b), X, [0, ...b.across]);

const items = [];
const dashes = [];
const callouts = [];
let n = 0;
const part = (p, svg, label = true) => { items.push({ p, svg }); if (label) callouts.push({ p, n: ++n }); };
const dash = (a, b) => dashes.push(k.segment(a, b, P));

const hex = (r) => Array.from({ length: 6 }, (_, i) => [Math.cos((i * Math.PI) / 3) * r, Math.sin((i * Math.PI) / 3) * r]);
const bolt = (o, a, len, r = 4) => {
  const F = G.frameAlong(o, a);
  return S(G.disc(0, len, r, F, P), { crease: "none" }) + S(G.prismOf(F, hex(r * 1.7), -r * 1.4, 0, P));
};
const stud = (o, a, len, r = 3.5) => S(G.disc(0, len, r, G.frameAlong(o, a), P), { crease: "none" });
const washer = (o, a, r0, r1, t = 2) => S(G.ringBand(0, t, r0, r1, G.frameAlong(o, a), P));

// floor grid
const FZ = -420, grid = [];
for (let x = -620; x <= 780; x += 70) grid.push(k.segment([x, -300, FZ], [x, 300, FZ], P));
for (let y = -300; y <= 300; y += 60) grid.push(k.segment([-620, y, FZ], [780, y, FZ], P));

// cylinder block
const LEN = 440;
{
  const parts = [S(k.slabOf({ x: 0, y: -110, w: LEN, d: 220, r: 10 }, -70, 70, P, 6, 1.4))];
  for (const b of [BANK.L, BANK.R]) {
    const poly = [[0, -64], [0, 64], [200, 64], [200, -64]].map(([s, a]) => yz(b, s, a));
    parts.push(S(G.prismOf(G.frameOf([0, 0, 0], X, Y, Z), poly, 0, LEN, P)));
    for (const x of [60, 160, 260, 360].map((v) => v + (b === BANK.R ? 22 : 0))) {
      const F = bankFrame([x, ...yz(b, 200, 0)], b);
      parts.push(L(G.circleOf(F, 0, 44, P), { tone: "lo" }) + L(G.circleOf(F, 0, 50, P), { tone: "faint" }));
    }
    for (let x = 30; x < LEN; x += 50) parts.push(L(k.segment([x, ...yz(b, 20, b === BANK.L ? -64 : 64)], [x, ...yz(b, 180, b === BANK.L ? -64 : 64)], P), { tone: "faint" }));
  }
  part([220, 0, 60], parts.join(""));
}
// bedplate, exploded down, and its bolts
{
  const BZ = -270, BX = 150;
  const parts = [S(k.slabOf({ x: BX, y: -105, w: LEN, d: 210, r: 8 }, BZ, 34, P, 6, 1.2))];
  for (const x of [0, 108, 216, 324, 424]) parts.push(S(k.slabOf({ x: x + BX, y: -70, w: 16, d: 140, r: 2 }, BZ + 34, 36, P, 3, 0.6)));
  part([220 + BX, 0, BZ], parts.join(""));
  for (const [x0, y] of [[40, -80], [150, -80], [260, -80], [370, -80], [40, 80], [150, 80], [260, 80], [370, 80]]) {
    const x = x0 + BX;
    items.push({ p: [x, y, -370], svg: bolt([x, y, -380], Z, 44) });
    dash([x, y, -330], [x, y, BZ]);
  }
  callouts.push({ p: [370 + BX, 80, -360], n: ++n });
  for (const x of [12, 432]) items.push({ p: [x + BX, 0, -190], svg: stud([x + BX, 0, -200], Z, 22, 4) });
  callouts.push({ p: [432 + BX, 0, -190], n: ++n });
  dash([220, 0, -70], [220 + BX, 0, BZ + 70]);
}
// liner and head gasket over the left bank
{
  const b = BANK.L, o = [160, ...yz(b, 330, 0)];
  const F = bankFrame(o, b);
  part(o, S(G.ringBand(0, 110, 40, 45, F, P), { inner: [12, 20, 28].map((s) => L(G.arcOf(F, s, 45, P), { tone: "faint" })).join("") }) + L(G.circleOf(F, 110, 40, P), { tone: "lo" }));
  dash([160, ...yz(b, 210, 0)], [160, ...yz(b, 330, 0)]);
  const g = [160, ...yz(b, 290, 0)];
  part(g, S(G.ringBand(0, 2, 44, 52, bankFrame(g, b), P)));
}
// head studs and a washer over the right bank
{
  const b = BANK.R;
  for (const x of [60, 160, 260, 360].map((v) => v + 22 + 48)) {
    const o = [x, ...yz(b, 300, -54)];
    items.push({ p: o, svg: stud(o, bankAxis(b), 120, 4) });
    dash([x, ...yz(b, 200, -54)], o);
  }
  callouts.push({ p: [430, ...yz(b, 360, -54)], n: ++n });
  const wo = [470, ...yz(b, 450, -54)];
  part(wo, washer(wo, bankAxis(b), 4, 9, 2));
}
// rear seals and an engine mount
{
  const o = [600, 0, -30];
  part(o, S(G.ringBand(0, 10, 58, 70, frame(o, X), P)));
  const s = [680, 0, -30];
  part(s, S(G.ringBand(0, 8, 46, 56, frame(s, X), P)));
  dash([LEN, 0, -30], [690, 0, -30]);
  const br = [640, -200, 150];
  part(br, S(G.prismOf(G.frameOf(br, X, Y, Z), [[-40, -50], [40, -50], [50, 30], [0, 80], [-50, 30]], 0, 26, P)) + bolt([653, -200, 290], [0, 0, -1], 40));
}
// front cover, crank seal, water pump, thermostat housing and sensor
{
  const x0 = -330;
  const poly = [[-120, -200], [120, -200], [132, -20], [80, 140], [-80, 140], [-132, -20]];
  const holes = [[0, -60, 34], [-60, 70, 30], [70, 60, 14]].map(([y, z, r]) => L(G.circleOf(G.frameOf([x0, y, z], [-1, 0, 0], Y, Z), 0, r, P), { tone: "lo" })).join("");
  part([x0, 0, -40], S(G.prismOf(G.frameOf([x0, 0, 0], X, Y, Z), poly, 0, 26, P)) + holes);
  for (const [y, z] of [[-110, -180], [110, -180], [-120, 0], [120, 0], [-70, 120], [70, 120]]) items.push({ p: [x0 - 60, y, z], svg: bolt([x0 - 50, y, z], [-1, 0, 0], 40, 3.5) });
  callouts.push({ p: [x0 - 70, 120, 0], n: ++n });
  dash([x0 + 26, 0, -60], [0, 0, -60]);
  const cs = [x0 - 80, 0, -60];
  part(cs, S(G.ringBand(0, 8, 24, 34, frame(cs, X), P)));
  const wp = [x0 - 160, -60, 170];
  part(wp, S(G.solidOf([[0, 30], [10, 30], [16, 40, 1], [34, 40], [34, 30], [46, 22]], frame(wp, X), P)));
  const imp = [x0 - 70, -60, 170];
  const Fi = frame(imp, X);
  part(imp, S(G.disc(0, 6, 28, Fi, P)) + L(G.spokesOf(Fi, 6, 8, 26, 8, P, { sweep: 0.6 }), { tone: "lo" }));
  const or = [x0 - 105, -60, 170];
  part(or, S(G.ringBand(0, 2, 30, 33, frame(or, X), P)));
  const pul = [x0 - 250, -60, 170];
  const Fp = frame(pul, X);
  part(pul, S(G.disc(0, 22, 38, Fp, P), { inner: [5, 11, 17].map((s) => L(G.arcOf(Fp, s, 38, P), { tone: "faint" })).join("") }) + S(G.disc(22, 30, 14, Fp, P)));
  dash([x0 - 228, -60, 170], [x0 - 30, -60, 170]);
  dash([x0 - 30, -60, 170], [x0, -60, 70]);
  const th = [x0 - 120, 120, 300];
  part(th, S(G.solidOf([[0, 18], [8, 18], [8, 14], [40, 12, 1], [60, 10]], frame(th, Y), P)));
  const sn = [x0 + 60, 140, 330];
  part(sn, S(G.solidOf([[0, 5], [12, 5], [12, 9], [20, 9], [20, 6], [44, 4]], frame(sn, Z), P)));
}
// oil pump and pickup, exploded down at the front
{
  part([-200, 150, -305], S(k.slabOf({ x: -240, y: 115, w: 80, d: 70, r: 10 }, -320, 30, P, 6, 1)) + S(G.disc(0, 14, 20, frame([-240, 150, -305], [-1, 0, 0]), P)));
  const pk = [-60, 200, -360];
  part(pk, S(G.solidOf([[0, 26], [6, 26], [10, 12], [60, 9]], frame(pk, Z), P)));
}
// engine mount bracket on the near side, with its bolt
{
  const o = [40, 300, -120];
  part(o, S(G.prismOf(G.frameOf(o, X, Y, Z), [[0, -40], [60, -10], [70, 60], [10, 90], [-30, 30]], 0, 30, P)));
  items.push({ p: [70, 300, 60], svg: bolt([70, 300, 90], [0, 0, -1], 60, 5) });
  callouts.push({ p: [70, 300, 50], n: ++n });
}

// callouts along the top and bottom edges, leaders down to each part
const midY = H * 0.5;
const top = callouts.filter((c) => at(c.p)[1] < midY).sort((a, b) => at(a.p)[0] - at(b.p)[0]);
const bottom = callouts.filter((c) => at(c.p)[1] >= midY).sort((a, b) => at(a.p)[0] - at(b.p)[0]);
const spread = (list, y) => {
  const out = [];
  let last = -1e9;
  for (const c of list) {
    const [ax, ay] = at(c.p);
    const x = Math.max(ax, last + 18);
    last = x;
    const ly = y < midY ? y + 4 : y - 10;
    out.push(`<path class="iso-line" data-tone="lo" d="M${x.toFixed(1)} ${ly.toFixed(1)}L${ax.toFixed(1)} ${ay.toFixed(1)}"/><circle class="co-dot" cx="${ax.toFixed(1)}" cy="${ay.toFixed(1)}" r="1.4"/><text class="co" x="${x.toFixed(1)}" y="${y.toFixed(1)}" text-anchor="middle">${c.n}</text>`);
  }
  return out.join("");
};
const body = [
  L(grid.join(""), { tone: "faint" }),
  L(dashes.join(""), { tone: "lo", dashed: true }),
  ...items.sort((a, b) => depth(a.p) - depth(b.p)).map((i) => i.svg),
  spread(top, 12),
  spread(bottom, H - 4),
];
const svg = k.figureSvg({
  width: W, height: H,
  label: "Parts-catalogue exploded view of a V8 cylinder block: the block with both banks, bedplate and bolts below, a liner, gasket and head studs above the banks, front cover with seal, water pump, impeller, pulley and thermostat housing, oil pump and pickup, rear seals and an engine mount, each with a numbered callout.",
  body, className: "eng-anatomy",
});
writeFileSync(join(HERE, "engine.svg"), svg);
console.log("wrote engine.svg", svg.length, "bytes,", n, "callouts");
