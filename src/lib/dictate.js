// Voice → text. Uses the browser's speech recognition when it works; if it is unavailable
// (common on Linux Chrome: "network" error), records the mic and sends it to the offline Vosk recognizer on the server.

const OFFLINE_LANGS = { en: 'English', hi: 'Hindi', gu: 'Gujarati', te: 'Telugu' };
let browserBroken = false;

async function toPcm16k(blob) {
  const ac = new AudioContext();
  const buf = await ac.decodeAudioData(await blob.arrayBuffer());
  ac.close();
  const oac = new OfflineAudioContext(1, Math.ceil(buf.duration * 16000), 16000);
  const src = oac.createBufferSource();
  src.buffer = buf;
  src.connect(oac.destination);
  src.start();
  const f = (await oac.startRendering()).getChannelData(0);
  const out = new Int16Array(f.length);
  for (let i = 0; i < f.length; i++) out[i] = Math.max(-1, Math.min(1, f[i])) * 32767;
  return out.buffer;
}

// getLang() → { code: 'hi', bcp47: 'hi-IN' }; onText(partial or final text); onDone(final text or null)
export function createDictation({ getLang, onText, onStatus, onDone }) {
  let active = null;

  function startBrowser(SR) {
    const rec = new SR();
    rec.lang = getLang().bcp47;
    rec.interimResults = true;
    rec.continuous = false;
    let finalText = '',
      heard = '',
      fallback = false,
      handled = false,
      stoppedByUser = false;
    rec.onresult = (e) => {
      let interim = '';
      finalText = '';
      for (const r of e.results) r.isFinal ? (finalText += r[0].transcript) : (interim += r[0].transcript);
      heard = (finalText + interim).trim();
      onText(heard);
    };
    rec.onerror = (e) => {
      handled = true;
      if (e.error === 'not-allowed')
        onStatus('Microphone blocked: allow mic access from the icon in the address bar, then try again.');
      else if (e.error === 'no-speech') onStatus("Didn't hear anything. Click 🎤 and speak.");
      else if (e.error !== 'aborted') {
        fallback = true;
        browserBroken = true;
      }
    };
    rec.onend = () => {
      active = null;
      // some browsers (Chrome on Linux, Chromium builds) end silently with no result and no error
      if (!heard && !handled && !stoppedByUser) {
        fallback = true;
        browserBroken = true;
      }
      if (fallback) {
        onStatus('Browser speech recognition is unavailable here, switching to the offline recognizer…');
        return startOffline();
      }
      if (!heard && stoppedByUser) onStatus('');
      onDone((finalText || heard).trim() || null);
    };
    rec.start();
    active = {
      stop: () => {
        stoppedByUser = true;
        rec.stop();
      },
    };
    onStatus('Listening… speak now');
  }

  async function startOffline() {
    const { code } = getLang();
    if (!OFFLINE_LANGS[code]) {
      onStatus(
        `Offline dictation supports ${Object.values(OFFLINE_LANGS).join(', ')}. Pick one of those languages, or type the text.`,
      );
      return onDone(null);
    }
    let stream;
    try {
      stream = await navigator.mediaDevices.getUserMedia({ audio: true });
    } catch {
      onStatus('Microphone blocked: allow mic access from the icon in the address bar, then try again.');
      return onDone(null);
    }
    const mr = new MediaRecorder(stream);
    const chunks = [];
    mr.ondataavailable = (e) => e.data.size && chunks.push(e.data);
    const limit = setTimeout(() => mr.state === 'recording' && mr.stop(), 20000);
    mr.onstop = async () => {
      clearTimeout(limit);
      stream.getTracks().forEach((t) => t.stop());
      active = null;
      onStatus(`Recognizing ${OFFLINE_LANGS[code]}… (the first use downloads a 40–110 MB model)`);
      try {
        const res = await fetch(`/api/stt?lang=${code}`, { method: 'POST', body: await toPcm16k(new Blob(chunks)) });
        const data = await res.json();
        if (!res.ok) throw new Error(data.error);
        if (!data.text) onStatus("Didn't catch that. Click 🎤 and try again.");
        else onText(data.text);
        onDone(data.text || null);
      } catch (e) {
        onStatus(`Recognition failed: ${e.message}`);
        onDone(null);
      }
    };
    mr.start();
    active = { stop: () => mr.stop() };
    onStatus(`Listening (offline, ${OFFLINE_LANGS[code]})… click ⏹ when you finish`);
  }

  return {
    toggle() {
      if (active) return active.stop();
      const SR = window.SpeechRecognition || window.webkitSpeechRecognition;
      return SR && !browserBroken ? startBrowser(SR) : startOffline();
    },
    get active() {
      return !!active;
    },
  };
}
