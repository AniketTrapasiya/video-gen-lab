"""English version of jhalkari.py: same pictures, English narration (Katha verse 06).
Story loop (docs/shorts-rules.md, 30 Dec): stakes = the real queen's life (line 1); question = who rode out as the queen, and is it true (0, 1); head fake = the papers of the time never mention a fake queen (20, real); re-hooks = lines 1, 11, 16, 20, 23."""
import os, runpy
_HI = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'old-scripts', 'jhalkari-before-loop.py'))['LINES']   # 30 Dec: the Hindi story gained a line; the English text matches the line list before it
LANG, PICS = 'en', 'jhalkari'
EP, TITLE, NEXT = 'Full Story', 'Jhalkari Bai', 'Next story: Kailasa Temple'
HOOK = 'Dressed as queen\\NWho was she?'
CTA = 'Follow for the next story'
ASK = 'Do you believe the disguise?|Tell us in the comments'
CARDS = {}
KEYS = {'Queen', 'false', 'puzzle', 'cannons', 'names', 'novel', 'fake', 'queen', 'report', 'trapped', 'escaped', 'Jhalkari'}
TITLES = [('puzzle', 'A puzzle', 'slide'), ('trapped', 'The queen was trapped', 'punch'), ('camp', 'Into the enemy camp', 'punch'), ('fake', 'No fake queen?', 'slide')]
TARGET = 105
TEXT = [
 "Who faced the British dressed as the Queen of Jhansi? And is it even true?",
 "People say, Jhalkari Bai. But this story has a puzzle.",
 "Eighteen fifty eight. Lakshmibai, the Queen of Jhansi, was at war with the British. They had refused to accept her adopted son as heir.",
 "In March, General Hugh Rose's army surrounded Jhansi. For days, shells rained down. The wall would break, and people would rebuild it.",
 "General Rose wrote one special thing in his report.",
 "The women of Jhansi were seen working at the cannons, and carrying shells and gunpowder.",
 "This is a paper from that very time. But it does not name those women.",
 "Tatya Tope came with about twenty thousand men. But near the Betwa river, he was defeated.",
 "On April third, the British broke into the city, with ladders and through the broken wall.",
 "The queen was trapped in the fort. Now, how could she get out?",
 "This is where the story begins, the one people have been telling ever since.",
 "Legend says Jhalkari came from Bhojla village near Jhansi, from a simple Kori family.",
 "It is said she looked like the queen, and was part of the women's troop.",
 "Her husband Pooran, it is said, fired the cannons of Jhansi.",
 "On the night of April fourth, the queen escaped the fort. Now the British would give chase.",
 "Legend says Jhalkari then dressed like the queen, and rode straight to the British camp.",
 "In the story, soldiers asked, who are you? She said, the Queen of Jhansi. So the real queen could get far away.",
 "Then she was recognised. Some say she died right there. Some say she was let go.",
 "Now look at the papers from that time. The report tells how the queen escaped.",
 "Horsemen chased her. At Bhander, they even found the queen's unfinished breakfast. But no mention of a fake queen.",
 "Vishnubhat Godse, who was in Jhansi in those days, wrote that a maid also left with the queen.",
 "The disguise story is in a novel by Vrindavan Lal Verma. It was printed about eighty eight years later.",
 "So is it false? We cannot say for sure. The report has women, but not their names.",
 "The Kori community kept Jhalkari's memory alive. In two thousand one, India released a postage stamp for her.",
 "There is a statue of her in Bhopal. A name missing from the report, but remembered by the people.",
 "Do you think Jhalkari really rode out as the queen? Tell us in the comments.",
]
assert len(TEXT) == len(_HI)
LINES = [(t,) + tuple(h[1:]) for t, h in zip(TEXT, _HI) if t is not None]     # None = line cut (25 Dec), English only
LINES.insert(1, ('If the real queen was caught, it was all over. So did someone else ride out in her place?', [(LINES[9][1][0][0], ''), (LINES[15][1][0][0], '')], 'tense', True))
