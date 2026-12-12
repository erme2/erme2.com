// Three more exploded objects for the section backgrounds, built with the anatomy skill's kit
// (wheresryan22/anatomy, MIT): a reflex camera, an AI accelerator card and a rotary telephone.
import { writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
const KIT = process.env.ANATOMY_KIT || "/home/claude/ext/anatomy/kit";
const k = await import(KIT + "/iso-kit.mjs");
const G = await import(KIT + "/lathe.mjs");
const HERE = dirname(fileURLToPath(import.meta.url));
const S = (paths, style = {}) => k.solidSvg(paths, { tone: "mid", ...style });
const L = (d, style) => k.lineSvg(d, style);
const along = (o, a) => G.frameOf(o, a, a[0] ? [0, 1, 0] : [1, 0, 0], a[2] ? [0, 1, 0] : [0, 0, 1]);
const write = (name, w, h, label, body) => {
  const svg = k.figureSvg({ width: w, height: h, label, body, className: name + "-anatomy" });
  writeFileSync(join(HERE, name + ".svg"), svg);
  console.log("wrote", name, svg.length);
};

// ------------------------------------------------------------------ reflex camera
{
  const P = k.fitProjection([[-110, -110, -70], [110, 230, -70], [-110, -110, 230], [110, 230, 230]], 560, 460, { pad: 8, azimuth: 30 });
  const out = [];
  const D = (pts, o) => k.dotsSvg(pts.map((p) => k.iso(p, P)), o);
  // image sensor, pulled out of the back
  out.push(S(k.slabOf({ x: -24, y: -78, w: 48, d: 4, r: 1 }, 28, 34, P, 2, 0.4)));
  out.push(L(k.segment([-18, -74, 36], [18, -74, 36], P) + k.segment([-18, -74, 54], [18, -74, 54], P), { tone: "faint" }));
  // rear screen, pulled back further
  out.push(S(k.slabOf({ x: -50, y: -104, w: 74, d: 5, r: 2 }, 14, 50, P, 3, 0.6)));
  // battery, pulled down out of the grip
  out.push(S(k.slabOf({ x: 50, y: -14, w: 18, d: 36, r: 2 }, -62, 46, P, 3, 0.6)));
  out.push(D([[59, -2, -16], [59, 6, -16]], { size: 0.9, tone: "hi" }));
  // body, grip, mount, top plate
  out.push(`<path class="iso-halo" d="${k.haloOf({ x: -78, y: -24, w: 160, d: 48, r: 8 }, -4, 10, P)}"/>`);
  out.push(S(k.slabOf({ x: -78, y: -22, w: 156, d: 44, r: 8 }, 0, 88, P, 6, 1.2)));
  out.push(L(k.sideSeam({ x: -78, y: -22, w: 156, d: 44, r: 8 }, 12, P, 6), { tone: "faint" }));
  out.push(S(k.slabOf({ x: 48, y: -26, w: 34, d: 56, r: 12 }, 0, 80, P, 8, 1.4)));
  for (const z of [16, 24, 32, 40, 48, 56]) out.push(L(k.segment([82, 6, z], [82, 26, z], P), { tone: "faint" }));
  // pentaprism housing, hot shoe, mode dial and shutter button
  const roof = G.frameOf([-34, 0, 0], [1, 0, 0], [0, 1, 0], [0, 0, 1]);
  out.push(S(G.prismOf(roof, [[-20, 88], [20, 88], [11, 124], [-11, 124]], 0, 68, P)));
  out.push(S(k.slabOf({ x: -12, y: -8, w: 24, d: 16, r: 1 }, 124, 4, P, 2, 0.4)));
  out.push(S(k.cylinder(-56, 0, 15, 88, 12, P, 36, 0.6)), L(k.knurl(-56, 0, 15, 88, 100, 36, P), { tone: "faint" }));
  out.push(S(k.cylinder(64, 6, 7, 80, 6, P, 24, 0.4)), S(k.cylinder(64, 6, 4.4, 86, 3, P, 20)));
  // pentaprism glass, lifted out of the housing
  out.push(S(G.prismOf(G.frameOf([-24, 0, 0], [1, 0, 0], [0, 1, 0], [0, 0, 1]), [[-16, 150], [16, 150], [0, 182]], 0, 48, P), { tone: "hi" }));
  // reflex mirror at 45°, pulled forward out of the mirror box
  out.push(S(G.prismOf(G.frameOf([-22, 0, 0], [1, 0, 0], [0, 1, 0], [0, 0, 1]), [[36, 22], [38, 20], [70, 52], [68, 54]], 0, 44, P), { tone: "hi" }));
  // lens mount and lens, pulled forward along the optical axis
  const axis = [0, 1, 0];
  out.push(S(G.ringBand(0, 5, 24, 31, along([0, 84, 44], axis), P)));
  out.push(k.dotsSvg(G.dotsOf(along([0, 84, 44], axis), 5, 27.5, 4, P, { all: true }), { size: 1, tone: "hi" }));
  const F = along([0, 112, 44], axis);
  out.push(S(G.solidOf([[0, 27], [10, 27], [10, 33], [44, 33], [44, 36], [78, 36], [78, 34], [102, 34], [108, 31]], F, P), {
    inner: k.fadedSvg(G.ribsOf(F, 48, 74, 36, 72, P, { fade: [0.05, 0.4] }), { tone: "faint" }) + L(G.arcOf(F, 22, 33, P), { tone: "faint" }),
  }));
  out.push(L(G.circleOf(F, 108, 24, P) + G.circleOf(F, 108, 16, P), { tone: "lo" }));
  write("camera", 560, 460, "Exploded reflex camera: sensor and rear screen pulled back, battery pulled down, pentaprism glass lifted out of its housing, the 45° mirror and the lens with its focus ring pulled forward along the optical axis.", out);
}

// ------------------------------------------------------------------ AI accelerator card
{
  const W = 270, Dp = 112;
  const P = k.fitProjection([[0, 0, 0], [W + 30, Dp, 0], [0, 0, 250], [W + 30, Dp, 250]], 600, 440, { pad: 8, azimuth: 40 });
  const out = [];
  const byDepth = (list) => list.sort((a, b) => k.depthOf(a.p, P) - k.depthOf(b.p, P)).map((x) => x.svg).join("");
  const card = { x: 0, y: 0, w: W, d: Dp, r: 3 };
  // backplate
  out.push(`<path class="iso-halo" d="${k.haloOf(card, -2, 4, P)}"/>`);
  out.push(S(k.slabOf(card, 0, 3, P, 3, 0.4)));
  out.push(L(Array.from({ length: 9 }, (_, i) => k.planOutline({ x: 30 + i * 24, y: 30, w: 10, d: 52, r: 5 }, 3, P, 4)).join(""), { tone: "faint" }));
  // PCB with gold fingers, package, die, HBM stacks and power stages
  const Z = 48;
  out.push(S(k.slabOf({ ...card, d: Dp + 6 }, Z, 2, P, 2, 0.3)));
  out.push(L(Array.from({ length: 40 }, (_, i) => k.lineOnTop([40 + i * 4, Dp + 1], [40 + i * 4, Dp + 5], Z + 2, P)).join(""), { tone: "lo" }));
  out.push(S(k.slabOf({ x: 74, y: 22, w: 72, d: 68, r: 2 }, Z + 2, 3, P, 2, 0.3)));
  const parts = [{ p: [110, 56, Z], svg: S(k.slabOf({ x: 92, y: 38, w: 36, d: 36, r: 1 }, Z + 5, 3, P, 2, 0.3), { tone: "hi", lit: true }) }];
  for (const [x, y] of [[80, 28], [80, 48], [80, 68], [132, 28], [132, 48], [132, 68]]) parts.push({ p: [x, y, Z], svg: S(k.slabOf({ x, y, w: 9, d: 15, r: 0.6 }, Z + 5, 4, P, 2, 0.2)) });
  for (let i = 0; i < 8; i++) for (const y of [18, 86]) parts.push({ p: [168 + i * 11, y, Z], svg: S(k.slabOf({ x: 168 + i * 11, y, w: 8, d: 8, r: 0.5 }, Z + 2, 5, P, 2, 0.3)) });
  out.push(byDepth(parts));
  // heatsink: base and fins
  const HZ = 104;
  out.push(S(k.slabOf({ x: 10, y: 6, w: W - 20, d: Dp - 12, r: 2 }, HZ, 6, P, 2, 0.4)));
  const fins = [];
  for (let i = 0; i < 46; i++) { const x = 14 + i * 5.4; fins.push({ p: [x, 6, HZ], svg: S(k.slabOf({ x, y: 8, w: 1.2, d: Dp - 16, r: 0 }, HZ + 6, 30, P, 1), { crease: "none" }) }); }
  out.push(byDepth(fins));
  for (const x of [60, 120, 180]) out.push(S(G.disc(0, W - 30, 3, G.frameOf([15, Dp / 2 - 12 + (x % 7), HZ + 8], [1, 0, 0], [0, 1, 0], [0, 0, 1]), P)));
  // shroud and two fans
  const SZ = 176;
  out.push(S(k.slabOf({ x: 0, y: 0, w: W, d: Dp, r: 6 }, SZ, 10, P, 6, 1)));
  for (const cx of [72, 198]) {
    out.push(L(k.ring(cx, Dp / 2, 46, SZ + 10, P, 48), { tone: "lo" }));
    const hub = G.frameOf([cx, Dp / 2, SZ + 30], [0, 0, 1], [1, 0, 0], [0, 1, 0]);
    out.push(S(G.disc(0, 6, 15, hub, P)), L(G.spokesOf(hub, 6, 15, 42, 11, P, { sweep: 0.5 }), { tone: "lo" }), L(G.circleOf(hub, 6, 42, P), { tone: "faint" }));
  }
  // I/O bracket at the end
  out.push(S(k.slabOf({ x: W + 30, y: 0, w: 2, d: Dp, r: 1 }, 40, 70, P, 2, 0.3)));
  for (const z of [55, 80]) out.push(L(k.segment([W + 30, 30, z], [W + 30, 50, z], P) + k.segment([W + 30, 30, z + 8], [W + 30, 50, z + 8], P), { tone: "lo" }));
  write("gpu", 600, 440, "Exploded AI accelerator card: backplate, circuit board with the GPU die, six memory stacks and power stages, heatsink with fins and heat pipes, shroud with two fans, and the I/O bracket.", out);
}

// ------------------------------------------------------------------ rotary telephone
{
  const P = k.fitProjection([[-90, -80, -10], [100, 90, -10], [-90, -80, 230], [100, 90, 230]], 520, 480, { pad: 8, azimuth: 42 });
  const out = [];
  const base = { x: -70, y: -60, w: 140, d: 122, r: 26 };
  out.push(`<path class="iso-halo" d="${k.haloOf(base, -2, 6, P)}"/>`);
  for (const [x, y] of k.corners(base, 18)) out.push(S(k.cylinder(x, y, 6, -4, 4, P, 20)));
  out.push(S(k.slabOf(base, 0, 42, P, 10, 1.4)));
  out.push(S(k.slabOf(k.insetPlan(base, 14), 42, 18, P, 10, 1.2)));
  out.push(L(k.sideSeam(base, 10, P, 10), { tone: "faint" }));
  // cradle prongs
  for (const x of [-46, 46]) out.push(S(k.cylinder(x, -40, 6, 60, 22, P, 24, 0.6)));
  // dial, lifted off the body: number plate, finger wheel with ten holes, finger stop
  const DZ = 92;
  out.push(S(k.cylinder(0, 18, 40, DZ, 4, P, 64, 0.6)));
  out.push(S(k.cylinder(0, 18, 36, DZ + 4, 5, P, 64, 0.6)));
  const holes = Array.from({ length: 10 }, (_, i) => { const t = (-0.35 + i * 0.16) * Math.PI * 2 / 1.6; return [Math.cos(t) * 25, 18 + Math.sin(t) * 25]; });
  out.push(L(holes.map(([x, y]) => k.ring(x, y, 5.6, DZ + 9, P, 20)).join(""), { tone: "lo" }));
  out.push(S(k.cylinder(0, 18, 12, DZ + 9, 2, P, 32)));
  out.push(S(k.slabOf({ x: 30, y: 30, w: 10, d: 3, r: 1 }, DZ + 9, 5, P, 2)));
  // handset, lifted off the cradle
  const HZ = 170;
  const bar = G.frameOf([-62, -40, HZ], [1, 0, 0], [0, 1, 0], [0, 0, 1]);
  out.push(S(G.prismOf(bar, [[-9, -6], [9, -6], [9, 6], [-9, 6]], 0, 124, P)));
  for (const x of [-62, 62]) {
    const cup = G.frameOf([x, -40, HZ - 6], [0, 0, -1], [1, 0, 0], [0, 1, 0]);
    out.push(S(G.solidOf([[0, 12], [14, 20, 1], [22, 26, 1], [26, 27]], cup, P)));
    out.push(k.dotsSvg(G.dotsOf(cup, 26, 12, 7, P, { all: true }), { size: 1.1, tone: "lo" }));
  }
  // coiled cord from the body to the handset
  const cord = [[-70, 20, 20], [-96, 20, 30], [-104, 0, 90], [-90, -30, 150], [-62, -40, HZ - 10]].map((p) => k.iso(p, P));
  out.push(`<path class="iso-line" data-tone="lo" style="stroke-width:1.4px" d="M${cord[0]} C${cord[1]} ${cord[2]} ${cord[3]} S${cord[3]} ${cord[4]}"/>`.replace(/(\d+\.\d+),(\d+\.\d+)/g, (m, a, b) => `${(+a).toFixed(1)} ${(+b).toFixed(1)}`));
  write("phone", 520, 480, "Exploded rotary telephone: body on rubber feet with its cradle, the dial lifted off with its finger wheel and ten holes, and the handset lifted off the cradle on a coiled cord.", out);
}
