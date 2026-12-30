"""Render note events through a SoundFont with the system libfluidsynth (ctypes, no extra packages).

    from fsynth import Band
    b = Band('audio-lib/GeneralUser-GS.sf2', sr=48000)
    b.prog(0, 45)                         # channel 0 = pizzicato strings (GM program numbers, 0-based)
    b.note(0, 60, t=0.0, d=0.2, v=90)    # channel, midi key, start s, length s, velocity
    b.bend(1, t=1.0, val=-8192)           # pitch bend -8192..8191 (default range +-2 semitones; see bend_range)
    b.cc(0, 7, 100, t=0)                  # controller (7 volume, 10 pan, 11 expression, 91 reverb)
    audio = b.render(seconds)            # numpy float32 array (n, 2)
Channel 9 is GM percussion (key 36 kick, 38 snare, 49 crash, 58 vibraslap, 73/74 guiro, 75 claves, 76/77 woodblock).
"""
import ctypes, ctypes.util, wave
import numpy as np

_lib = ctypes.CDLL(ctypes.util.find_library('fluidsynth') or 'libfluidsynth.so.3')
_lib.new_fluid_settings.restype = ctypes.c_void_p
_lib.new_fluid_synth.restype = ctypes.c_void_p
_lib.new_fluid_synth.argtypes = [ctypes.c_void_p]
_lib.fluid_settings_setnum.argtypes = [ctypes.c_void_p, ctypes.c_char_p, ctypes.c_double]
_lib.fluid_settings_setint.argtypes = [ctypes.c_void_p, ctypes.c_char_p, ctypes.c_int]
_lib.fluid_synth_sfload.argtypes = [ctypes.c_void_p, ctypes.c_char_p, ctypes.c_int]
for f in ('fluid_synth_program_change', 'fluid_synth_noteoff', 'fluid_synth_pitch_bend', 'fluid_synth_pitch_wheel_sens'):
    getattr(_lib, f).argtypes = [ctypes.c_void_p, ctypes.c_int, ctypes.c_int]
_lib.fluid_synth_noteon.argtypes = [ctypes.c_void_p, ctypes.c_int, ctypes.c_int, ctypes.c_int]
_lib.fluid_synth_cc.argtypes = [ctypes.c_void_p, ctypes.c_int, ctypes.c_int, ctypes.c_int]
_lib.fluid_synth_bank_select.argtypes = [ctypes.c_void_p, ctypes.c_int, ctypes.c_int]
_lib.fluid_synth_write_float.argtypes = [ctypes.c_void_p, ctypes.c_int, ctypes.c_void_p, ctypes.c_int, ctypes.c_int,
                                         ctypes.c_void_p, ctypes.c_int, ctypes.c_int]
_lib.delete_fluid_synth.argtypes = [ctypes.c_void_p]
_lib.delete_fluid_settings.argtypes = [ctypes.c_void_p]


class Band:
    def __init__(self, sf2, sr=48000, gain=0.5, reverb=True):
        self.sr = sr
        self.settings = _lib.new_fluid_settings()
        _lib.fluid_settings_setnum(self.settings, b'synth.sample-rate', float(sr))
        _lib.fluid_settings_setnum(self.settings, b'synth.gain', gain)
        _lib.fluid_settings_setint(self.settings, b'synth.polyphony', 512)
        _lib.fluid_settings_setint(self.settings, b'synth.reverb.active', 1 if reverb else 0)
        _lib.fluid_settings_setint(self.settings, b'synth.chorus.active', 0)
        self.synth = _lib.new_fluid_synth(self.settings)
        if _lib.fluid_synth_sfload(self.synth, sf2.encode(), 1) < 0:
            raise RuntimeError('cannot load ' + sf2)
        self.ev = []  # (t, order, fn, args)

    def _at(self, t, fn, *a, order=1):
        self.ev.append((max(0.0, t), order, len(self.ev), fn, a))

    def prog(self, ch, program, t=0.0, bank=0):
        if bank:
            self._at(t, _lib.fluid_synth_bank_select, ch, bank, order=0)
        self._at(t, _lib.fluid_synth_program_change, ch, program, order=0)

    def bend_range(self, ch, semis, t=0.0):
        self._at(t, _lib.fluid_synth_pitch_wheel_sens, ch, semis, order=0)

    def cc(self, ch, num, val, t=0.0):
        self._at(t, _lib.fluid_synth_cc, ch, num, int(val), order=0)

    def bend(self, ch, t, val):
        self._at(t, _lib.fluid_synth_pitch_bend, ch, int(max(0, min(16383, val + 8192))))

    def glide(self, ch, t0, t1, a, b, steps=40):
        """Pitch bend sweep from a to b (-8192..8191) between t0 and t1."""
        for i in range(steps + 1):
            k = i / steps
            self.bend(ch, t0 + (t1 - t0) * k, a + (b - a) * k)

    def note(self, ch, key, t, d, v=90):
        if key is None:
            return
        self._at(t, _lib.fluid_synth_noteon, ch, int(key), int(max(1, min(127, v))), order=2)
        self._at(t + d, _lib.fluid_synth_noteoff, ch, int(key), order=0)

    def render(self, seconds):
        n = int(seconds * self.sr)
        out = np.zeros((n, 2), np.float32)
        ev = sorted(self.ev, key=lambda e: (e[0], e[1], e[2]))
        pos, i, block = 0, 0, 512
        while pos < n:
            while i < len(ev) and int(ev[i][0] * self.sr) <= pos:
                ev[i][3](self.synth, *ev[i][4]); i += 1
            nxt = int(ev[i][0] * self.sr) if i < len(ev) else n
            m = max(1, min(block, nxt - pos, n - pos))
            buf = np.zeros((m, 2), np.float32)
            p = buf.ctypes.data
            _lib.fluid_synth_write_float(self.synth, m, p, 0, 2, p, 1, 2)
            out[pos:pos + m] = buf
            pos += m
        return out

    def close(self):
        _lib.delete_fluid_synth(self.synth)
        _lib.delete_fluid_settings(self.settings)


def write_wav(path, audio, sr=48000):
    a = np.clip(audio, -1, 1)
    with wave.open(path, 'wb') as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr)
        w.writeframes((a * 32767).astype('<i2').tobytes())
