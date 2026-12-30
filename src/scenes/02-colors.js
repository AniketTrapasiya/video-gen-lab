import { lerpColor, rgb, smooth, rng } from '../util.js';

// Sky palettes: [top, horizon]
const PHASES = [
  { name: 'Dawn', top: [40, 40, 90], bottom: [250, 160, 120] },
  { name: 'Day', top: [60, 130, 230], bottom: [180, 220, 255] },
  { name: 'Sunset', top: [70, 40, 110], bottom: [255, 120, 60] },
  { name: 'Night', top: [5, 8, 25], bottom: [20, 30, 70] },
];

const rand = rng(7);
const STARS = Array.from({ length: 160 }, () => [rand(), rand() * 0.7, rand() * 1.5 + 0.5]);

export default {
  id: 'colors',
  title: '2. Color changes',
  duration: 12,
  note: 'Level 2: day → night. Colors are interpolated between keyframes; the sun and stars are driven by the same clock.',
  render(ctx, t, W, H) {
    const cycle = (t / this.duration) * PHASES.length;
    const i = Math.floor(cycle) % PHASES.length;
    const k = smooth(cycle - Math.floor(cycle));
    const a = PHASES[i],
      b = PHASES[(i + 1) % PHASES.length];
    const top = lerpColor(a.top, b.top, k);
    const bottom = lerpColor(a.bottom, b.bottom, k);

    const sky = ctx.createLinearGradient(0, 0, 0, H);
    sky.addColorStop(0, rgb(top));
    sky.addColorStop(1, rgb(bottom));
    ctx.fillStyle = sky;
    ctx.fillRect(0, 0, W, H);

    // stars fade in at night
    const night = i === 3 ? 1 - k * 0.8 : i === 2 ? k : 0;
    ctx.fillStyle = `rgba(255,255,255,${night})`;
    for (const [x, y, s] of STARS) {
      const twinkle = 0.6 + 0.4 * Math.sin(t * 3 + x * 50);
      ctx.globalAlpha = night * twinkle;
      ctx.beginPath();
      ctx.arc(x * W, y * H, s, 0, Math.PI * 2);
      ctx.fill();
    }
    ctx.globalAlpha = 1;

    // sun arcs across the first 3 phases, moon during night
    const sunP = Math.min(cycle / 3, 1);
    const ang = Math.PI * (1 - sunP);
    const sx = W / 2 + Math.cos(ang) * W * 0.42;
    const sy = H * 0.8 - Math.sin(ang) * H * 0.6;
    const sunColor = lerpColor([255, 230, 150], [255, 140, 60], sunP);
    const glow = ctx.createRadialGradient(sx, sy, 10, sx, sy, 160);
    glow.addColorStop(0, rgb(sunColor, 0.8));
    glow.addColorStop(1, rgb(sunColor, 0));
    ctx.fillStyle = glow;
    ctx.fillRect(0, 0, W, H);
    ctx.fillStyle = rgb(sunColor);
    ctx.beginPath();
    ctx.arc(sx, sy, 50, 0, Math.PI * 2);
    ctx.fill();

    // hills
    const hill = lerpColor(lerpColor([40, 90, 50], [10, 20, 25], i === 3 ? 1 : i === 2 ? k : 0), [0, 0, 0], 0);
    ctx.fillStyle = rgb(hill);
    ctx.beginPath();
    ctx.moveTo(0, H);
    for (let x = 0; x <= W; x += 10) ctx.lineTo(x, H * 0.78 + Math.sin(x * 0.006) * 30 + Math.sin(x * 0.017) * 12);
    ctx.lineTo(W, H);
    ctx.fill();

    ctx.fillStyle = 'rgba(255,255,255,0.85)';
    ctx.font = 'bold 36px system-ui, sans-serif';
    ctx.fillText(k < 0.5 ? a.name : b.name, 40, 60);
  },
};
