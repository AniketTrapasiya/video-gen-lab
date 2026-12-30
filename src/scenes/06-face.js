import { keyframes } from '../util.js';
import { drawFace } from '../lib/face.js';

const E = {
  neutral: { browY: 0, browTilt: 0, eyeOpen: 1, smile: 0, jaw: 0, mouthW: 1, teeth: 0 },
  happy: { browY: -6, browTilt: 0, eyeOpen: 0.8, smile: 1, jaw: 0.15, mouthW: 1.25, teeth: 0.6 },
  surprised: { browY: -28, browTilt: 0, eyeOpen: 1.4, smile: 0, jaw: 0.9, mouthW: 0.6, teeth: 0 },
  sad: { browY: 4, browTilt: -14, eyeOpen: 0.7, smile: -0.8, jaw: 0, mouthW: 0.9, teeth: 0 },
  angry: { browY: 10, browTilt: 18, eyeOpen: 0.75, smile: -0.4, jaw: 0.1, mouthW: 1.05, teeth: 0.4 },
  laugh: { browY: -10, browTilt: -4, eyeOpen: 0.35, smile: 1.2, jaw: 0.8, mouthW: 1.35, teeth: 1 },
};
const TIMELINE = [
  [0, 'neutral'],
  [1.2, 'neutral'],
  [1.8, 'happy'],
  [3.2, 'happy'],
  [3.7, 'surprised'],
  [5, 'surprised'],
  [5.6, 'sad'],
  [7, 'sad'],
  [7.6, 'angry'],
  [9, 'angry'],
  [9.5, 'laugh'],
  [11, 'laugh'],
  [11.6, 'neutral'],
].map(([t, label]) => ({ t, label, ...E[label] }));

export default {
  id: 'face',
  title: '6. Facial expressions',
  duration: 12,
  note: 'Level 6: expressions. A face is ~6 numbers (brow height/tilt, eye openness, smile, jaw, mouth width). Blending between presets plus automatic blinks and gaze makes it feel alive.',
  render(ctx, t, W, H) {
    const f = keyframes(TIMELINE, t);
    drawFace(ctx, W, H, f, t);
    ctx.fillStyle = '#e6edf3';
    ctx.font = 'bold 40px system-ui, sans-serif';
    ctx.textAlign = 'left';
    ctx.fillText(f.label, 40, 70);
  },
};
