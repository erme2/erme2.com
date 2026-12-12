// Cutaway 60% keyboard, built with the anatomy skill's kit (wheresryan22/anatomy, MIT).
// Left to right: keycaps on switches, bare switches on the plate, the plate removed to show the PCB.
// Writes keyboard.svg (markup using the kit's iso-* classes) and iso.css next to this script.
import { writeFileSync } from "node:fs";
import { dirname, join } from "node:path";
import { fileURLToPath } from "node:url";
const KIT = process.env.ANATOMY_KIT || "/home/claude/ext/anatomy/kit/iso-kit.mjs";
const k = await import(KIT);
const HERE = dirname(fileURLToPath(import.meta.url));

const U = 19.05;
const ROWS = [
  [["Esc", 1], ["1", 1], ["2", 1], ["3", 1], ["4", 1], ["5", 1], ["6", 1], ["7", 1], ["8", 1], ["9", 1], ["0", 1], ["-", 1], ["=", 1], ["Back", 2]],
  [["Tab", 1.5], ["Q", 1], ["W", 1], ["E", 1], ["R", 1], ["T", 1], ["Y", 1], ["U", 1], ["I", 1], ["O", 1], ["P", 1], ["[", 1], ["]", 1], ["\\", 1.5]],
  [["Caps", 1.75], ["A", 1], ["S", 1], ["D", 1], ["F", 1], ["G", 1], ["H", 1], ["J", 1], ["K", 1], ["L", 1], [";", 1], ["'", 1], ["Enter", 2.25]],
  [["Shift", 2.25], ["Z", 1], ["X", 1], ["C", 1], ["V", 1], ["B", 1], ["N", 1], ["M", 1], [",", 1], [".", 1], ["/", 1], ["Shift", 2.75]],
  [["Ctrl", 1.25], ["Win", 1.25], ["Alt", 1.25], ["", 6.25], ["Alt", 1.25], ["Fn", 1.25], ["Menu", 1.25], ["Ctrl", 1.25]],
];
const W = 15 * U, D = 5 * U;
const CASE = { x: -12, y: -12, w: W + 24, d: D + 24, r: 7 };
const WALL = 9;
const FLOOR = [0, 4], CASE_TOP = 17;
const PCB_Z = 8, PCB_H = 1.6;
const PLATE_Z = 13, PLATE_H = 1.5;
const SW_TOP = 21.5, STEM = 3.6;
const CAP_Z = 22.5;
const ZONE_CAPS = 5 * U, ZONE_SW = 10 * U;   // x where keycaps end, and where the plate ends
const SCULPT = [9.2, 8.6, 8, 8.4, 8.4];

const P = k.fitProjection(
  [...k.boxCorners(CASE, -3, CAP_Z + 10), [W + 40, 30, 8]],
  1200, 620, { pad: 20, azimuth: 52 });
const at = (p) => k.iso(p, P);
const S = (paths, style) => k.solidSvg(paths, style);
const L = (d, style) => k.lineSvg(d, style);
const Dots = (pts, style) => k.dotsSvg(pts.map(at), style);
const depth = ([x, y, z = 0]) => k.depthOf([x, y, z], P);

const keys = [];
ROWS.forEach((row, r) => {
  let x = 0;
  for (const [label, w] of row) {
    keys.push({ label, w, r, x0: x * U, y0: r * U, cx: (x + w / 2) * U, cy: (r + 0.5) * U });
    x += w;
  }
});
const zoneOf = (key) => (key.cx < ZONE_CAPS ? "cap" : key.cx < ZONE_SW ? "switch" : "pcb");

const out = [];
// ---- case: floor, feet, far walls
out.push(`<path class="iso-halo" d="${k.haloOf(CASE, -3, 6, P)}"/>`);
for (const [x, y] of k.corners(CASE, 22).sort((a, b) => depth(a) - depth(b)))
  out.push(S(k.cylinder(x, y, 6, -3, 3, P, 24), { tone: "lo" }));
out.push(S(k.slabOf(CASE, FLOOR[0], FLOOR[1], P, 8, 1), { tone: "mid" }));
const walls = {
  back: { x: CASE.x, y: CASE.y, w: CASE.w, d: WALL, r: 3 },
  left: { x: CASE.x, y: CASE.y + WALL, w: WALL, d: CASE.d - 2 * WALL, r: 2 },
  right: { x: CASE.x + CASE.w - WALL, y: CASE.y + WALL, w: WALL, d: CASE.d - 2 * WALL, r: 2 },
  front: { x: CASE.x, y: CASE.y + CASE.d - WALL, w: CASE.w, d: WALL, r: 3 },
};
const wall = (plan) => S(k.slabOf(plan, FLOOR[1], CASE_TOP - FLOOR[1], P, 4, 0.8), { tone: "mid" });
out.push(wall(walls.back), wall(walls.left));
// screw bosses on the floor
const bosses = [[2.2 * U, 1 * U], [7.5 * U, 2.6 * U], [12.6 * U, 1 * U], [12.2 * U, 4 * U], [2.4 * U, 4 * U]];
for (const [x, y] of bosses.slice().sort((a, b) => depth(a) - depth(b)))
  out.push(S(k.cylinder(x, y, 3.2, FLOOR[1], PCB_Z - FLOOR[1], P, 20), { tone: "lo" }));

// ---- PCB with traces, footprints, diodes, MCU and USB-C receptacle
const PCB = { x: -2, y: -2, w: W + 4, d: D + 4, r: 2 };
out.push(S(k.slabOf(PCB, PCB_Z, PCB_H, P, 4, 0.4), { tone: "mid" }));
const ZT = PCB_Z + PCB_H;
// traces: one column line per key in the exposed zone and row buses
const traces = [];
for (let r = 0; r < 5; r++) traces.push(k.lineOnTop([ZONE_SW + 2, r * U + U - 2.2], [W - 2, r * U + U - 2.2], ZT, P));
out.push(L(traces.join(""), { tone: "faint" }));
const MCU = { x: 11.1 * U, y: 0.82 * U, w: 12, d: 12, r: 0.8 };
const pcbKeys = keys.filter((key) => zoneOf(key) === "pcb");
for (const key of pcbKeys.slice().sort((a, b) => depth([a.cx, a.cy]) - depth([b.cx, b.cy]))) {
  const { cx, cy } = key;
  out.push(L(k.ring(cx, cy, 2.1, ZT, P, 20) + k.ring(cx, cy, 0.9, ZT, P, 12), { tone: "lo" }));
  out.push(L(k.ring(cx - 3.8, cy - 2.6, 0.8, ZT, P, 10) + k.ring(cx + 2.6, cy - 5, 0.8, ZT, P, 10), { tone: "mid" }));
  out.push(L(k.lineOnTop([cx + 2.6, cy - 5], [cx + 6.5, cy - 5], ZT, P) + k.lineOnTop([cx + 6.5, cy - 5], [cx + 6.5, cy + U / 2 - 2.2], ZT, P), { tone: "faint" }));
  // diode
  out.push(S(k.slabOf({ x: cx - 5.5, y: cy + 4.2, w: 4, d: 1.8, r: 0.3 }, ZT, 0.9, P, 2), { tone: "mid", crease: "none" }));
  out.push(L(k.lineOnTop([cx - 4.6, cy + 4.2], [cx - 4.6, cy + 6], ZT + 0.9, P), { tone: "hi", free: true }));
  if (key.w >= 2) {
    // stabiliser holes for long keys
    for (const dx of [-11.9, 11.9]) out.push(L(k.planOutline({ x: cx + dx - 1.6, y: cy - 4, w: 3.2, d: 8, r: 1.2 }, ZT, P, 3), { tone: "lo" }));
  }
}
// microcontroller with pins (the one lit part)
out.push(S(k.slabOf(MCU, ZT, 1.4, P, 2, 0.2), { tone: "hi", lit: true }));
const pins = [];
for (let i = 0; i < 6; i++) {
  const t = MCU.x + 1.6 + i * 1.75;
  pins.push(k.lineOnTop([t, MCU.y + MCU.d], [t, MCU.y + MCU.d + 1.4], ZT, P), k.lineOnTop([MCU.x + MCU.w, MCU.y + 1.6 + i * 1.75], [MCU.x + MCU.w + 1.4, MCU.y + 1.6 + i * 1.75], ZT, P));
}
out.push(L(pins.join(""), { tone: "mid" }));
out.push(Dots([[MCU.x + 2, MCU.y + 2, ZT + 1.4]], { size: 0.5, tone: "hi" }));
// USB-C receptacle at the right edge of the PCB, and the plug and cable leaving through the right wall
const USB = { y: 1.4 * U };
out.push(S(k.slabOf({ x: W - 6, y: USB.y - 4.5, w: 9, d: 9, r: 1.4 }, ZT, 3.2, P, 4, 0.3), { tone: "mid" }));

// ---- plate over the left two zones, with a visible cut edge
const PLATE = { x: -2, y: -2, w: ZONE_SW + 2 - 0.5, d: D + 4, r: 1.5 };
out.push(S(k.slabOf(PLATE, PLATE_Z, PLATE_H, P, 3, 0.3), { tone: "mid" }));
const PT = PLATE_Z + PLATE_H;
const cutouts = keys.filter((key) => zoneOf(key) === "switch").map((key) => k.planOutline({ x: key.cx - 7, y: key.cy - 7, w: 14, d: 14, r: 0.4 }, PT, P, 2));
out.push(L(cutouts.join(""), { tone: "faint" }));
out.push(Dots([[4, 4, PT], [ZONE_SW - 6, 4, PT], [4, D - 4, PT], [ZONE_SW - 6, D - 4, PT]], { size: 0.55, tone: "mid" }));

// ---- switches, stabilisers and keycaps, painted back to front
const items = [];
for (const key of keys) {
  const zone = zoneOf(key);
  if (zone === "pcb") continue;
  const { cx, cy, w } = key;
  if (zone === "switch") {
    if (w >= 2) {
      const span = w >= 6 ? 50 : 11.9;
      for (const dx of [-span, span])
        items.push({ d: depth([cx + dx, cy, PT]), svg: S(k.slabOf({ x: cx + dx - 3.4, y: cy - 5.5, w: 6.8, d: 11, r: 1 }, PT, 4.2, P, 3, 0.3), { tone: "mid" }) });
      const wire = k.pathOf([[cx - span, cy + 6, PT + 1.2], [cx - span, cy + 8, PT + 1.2], [cx + span, cy + 8, PT + 1.2], [cx + span, cy + 6, PT + 1.2]].map(at));
      items.push({ d: depth([cx, cy + 8, PT]), svg: L(wire, { tone: "hi" }) });
    }
    const housing = S(k.slabOf({ x: cx - 7, y: cy - 7, w: 14, d: 14, r: 1.2 }, PT, SW_TOP - PT, P, 3, 0.6), { tone: "mid", crease: "faint" });
    const window = L(k.planOutline({ x: cx - 2.4, y: cy - 6, w: 4.8, d: 2.4, r: 0.5 }, SW_TOP, P, 2), { tone: "faint" });
    const stemA = S(k.slabOf({ x: cx - 2.1, y: cy - 0.6, w: 4.2, d: 1.2, r: 0.2 }, SW_TOP, STEM, P, 1), { tone: "hi", crease: "none" });
    const stemB = S(k.slabOf({ x: cx - 0.6, y: cy - 2.1, w: 1.2, d: 4.2, r: 0.2 }, SW_TOP, STEM, P, 1), { tone: "hi", crease: "none" });
    items.push({ d: depth([cx, cy, PT]) + 0.01, svg: housing + window + stemA + stemB });
  } else {
    const plan = { x: key.x0 + 0.9, y: key.y0 + 0.9, w: w * U - 1.8, d: U - 1.8, r: 2 };
    const h = SCULPT[key.r];
    const cap = S(k.slabOf(plan, CAP_Z, h, P, 4, 1.2), { tone: "mid", crease: "faint" });
    const dish = L(k.planOutline(k.insetPlan(plan, 2.4), CAP_Z + h, P, 4), { tone: "faint" });
    let legend = "";
    if (key.label) {
      const tx = key.x0 + 3.6, ty = key.y0 + 6.2;
      legend = k.faceTextSvg(k.topMatrix([tx, ty], CAP_Z + h, P), key.label, { size: key.label.length > 1 ? 2.8 : 3.4, tone: "lo" });
    }
    items.push({ d: depth([key.cx, key.cy, CAP_Z]), svg: cap + dish + legend });
  }
}
items.sort((a, b) => a.d - b.d);
out.push(...items.map((item) => item.svg));

// ---- near walls, then the USB plug and cable outside the right wall
out.push(wall(walls.right), wall(walls.front));
out.push(L(k.planOutline(k.insetPlan(CASE, 3.5), CASE_TOP, P, 8), { tone: "faint" }));
const plugX = CASE.x + CASE.w;
out.push(S(k.slabOf({ x: plugX, y: USB.y - 4, w: 10, d: 8, r: 2 }, ZT, 4, P, 4, 0.4), { tone: "mid" }));
out.push(S(k.slabOf({ x: plugX + 10, y: USB.y - 2.6, w: 7, d: 5.2, r: 2.4 }, ZT + 0.6, 2.8, P, 6), { tone: "mid" }));
const cable = [[plugX + 17, USB.y, ZT + 2], [plugX + 26, USB.y + 2, ZT + 1.6], [plugX + 34, USB.y + 9, ZT - 2], [plugX + 40, USB.y + 22, -3]];
out.push(`<path class="iso-line" data-tone="mid" style="stroke-width:1.6px" d="${k.pathOf(cable.map(at))}"/>`);

const svg = k.figureSvg({
  width: 1200, height: 620,
  label: "Cutaway of a 60% keyboard: keycaps on switches, bare switches on the plate, and the plate removed to show the circuit board with switch footprints, diodes, the microcontroller and the USB-C port.",
  body: out,
  className: "kbd-anatomy",
});
writeFileSync(join(HERE, "keyboard.svg"), svg);
writeFileSync(join(HERE, "iso.css"), k.ISO_CSS);
console.log("wrote keyboard.svg", svg.length, "bytes,", keys.length, "keys");
