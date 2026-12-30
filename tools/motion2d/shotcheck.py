"""Shot-plan check before rendering ("slideshow risk"). Idea from OpenMontage's slideshow_risk
gate, re-implemented and extended with our docs/shorts-rules.md.

A plan is a JSON list of shots:
  {"t": 0.0, "dur": 3.2, "pic": "hook", "size": "close|medium|wide|extreme-wide",
   "intent": "what the viewer must understand from this shot",
   "motion": "what moves (camera push, figures run, rain...)", "text": "on-screen text, if any"}

    python3 tools/motion2d/shotcheck.py plan.json      # prints problems, exit code 1 when it fails

Score 0-5 (higher = more slideshow-like). Fails at 3.0 or above, or on any hard rule.
"""
import json
import sys

SIZES = ('extreme-close', 'close', 'medium', 'wide', 'extreme-wide')
STILL_WORDS = ('none', 'static', 'still', '')
VAGUE = ('cinematic', 'epic', 'beautiful', 'nice shot', 'establishing')


def check(plan, total=None):
    hard, soft = [], []
    score = 0.0
    if not plan:
        return 5.0, ['empty plan'], []
    # hard rules from shorts-rules.md
    first = plan[0]
    if first.get('t', 0) > 0.01:
        hard.append('the film does not start at 0 s')
    if (first.get('motion') or '').strip().lower() in STILL_WORDS:
        hard.append('frame 1 does not move (shorts rule: frame 1 moves)')
    if not first.get('text'):
        hard.append('no premise caption on the first shot (shorts rule 2)')
    for i, s in enumerate(plan):
        tag = f"shot {i + 1} ({s.get('pic', '?')}, {s.get('t', 0):.1f}s)"
        if not (s.get('intent') or '').strip():
            hard.append(f'{tag}: no intent (what must the viewer understand?)')
        if s.get('size') not in SIZES:
            soft.append(f'{tag}: no shot size')
        mot = (s.get('motion') or '').strip().lower()
        if mot in STILL_WORDS and s.get('dur', 0) > 2.0:
            hard.append(f'{tag}: still for {s["dur"]:.1f}s (nothing may sit still over ~2 s)')
        if any(v in (s.get('intent') or '').lower() for v in VAGUE):
            soft.append(f'{tag}: vague intent ("{s["intent"]}") - say what the viewer learns')
        if s.get('dur', 0) > 6:
            soft.append(f'{tag}: {s["dur"]:.1f}s on one picture - split it or add a second angle')
    # repetition: same picture or same size three times in a row
    for i in range(2, len(plan)):
        if plan[i].get('pic') == plan[i - 1].get('pic') == plan[i - 2].get('pic'):
            soft.append(f'shots {i - 1}-{i + 1}: same picture three times in a row')
        if plan[i].get('size') and plan[i].get('size') == plan[i - 1].get('size') == plan[i - 2].get('size'):
            soft.append(f'shots {i - 1}-{i + 1}: same shot size three times in a row ({plan[i]["size"]})')
    # how much of the film has figure / character movement (not only a camera push)?
    dur = sum(s.get('dur', 0) for s in plan) or 1
    moving = sum(s.get('dur', 0) for s in plan if any(k in (s.get('motion') or '').lower()
                 for k in ('walk', 'run', 'fight', 'sword', 'jump', 'figure', 'character', 'mocap', 'turn', 'fall')))
    share = moving / dur
    if share < .2:
        soft.append(f'only {share:.0%} of the film has figures moving; the rest is camera moves over stills')
    score += min(2.0, len(hard) * .7) + min(2.0, len(soft) * .35) + (1.0 - min(1.0, share / .4))
    return round(min(5.0, score), 2), hard, soft


def main():
    plan = json.load(open(sys.argv[1]))
    score, hard, soft = check(plan)
    for h in hard:
        print('FAIL  ', h)
    for s in soft:
        print('warn  ', s)
    ok = score < 3.0 and not hard
    print(f'slideshow risk {score}/5 -> {"PASS" if ok else "FAIL"}')
    sys.exit(0 if ok else 1)


if __name__ == '__main__':
    main()
