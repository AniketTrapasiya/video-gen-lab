import { easeOutCubic, clamp } from '../util.js';

export default {
  id: 'numbers',
  title: '1. Numbers changing',
  duration: 6,
  note: 'Level 1: a counter. Every frame is a pure function of time t, so there is nothing to "film". We just evaluate f(t).',
  render(ctx, t, W, H) {
    ctx.fillStyle = '#0b0f1a';
    ctx.fillRect(0, 0, W, H);

    const p = clamp(t / 5);
    const value = easeOutCubic(p) * 100;
    const n = Math.floor(value);
    const sinceChange = value - n; // 0 right after the digit changes
    const scale = p >= 1 ? 1 : 1 + 0.12 * Math.pow(1 - sinceChange, 4);

    // progress ring
    const cx = W / 2,
      cy = H / 2,
      r = 230;
    ctx.lineWidth = 18;
    ctx.lineCap = 'round';
    ctx.strokeStyle = '#1c2333';
    ctx.beginPath();
    ctx.arc(cx, cy, r, 0, Math.PI * 2);
    ctx.stroke();
    const grad = ctx.createLinearGradient(cx - r, cy - r, cx + r, cy + r);
    grad.addColorStop(0, '#58a6ff');
    grad.addColorStop(1, '#bc8cff');
    ctx.strokeStyle = grad;
    ctx.beginPath();
    ctx.arc(cx, cy, r, -Math.PI / 2, -Math.PI / 2 + Math.PI * 2 * (value / 100));
    ctx.stroke();

    ctx.save();
    ctx.translate(cx, cy);
    ctx.scale(scale, scale);
    ctx.fillStyle = '#e6edf3';
    ctx.font = 'bold 200px system-ui, sans-serif';
    ctx.textAlign = 'center';
    ctx.textBaseline = 'middle';
    ctx.fillText(String(n), 0, 0);
    ctx.restore();

    ctx.fillStyle = '#8b949e';
    ctx.font = '28px system-ui, sans-serif';
    ctx.textAlign = 'center';
    ctx.fillText(p >= 1 ? 'done' : 'counting…', cx, cy + 150);
  },
};
