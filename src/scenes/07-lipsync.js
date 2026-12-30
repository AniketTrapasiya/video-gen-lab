import { keyframes, clamp, lerp } from '../util.js';
import { drawFace } from '../lib/face.js';
import { textToPhonemes, mouthKeyframes, scheduleSpeech, VISEMES } from '../lib/speech.js';
import { analyseVoice, mouthAt } from '../lib/mouthtrack.js';
import { createDictation } from '../lib/dictate.js';

const SAMPLES = {
  en: 'Hello! I am a face made of code. Watch my lips move with every word I say.',
  hi: 'नमस्ते! मैं कोड से बना एक चेहरा हूँ। देखिए, मेरे होंठ हर शब्द के साथ हिलते हैं।',
  gu: 'નમસ્તે! હું કોડથી બનેલો ચહેરો છું. જુઓ, મારા હોઠ દરેક શબ્દ સાથે હલે છે.',
  mr: 'नमस्कार! मी कोडपासून बनलेला चेहरा आहे. पाहा, माझे ओठ प्रत्येक शब्दासोबत हलतात.',
  ta: 'வணக்கம்! நான் குறியீட்டால் உருவான ஒரு முகம். பாருங்கள், ஒவ்வொரு வார்த்தையுடனும் என் உதடுகள் அசைகின்றன.',
  te: 'నమస్కారం! నేను కోడ్‌తో తయారైన ముఖాన్ని. చూడండి, ప్రతి మాటతో నా పెదవులు కదులుతాయి.',
  ml: 'നമസ്കാരം! ഞാൻ കോഡ് കൊണ്ട് നിർമ്മിച്ച ഒരു മുഖമാണ്. നോക്കൂ, ഓരോ വാക്കിനൊപ്പവും എന്റെ ചുണ്ടുകൾ ചലിക്കുന്നു.',
  kn: 'ನಮಸ್ಕಾರ! ನಾನು ಕೋಡ್‌ನಿಂದ ಮಾಡಿದ ಮುಖ. ನೋಡಿ, ಪ್ರತಿ ಪದದೊಂದಿಗೆ ನನ್ನ ತುಟಿಗಳು ಚಲಿಸುತ್ತವೆ.',
  bn: 'নমস্কার! আমি কোড দিয়ে তৈরি একটি মুখ। দেখুন, প্রতিটি শব্দের সাথে আমার ঠোঁট নড়ে।',
  ur: 'السلام علیکم! میں کوڈ سے بنا ایک چہرہ ہوں۔ دیکھیے، میرے ہونٹ ہر لفظ کے ساتھ ہلتے ہیں۔',
};
// one recommended voice per language, shown at the top of the picker
const FEATURED = ['en_US', 'en_GB', 'hi_IN', 'gu_IN', 'mr_IN', 'ta_IN', 'te_IN', 'ml_IN', 'kn_IN', 'bn_BD', 'ur_PK'];
const DEFAULT_VOICE = 'en_US-lessac-medium';

// mode: 'idle' (nothing loaded yet), 'audio' (TTS or uploaded file, mouth from the audio track),
//       'robot' (offline formant synth, English only), 'mic' (live microphone)
const state = {
  mode: 'idle',
  voice: DEFAULT_VOICE,
  voiceLabel: '',
  text: SAMPLES.en,
  caption: '',
  buffer: null,
  track: null,
  source: null,
  robot: null,
  micStream: null,
  analyser: null,
  live: { ...VISEMES.REST },
  status: 'loading voice…',
};

function stopAll() {
  try {
    state.source?.stop();
  } catch {}
  state.source = null;
  state.robot?.stop?.();
  state.analyser?.disconnect();
  state.analyser = null;
}

// Live microphone: same idea as the offline analysis, computed per frame.
function analyseLive() {
  const a = state.analyser;
  if (!a) return state.live;
  const time = new Float32Array(a.fftSize);
  a.getFloatTimeDomainData(time);
  let rms = 0;
  for (const v of time) rms += v * v;
  rms = Math.sqrt(rms / time.length);
  const freq = new Float32Array(a.frequencyBinCount);
  a.getFloatFrequencyData(freq);
  const hz = a.context.sampleRate / a.fftSize;
  const band = (lo, hi) => {
    let s = 0;
    for (let i = Math.floor(lo / hz); i < Math.min(freq.length, hi / hz); i++) s += Math.pow(10, freq[i] / 10);
    return s;
  };
  const low = band(200, 1000),
    mid = band(1000, 2800),
    high = band(4000, 9000),
    total = low + mid + high + 1e-12;
  const open = clamp((rms - 0.01) * 7),
    wide = clamp((mid / total - 0.15) * 3),
    sib = clamp((high / total - 0.1) * 4);
  const target = {
    jaw: open * (1 - 0.55 * sib),
    mouthW: lerp(0.8, 1.3, wide),
    round: clamp(1 - wide * 1.6) * open,
    teeth: clamp(sib + wide * 0.4) * clamp(open * 4),
    bite: 0,
    tongue: 0,
  };
  for (const k in target) state.live[k] = lerp(state.live[k], target[k], 0.35);
  return state.live;
}

function wrapWords(ctx, words, maxWidth) {
  const lines = [[]];
  for (const w of words) {
    const line = lines[lines.length - 1];
    if (line.length && ctx.measureText([...line, w].join(' ')).width > maxWidth) lines.push([w]);
    else line.push(w);
  }
  return lines;
}

export default {
  id: 'lipsync',
  title: '7. Lip sync',
  note: 'Level 7: lip sync. A neural voice (Piper, offline, 60+ languages) speaks your text; the audio is analysed frame by frame (loudness → jaw, mid-band energy → wide lips, high-band → teeth, low-only → rounded) to build the mouth track, so it works in any language. Upload any voice recording or use the mic too.',
  get duration() {
    if (state.mode === 'audio' && state.buffer) return state.buffer.duration + 0.5;
    if (state.mode === 'robot') return state.robot.phs[state.robot.phs.length - 1].t1 + 0.4;
    if (state.mode === 'mic') return 60;
    return 4;
  },

  mount(el, api) {
    el.innerHTML = `
      <div class="row">
        <select id="ls-voice"><option value="${DEFAULT_VOICE}">English (US), lessac</option></select>
        <input id="ls-text" type="text">
        <button id="ls-dictate" title="Speak to type (voice input)">🎤</button>
        <button id="ls-speak">Speak</button>
      </div>
      <div class="row">
        <label class="file">Upload voice audio <input id="ls-file" type="file" accept="audio/*"></label>
        <button id="ls-mic">Use microphone</button>
        <span id="ls-status" class="stat"></span>
      </div>`;
    const $ = (s) => el.querySelector(s);
    $('#ls-text').value = state.text;
    const setStatus = (msg) => {
      state.status = msg;
      $('#ls-status').textContent = msg;
    };
    const select = $('#ls-voice');

    const speak = async () => {
      state.text = $('#ls-text').value.trim() || state.text;
      state.voice = select.value;
      state.voiceLabel = select.selectedOptions[0]?.textContent || state.voice;
      stopAll();
      if (state.voice === 'robot') {
        const phs = textToPhonemes(state.text);
        state.robot = { phs, frames: mouthKeyframes(phs) };
        state.mode = 'robot';
        setStatus('');
        return api.restart();
      }
      setStatus('Generating voice… (the first use of a voice downloads it, 10–60 s)');
      $('#ls-speak').disabled = true;
      try {
        const res = await fetch('/api/tts', {
          method: 'POST',
          headers: { 'content-type': 'application/json' },
          body: JSON.stringify({ text: state.text, voice: state.voice }),
        });
        if (!res.ok) throw new Error((await res.json().catch(() => ({}))).error || `server returned ${res.status}`);
        const { ac } = api.audio();
        state.buffer = await ac.decodeAudioData(await res.arrayBuffer());
        state.track = analyseVoice(state.buffer);
        state.caption = state.text;
        state.mode = 'audio';
        setStatus('');
        api.restart();
      } catch (e) {
        setStatus(`Voice failed: ${e.message}`);
      } finally {
        $('#ls-speak').disabled = false;
      }
    };

    // swap the sample sentence when the language changes (only if the user hasn't typed their own)
    select.onchange = () => {
      const lang = select.value.slice(0, 2);
      const isSample = Object.values(SAMPLES).includes($('#ls-text').value);
      if (isSample && SAMPLES[lang]) $('#ls-text').value = SAMPLES[lang];
      if (select.value === 'robot') $('#ls-text').value = SAMPLES.en;
      speak();
    };
    $('#ls-speak').onclick = speak;

    // voice input: speak into the mic, the words land in the text box, then the face says them
    const dictation = createDictation({
      getLang: () => {
        const key = select.value === 'robot' ? 'en_US' : select.value;
        return { code: key.slice(0, 2), bcp47: key.slice(0, 5).replace('_', '-') };
      },
      onText: (text) => ($('#ls-text').value = text),
      onStatus: setStatus,
      onDone: (text) => {
        $('#ls-dictate').textContent = '🎤';
        if (text) {
          setStatus('');
          speak();
        }
      },
    });
    $('#ls-dictate').onclick = () => {
      const wasListening = dictation.active;
      dictation.toggle();
      $('#ls-dictate').textContent = wasListening ? '🎤' : '⏹';
    };
    $('#ls-text').onkeydown = (e) => e.key === 'Enter' && speak();

    $('#ls-file').onchange = async (e) => {
      const file = e.target.files[0];
      if (!file) return;
      stopAll();
      setStatus('Analysing audio…');
      const { ac } = api.audio();
      state.buffer = await ac.decodeAudioData(await file.arrayBuffer());
      state.track = analyseVoice(state.buffer);
      state.caption = '';
      state.voiceLabel = file.name;
      state.mode = 'audio';
      setStatus('');
      api.restart();
    };
    $('#ls-mic').onclick = async () => {
      try {
        if (!state.micStream) state.micStream = await navigator.mediaDevices.getUserMedia({ audio: true });
      } catch {
        return setStatus('Microphone blocked: allow mic access from the icon in the address bar, then try again.');
      }
      state.mode = 'mic';
      state.voiceLabel = 'microphone';
      api.restart();
    };

    fetch('/api/voices')
      .then((r) => r.json())
      .then((voices) => {
        const opt = (v) =>
          `<option value="${v.key}">${v.label}, ${v.speaker}${v.quality === 'medium' ? '' : ` (${v.quality})`}</option>`;
        const featured = FEATURED.map(
          (code) =>
            voices.find((v) => v.key === DEFAULT_VOICE && code === 'en_US') ||
            voices.find((v) => v.language === code && v.quality === 'medium') ||
            voices.find((v) => v.language === code),
        ).filter(Boolean);
        select.innerHTML =
          `<optgroup label="Recommended">${featured.map(opt).join('')}</optgroup>` +
          `<optgroup label="All voices">${voices.map(opt).join('')}</optgroup>` +
          `<optgroup label="Offline synth"><option value="robot">Robot (formant synth, English only)</option></optgroup>`;
        select.value = state.voice;
      })
      .catch(() => setStatus('Voice list unavailable: is the Node server running?'))
      .finally(() => {
        if (state.mode === 'idle') speak();
      });
  },

  start({ ac, out, startAt }) {
    stopAll();
    if (state.mode === 'robot') {
      state.robot.stop = scheduleSpeech(ac, out, state.robot.phs, startAt);
    } else if (state.mode === 'audio' && state.buffer) {
      const src = ac.createBufferSource();
      src.buffer = state.buffer;
      src.connect(out);
      src.start(startAt);
      state.source = src;
    } else if (state.mode === 'mic' && state.micStream) {
      const analyser = ac.createAnalyser();
      analyser.fftSize = 2048;
      analyser.smoothingTimeConstant = 0.5;
      // analyse only; playing the mic back through the speakers would cause feedback
      ac.createMediaStreamSource(state.micStream).connect(analyser);
      state.analyser = analyser;
    }
  },
  stop: stopAll,

  // the audio for MP4 export, rendered offline so it lines up with frame-exact video
  async renderAudio() {
    if (state.mode === 'audio') return state.buffer;
    if (state.mode === 'robot') {
      const ac = new OfflineAudioContext(1, Math.ceil(this.duration * 48000), 48000);
      scheduleSpeech(ac, ac.destination, state.robot.phs, 0);
      return ac.startRendering();
    }
    return null;
  },
  get exportable() {
    return state.mode !== 'mic';
  },
  // Export workers load this module fresh, so the face's state travels to them as plain data.
  snapshot() {
    const { mode, text, caption, voiceLabel, track, status } = state;
    return {
      mode,
      text,
      caption,
      voiceLabel,
      track,
      status,
      robot: state.robot && { phs: state.robot.phs, frames: state.robot.frames },
    };
  },
  restore(snapshot) {
    Object.assign(state, snapshot);
  },

  render(ctx, t, W, H) {
    let mouth = VISEMES.REST,
      progress = 0;
    if (state.mode === 'audio' && state.track) {
      mouth = mouthAt(state.track, t);
      progress = mouth.progress;
    } else if (state.mode === 'robot') {
      mouth = keyframes(state.robot.frames, t);
      progress = t / this.duration;
    } else if (state.mode === 'mic') {
      mouth = analyseLive();
    }
    drawFace(ctx, W, H, { ...mouth, browY: -mouth.jaw * 8, smile: 0.15 }, t);

    ctx.textAlign = 'left';
    ctx.fillStyle = '#e6edf3';
    ctx.font = 'bold 30px system-ui, sans-serif';
    ctx.fillText(
      state.mode === 'idle' ? state.status : state.mode === 'robot' ? 'robot voice' : state.voiceLabel,
      40,
      60,
    );

    // subtitles: words light up as the share of spoken audio passes them
    const caption = state.mode === 'robot' ? state.text : state.mode === 'audio' ? state.caption : '';
    if (caption) {
      ctx.font = '30px system-ui, "Noto Sans", sans-serif';
      const words = caption.split(/\s+/);
      const said = Math.round(progress * words.length);
      const lines = wrapWords(ctx, words, W - 120);
      let index = 0;
      lines.forEach((line, li) => {
        const y = H - 40 - (lines.length - 1 - li) * 40;
        let x = (W - ctx.measureText(line.join(' ')).width) / 2;
        for (const w of line) {
          ctx.fillStyle = index++ < said ? '#ffd166' : 'rgba(230,237,243,0.5)';
          ctx.fillText(w, x, y);
          x += ctx.measureText(w + ' ').width;
        }
      });
    }
  },
};
