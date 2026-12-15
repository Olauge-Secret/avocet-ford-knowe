from .pipeline import Draft, StagePlan, Step

ACTIVE_PLAN = StagePlan(
    drafts=(
        # one plain draft: with a single draft the draft select, the critique and the merge do not run
        Draft(start='plain', model='gpt-6.2-sol', effort='high'),
    ),
    steps=(
        Step(rewrites=(('gpt-6.2-sol', 'xhigh'),), focus=('materials', 'shape'), fallback=('gpt-6.2-sol', 'high'), info=('gate',)),
        Step(rewrites=(('gpt-6-astra', 'high'),), focus=('materials', 'shape'), fallback=('gpt-6.2-sol', 'xhigh'), info=('gate',)),
        Step(rewrites=(('gpt-6.2-sol', 'xhigh'),), fallback=('gpt-6.2-sol', 'high'), info=('gate',)),
        Step(rewrites=(('gpt-6.2-sol', 'xhigh'),), fallback=('gpt-6.2-sol', 'high'), info=('gate',)),
        Step(rewrites=(('gpt-6-astra', 'high'),), fallback=('gpt-6.2-sol', 'xhigh'), info=('gate',)),
        Step(rewrites=(('gpt-6.2-sol', 'max'),), fallback=('gpt-6.2-sol', 'xhigh'), info=('gate',), nudge=' Before anything else, compare the reference photo with the current model for small visible details that the model leaves out or simplifies, and add or sharpen the most visible of them, keeping the overall shape, proportions, pose and colours as they are.'),
        Step(rewrites=(('gpt-6-astra', 'high'),), fallback=('gpt-6.2-sol', 'xhigh'), info=('gate',), nudge=' Before anything else, compare the reference photo with the current model for small visible details that the model leaves out or simplifies, and add or sharpen the most visible of them, keeping the overall shape, proportions, pose and colours as they are.'),
        Step(rewrites=(('gpt-6.2-sol', 'xhigh'),), fallback=('gpt-6.2-sol', 'high'), info=('gate',), nudge=' Before anything else, compare the reference photo with the current model for small visible details that the model leaves out or simplifies, and add or sharpen the most visible of them, keeping the overall shape, proportions, pose and colours as they are.'),
        Step(rewrites=(('gpt-6.2-sol', 'xhigh'),), fallback=('gpt-6.2-sol', 'high'), info=('gate',), nudge=' Before anything else, compare the reference photo with the current model for small visible details that the model leaves out or simplifies, and add or sharpen the most visible of them, keeping the overall shape, proportions, pose and colours as they are.'),
        Step(rewrites=(('gpt-6.2-sol', 'xhigh'),), fallback=('gpt-6.2-sol', 'high'), info=('gate',), nudge=' Before anything else, compare the reference photo with the current model for small visible details that the model leaves out or simplifies, and add or sharpen the most visible of them, keeping the overall shape, proportions, pose and colours as they are.'),
        Step(rewrites=(('gpt-6.2-sol', 'xhigh'),), fallback=('gpt-6.2-sol', 'high'), info=('gate',), nudge=' Before anything else, compare the reference photo with the current model for small visible details that the model leaves out or simplifies, and add or sharpen the most visible of them, keeping the overall shape, proportions, pose and colours as they are.'),
        Step(rewrites=(('gpt-6.2-sol', 'xhigh'),), fallback=('gpt-6.2-sol', 'high'), patch=True, info=('gate',), nudge=' Before anything else, compare the reference photo with the current model for small visible details that the model leaves out or simplifies, and add or sharpen the most visible of them, keeping the overall shape, proportions, pose and colours as they are.'),
        Step(rewrites=(('gpt-6.2-sol', 'xhigh'),), fallback=('gpt-6.2-sol', 'high'), patch=True, info=('gate',), nudge=' Before anything else, compare the reference photo with the current model for small visible details that the model leaves out or simplifies, and add or sharpen the most visible of them, keeping the overall shape, proportions, pose and colours as they are.'),
        # rounds 14-17: four more patch rounds, each kept only if the left front view judges it no worse
        Step(rewrites=(('gpt-6.2-sol', 'xhigh'),), fallback=('gpt-6.2-sol', 'high'), patch=True, info=('gate',), gate_views=1, nudge=' Before anything else, compare the reference photo with the current model for small visible details that the model leaves out or simplifies, and add or sharpen the most visible of them, keeping the overall shape, proportions, pose and colours as they are.'),
        Step(rewrites=(('gpt-6.2-sol', 'xhigh'),), fallback=('gpt-6.2-sol', 'high'), patch=True, info=('gate',), gate_views=1, nudge=' Before anything else, compare the reference photo with the current model for small visible details that the model leaves out or simplifies, and add or sharpen the most visible of them, keeping the overall shape, proportions, pose and colours as they are.'),
        Step(rewrites=(('gpt-6.2-sol', 'xhigh'),), fallback=('gpt-6.2-sol', 'high'), patch=True, info=('gate',), gate_views=1, nudge=' Before anything else, compare the reference photo with the current model for small visible details that the model leaves out or simplifies, and add or sharpen the most visible of them, keeping the overall shape, proportions, pose and colours as they are.'),
        Step(rewrites=(('gpt-6.2-sol', 'xhigh'),), fallback=('gpt-6.2-sol', 'high'), patch=True, info=('gate',), gate_views=1, nudge=' Before anything else, compare the reference photo with the current model for small visible details that the model leaves out or simplifies, and add or sharpen the most visible of them, keeping the overall shape, proportions, pose and colours as they are.'),
    ),
    draft_keep=1,
    fill=0.999,
    render_cap=76,
    keep_dark=True,
)


# rounds 3 and 5: a short guide to which differences from the photo matter most
from dataclasses import replace as _replace
from .prompts import PLAYBOOK as _PLAYBOOK
ACTIVE_PLAN = _replace(ACTIVE_PLAN, steps=tuple(_replace(step, nudge=step.nudge + _PLAYBOOK) if index in (2, 4) else step
                                               for index, step in enumerate(ACTIVE_PLAN.steps)))


# rounds 18-19: two more patch rounds after round 17, as rounds 14-17 (detail nudge, left-only gate); each runs only while its
# rewrite and gate ask fit the budget at their worst case with the end reserve and two calls kept (pipeline.run_tail); the
# planner does not see them, so rounds 1-17 are planned and run as before
ACTIVE_PLAN = _replace(ACTIVE_PLAN, tail=(ACTIVE_PLAN.steps[-1],) * 2)

# la (port_la.py): rounds 7 and 9 as gpt-6.2-astra high SEARCH/REPLACE detail edits that keep every part; no Sol fallback
_LA_NUDGE = ' This is a careful edit, not a rebuild: never remove, merge or simplify any part the module has now; every part that exists before this edit must still exist after it. Fix the details part by part where the module differs from the photo (small part shapes, edges and rims, holes, joints, trims, text and surface detail), each with a small SEARCH/REPLACE edit.'
_LA = list(ACTIVE_PLAN.steps)
for _i in (6, 8):
    assert _LA[_i].rewrites and _LA[_i].nudge, _i
    _LA[_i] = _replace(_LA[_i], rewrites=(("gpt-6.2-astra", "high"),), fallback=None, patch=True,
                       nudge=_LA_NUDGE + _LA[_i].nudge)
ACTIVE_PLAN = _replace(ACTIVE_PLAN, steps=tuple(_LA))

# p14 (port_p14.py, user order 12-13): plan 14 rounds instead of 17; budget-only tail kept
_P14 = 14
assert len(ACTIVE_PLAN.steps) >= _P14
ACTIVE_PLAN = _replace(ACTIVE_PLAN, steps=ACTIVE_PLAN.steps[:_P14])

# Rounds 2 and 5 fixed at Sol xhigh, not gpt-6-astra (user order 12-13)
_R25 = list(ACTIVE_PLAN.steps)
for _i in (1, 4):
    assert _R25[_i].rewrites[0][0] == 'gpt-6-astra', _i
    _R25[_i] = _replace(_R25[_i], rewrites=(('gpt-6.2-sol', 'xhigh'),), fallback=('gpt-6.2-sol', 'high'))
ACTIVE_PLAN = _replace(ACTIVE_PLAN, steps=tuple(_R25))

# skc (port_skc.py, user order 12-13): round 1 focus 'shapekc' instead of 'materials'; round 2 unchanged
_SKC = list(ACTIVE_PLAN.steps)
assert _SKC[0].focus and _SKC[0].focus[0] == 'materials', _SKC[0].focus
_SKC[0] = _replace(_SKC[0], focus=('shapekc',))
ACTIVE_PLAN = _replace(ACTIVE_PLAN, steps=tuple(_SKC))

# fstk (port_fstk2.py, user order 12-13): STK rl, the raised-decoration line appended to round 9's nudge.
_RL = (" Also make every raised decoration the photo shows (sculpted figures, reliefs, embossing, carved patterns, feathers"
       " and other attached pieces) as real 3D geometry, not a texture, with its size and height as in the photo.")
_FS = list(ACTIVE_PLAN.steps)
assert "small visible details" in _FS[8].nudge and "raised decoration" not in _FS[8].nudge
_FS[8] = _replace(_FS[8], nudge=_FS[8].nudge + _RL)
ACTIVE_PLAN = _replace(ACTIVE_PLAN, steps=tuple(_FS))


# of1 (port_of1.py): outer-silhouette-first line on the step-0 shape rewrite
_OF = ' First compare the reference photo and current render for the outer silhouette, overall width-to-height ratio, and the relative size and connection of the main masses. If one of these is visibly wrong, correct the largest such error before changing tassels, text, relief, color, or other small decorations. Preserve parts whose shape already matches the photo.'
_OFS = list(ACTIVE_PLAN.steps)
assert _OFS[0].focus == ('shapekc',) and not _OFS[0].patch and _OF not in _OFS[0].nudge
_OFS[0] = _replace(_OFS[0], nudge=_OF + _OFS[0].nudge)
ACTIVE_PLAN = _replace(ACTIVE_PLAN, steps=tuple(_OFS))

# pf35 (port_pf35.py, user OK 12-12): Parts-first nudge on rounds 3-5 only
_PF35 = '\n\nParts first in this rewrite: check every distinct part the target shows (handles, bases, buttons, dials, control panels, legs, bulbs, holes, mounts, straps, lids, wheels, text panels) in the close-ups and the grid. Add every part the module lacks and move or reshape every part it places or shapes wrongly before any other shape, material or color change, and keep the parts that are already correct.'
ACTIVE_PLAN = _replace(ACTIVE_PLAN, steps=tuple(_replace(step, nudge=_PF35 + step.nudge) if index in (2, 3, 4) else step for index, step in enumerate(ACTIVE_PLAN.steps)))


# r6x (port_r6x.py, user order 12-15): no Sol max anywhere; the max step(s) run at Sol xhigh in place, fallback Sol high
_R6X = list(ACTIVE_PLAN.steps)
assert _R6X[5].rewrites == (("gpt-6.2-sol", "max"),), _R6X[5].rewrites
_R6X = [_replace(s, rewrites=tuple((m, "xhigh" if e == "max" else e) for m, e in s.rewrites), fallback=("gpt-6.2-sol", "high"))
        if any(e == "max" for _, e in s.rewrites) else s for s in _R6X]
ACTIVE_PLAN = _replace(ACTIVE_PLAN, steps=tuple(_R6X))
assert not any(e == "max" for s in ACTIVE_PLAN.steps + ACTIVE_PLAN.tail for _, e in s.rewrites + ((s.fallback,) if s.fallback else ()))

# la810 (port_la810.py, user order 12-15): late gpt-6.2-astra high detail edits at rounds 8 and 10, not 7 and 9
_LA810_NUDGE = ' This is a careful edit, not a rebuild: never remove, merge or simplify any part the module has now; every part that exists before this edit must still exist after it. Fix the details part by part where the module differs from the photo (small part shapes, edges and rims, holes, joints, trims, text and surface detail), each with a small SEARCH/REPLACE edit.'
_LA810 = list(ACTIVE_PLAN.steps)
for _i in (6, 8):
    if _LA810[_i].rewrites == (("gpt-6.2-astra", "high"),):
        assert _LA810[_i].patch and _LA810[_i].nudge.startswith(_LA810_NUDGE), _i
        _LA810[_i] = _replace(_LA810[_i], rewrites=(("gpt-6.2-sol", "xhigh"),), fallback=("gpt-6.2-sol", "high"), patch=False,
                              nudge=_LA810[_i].nudge[len(_LA810_NUDGE):])
    assert _LA810[_i].rewrites == (("gpt-6.2-sol", "xhigh"),) and not _LA810[_i].patch and "small visible details" in _LA810[_i].nudge, _i
for _i in (7, 9):
    assert _LA810[_i].rewrites == (("gpt-6.2-sol", "xhigh"),) and not _LA810[_i].patch, _i
    assert "small visible details" in _LA810[_i].nudge and _LA810_NUDGE not in _LA810[_i].nudge, _i
    _LA810[_i] = _replace(_LA810[_i], rewrites=(("gpt-6.2-astra", "high"),), fallback=None, patch=True,
                          nudge=_LA810_NUDGE + _LA810[_i].nudge)
ACTIVE_PLAN = _replace(ACTIVE_PLAN, steps=tuple(_LA810))
