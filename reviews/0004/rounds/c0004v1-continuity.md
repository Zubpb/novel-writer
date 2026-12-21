chapter-sha256: bbe688be61d60abb17e7ac7671316afad24700dd6c582d9b840fb58c4392defc

# Continuity delta check, 0004 (c0004v1)

Checked: the diff touches only the status sheet (EXP 1.55 -> 1.57; Strength 2.90, Toughness 2.71, Speed 1.50, Endurance 2.57, Senses 3.50).
- Sheet matches `python3 tools/stats.py sheet --after 0004` line for line (EXP 1.57, all five stats, Climbing Lv. 1).
- EXP matches log event #8 (EXP +1.50 = 1.57), and the in-chapter notice "【EXP +1.50】" (line 99) agrees.
- No prose elsewhere in the chapter refers to a specific stat value or ranking (grep), and the chapter ends on the sheet, so no later line contradicts the new numbers.
- House format unchanged. Position, time, body, objects unaffected by the diff; earlier PASS findings stand.

Flags: none.

VERDICT: PASS
