// A stand-in for CanvasRenderingContext2D that records every call and property write.
// Two renders are identical exactly when their logs are identical.

const plain = (value) => (value !== null && typeof value === 'object' ? '[object]' : value);

export function recordingContext(width = 1280, height = 720) {
  const calls = [];
  const state = {
    canvas: { width, height },
    lineWidth: 1,
    globalAlpha: 1,
    font: '10px sans-serif',
    fillStyle: '#000',
    strokeStyle: '#000',
  };
  const gradient = () => ({ addColorStop: (...args) => calls.push(['addColorStop', ...args]) });
  const ctx = new Proxy(state, {
    get(target, prop) {
      if (prop in target) return target[prop];
      if (prop === 'measureText') {
        return (text) => {
          calls.push(['measureText', text]);
          return { width: String(text).length * 10 };
        };
      }
      if (/^create\w+Gradient$/.test(String(prop))) {
        return (...args) => {
          calls.push([prop, ...args]);
          return gradient();
        };
      }
      return (...args) => {
        calls.push([prop, ...args.map(plain)]);
      };
    },
    set(target, prop, value) {
      calls.push(['set', prop, plain(value)]);
      target[prop] = value;
      return true;
    },
  });
  return { ctx, calls };
}
