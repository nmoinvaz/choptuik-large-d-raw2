import csv, re
hits=[l.rstrip('\n') for l in open('/home/sprite/outstalenotes/hits_raw.txt')]
# idx -> (verdict, current value, change)
R,S,H,U='right','stale','history','unclear'
o={}
def s(i,v,cur,chg=''): o[i]=(v,cur,chg)
for i in (1,2,7,10,11,14,15,16,18,21,22,25,29,30,31,32,33,59,63,70,71,72,74,75,77,78,91,92,94,95,98,99,116,117,118,119,120,121,123,124,125,129,130,131,132,133,134,138,139,140,141,142,143,144,145,146,179,180,181,182,183,184,185,186,187,188,189,190,193,194,196,210,211,212,213,237): s(i,R,'matches facts.md')
s(2,R,'nk_box5.json: D 175 to 200, radius 6.03e-13')
s(7,R,'nk_box4.json: D 200 to 299.6, radius 7.11e-13')
s(11,R,'e 21/5000 = D 240.095: nk_box_second.csv row 49')
s(15,R,'52 intervals = 49 + 3: nk_box_second.csv, nk_box_second_wide.csv')
s(18,R,'e 9/2500 = D 279.78: nk_box_second.csv')
s(25,R,'nk_box_solution2.json D 10002 to infinity, radius 3.23e-15')
s(3,H,'a finding of the review about A_all.md section 7','A_all.md no longer says "no independent review yet"')
s(4,R,'scope statement of the review','')
s(5,S,'raw folder is I361-box-code-review-sprite','fixed: name the existing folder')
s(6,S,'REPORT.md is in raw folder I361-box-code-review-sprite','fixed')
s(8,H,'finding 2 of the review; A_all.md section 7 has no "running; no result yet"','')
s(9,S,'REPORT.md is in raw folder I361-box4-review-sprite','fixed')
for i in (12,13,17,19,20): s(i,H,'a finding of the review about its target; the target is already corrected','')
s(23,S,'A_all_modes_box.md: D ≥ 10026/13 certified','fixed: row now points to the next row')
s(24,S,'box3_review reviews boxes 3 and 4 (D 771.23 to 1113.11)','fixed: review column lists A_all_modes_box3_review.md')
s(26,U,'a commit hash not checked','')
s(27,R,'formula in the note','')
s(28,U,'margins of nk_box.py margin; not recomputed','')
s(34,S,'names a session, not a place','fixed: "Note added after the review"')
s(35,H,'a finding of the review','')
s(36,S,'second certificates exist (A_all_box_second.md, A_all_second.md)','fixed')
for i in (37,38,39,40,41,42,43): s(i,H,'the review says itself that all three points are closed since','')
s(44,S,'checked against its logs in A_all_modes_cut_review3.md 14.2','fixed')
s(45,R,'finding of the review (H2x not needed)','')
s(46,S,'the run closed (3.154e-3, five outside); A_all_modes_cut.md 15','fixed: Since paragraph added at the top')
s(47,S,'identification is Lemma I, A_all_modes_cut.md 13','fixed: Since paragraph')
s(48,R,'scope statement','')
s(49,R,'scope statement','')
s(50,S,'identification is now Lemma I (A_all_modes_cut.md 13)','fixed: Since paragraph')
for i in (51,53): s(i,S,'the run closed; reproduces the review constants (third review 14.2)','covered by the Since paragraph; text kept')
s(52,S,'Lemma I added (A_all_modes_cut.md 13)','covered by the Since paragraph')
for i in (54,55): s(i,R,'scope statement; the run is read against logs in review3','')
s(56,S,'I361-sprite/ is in choptuik-large-d-raw','fixed')
s(57,R,'scope of the box review','')
s(58,H,'the review says "Completed since"','')
s(60,U,'commit a3856dd72 and "main, open point 3" not checked','')
s(61,H,'done in the later boxes (box3_review)','')
s(62,H,'list of open points of that review; closed in its proposed sentences','')
for i in (64,65): s(i,R,'verdict of the first box review','')
for i in (66,67,68,69,198,199,200,201): s(i,R,'text or diff of a review, not a range or status','')
s(73,R,'section title','')
s(76,R,'energy_review exists; the note says no further review','')
s(79,S,'smooth now says D ≥ 10026/13','fixed in A_all_modes_smooth.md')
s(80,R,'Lemma P rederived by the review','')
for i in (81,83,84,85,86,87,88,89,90): s(i,R,'consistent with cone_range.csv rows all of boxes 1 and 2 and with mode_box*_left.csv','')
s(82,R,'proposed diff; made in smooth','')
s(93,R,'section 13 comparison, stated as a judgment','')
s(96,R,'records equal to section 12','')
s(97,S,'section 16 reaches D = 200 (nk_box_second_wide.csv)','fixed: "not reached here; section 16 reaches it"')
s(100,S,'checked against logs in review3','fixed')
s(101,S,'the run closed, count certified; A_all_modes_cut.md 15','covered by the Since paragraph')
s(102,H,'section title of the review','')
s(103,S,'direct route made the boxes (A_all_modes_box.md)','fixed: Since paragraph')
for i in (104,105,106): s(i,R,'modes outside 𝒫 / radius below ρ: still open (A_all_modes_cut.md 13.1)','')
s(107,S,'sections 1 and 2 reviewed in energy_review','fixed')
s(108,R,'D ≥ 10026/13','')
for i in (109,110,111,115): s(i,S,'D ≥ 10026/13 (energy review item 4; cone_range.csv boxes 1, 2)','fixed')
s(112,R,'proof step','')
s(113,R,'k0 formula is a numerical-evidence fit over D 200 to 10000','')
s(114,R,'true for any range','')
s(122,U,'open points: fields reads no certificate; margin not run on box1p; not rechecked','')
s(126,R,'math','')
s(127,R,'a forecast labelled as one; the certified range of solution 2 is D ≥ 10002','')
s(128,R,'one program, reviewed','')
s(135,R,'A_far_inverse.md open lemma is still open','')
s(136,R,'same','')
s(137,S,'D ≥ 175 (A_all.md rows 8, 9)','fixed')
s(138,S,'A_all_modes_box.md gives 10026/13','fixed')
s(147,H,'procedure note','')
s(148,H,'development observation','')
s(149,H,'description of the first program','')
s(150,U,'branch wip/i1326-rule exists; "not reviewed" not rechecked','')
s(151,H,'verdict of the first version; the note says so','')
s(152,S,'names a session','fixed')
s(153,S,'names a session','fixed')
s(154,R,'self-describing history','')
s(155,S,'t5 run is in raw folder I361-second-ball-dh610','fixed')
s(156,S,'names a session','fixed')
s(157,S,'names a session','fixed')
s(158,S,'go2.log is in I361-second-ball-dh610','fixed')
for i in (159,160,162,163,167,168,169,170,171,172,173,174): s(i,S,'names a session or branch of the ball run; folder I361-second-ball-dh610','fixed')
s(161,H,'self-describing history','')
s(164,R,'numbers of the note','')
s(165,R,'math','')
s(166,R,'item 6 is still open at D = ∞ and below 10026/13 (A_all_spacetime_review.md row 6, updated)','')
s(175,S,'counts now 1, 3, …, 19 (MODES_6_7.md)','fixed')
s(176,S,'names a session','fixed')
s(177,R,'review text','')
s(178,R,'review table','')
s(191,R,'A_far_d100.md 153','')
s(192,S,'tensor rule reviewed in A_all_modes_shift_review.md 6','fixed')
s(195,S,'~/outtensor path','fixed: raw folder I361-tensor-sprite')
s(197,S,'~/outtensor path','fixed')
s(202,H,'finding 3 of the cert review; the note is corrected (no such phrase in A_far_weighted_cert.md)','')
s(203,R,'math','')
s(204,R,'0.552 is the norm of a finite section (the note says so)','')
s(205,R,'review number','')
s(206,H,'review snapshot; A_finite_D_cone_review.md reviews the cone','')
s(207,H,'review snapshot','')
s(208,R,'scope','')
s(209,R,'review number','')
for i in (214,215): s(i,R,'§8 closes at 1/48 with nk_second.py --dd; nk_point.py at 1/48 not run','')
for i in (216,217): s(i,S,'Lemma R reviewed in A_far_weighted_block_review.md 1','fixed')
s(218,S,'raw output is in I89-farblock-sprite of the second raw repository','fixed')
s(219,S,'names a session','fixed')
s(220,R,'section 7 and the defect balls have no independent review (A_far_weighted_block_review.md reads sections 1 to 6 only)','')
s(221,R,'scope statement','')
s(222,R,'scope statement','')
for i in (223,227,228,229,230,231,232,233): s(i,R,'text or scope of the review/note','')
for i in (224,225,226): s(i,S,'~/out361trunc2rev path','fixed: raw folder I361-trunc2rev-sprite')
s(234,S,'raw folder I361-truncation-sprite','fixed')
s(235,S,'names a session','fixed')
s(236,S,'names a session','fixed')
for i in range(238,247): s(i,U,'"t5 measured the two runs\' centers 7e-17 apart": no file or folder is given','left; reported')
out=[]
for i,l in enumerate(hits,1):
    m=re.match(r'([^:]+):(\d+):(.*)',l); f,ln,txt=m.groups()
    v,cur,chg=o.get(i,(U,'not classified',''))
    out.append([f,ln,txt[:230],cur,v,chg])
with open('/home/sprite/outstalenotes/statements.csv','w',newline='') as _f:
    csv.writer(_f).writerows([['file','line (at 7f10e5653)','statement','current value','verdict','change']]+out)
from collections import Counter
print(Counter(r[4] for r in out), len(out))

extra=[
 ['proof/A_all_modes_smooth.md','69','Theorem A: "For D ≥ 2002 and r as above"','D ≥ 10026/13 (first line of the note; energy review section 8; cone_range.csv boxes 1, 2)','stale','D ≥ 10026/13'],
 ['proof/A_all_modes_smooth.md','152','Theorem S: "Let D ≥ 2002"','D ≥ 10026/13','stale','D ≥ 10026/13'],
 ['proof/A_all_modes_smooth.md','3','"Not reviewed."','sections 1 and 2 are reviewed in A_all_modes_energy_review.md','stale','added the pointer'],
 ['proof/A_all_modes_shift.md','113-133','section 3 table: solutions 1 to 7; "Solutions 6 and 7"','solutions 1 to 10, 2n − 1 growing spherical modes (MODES_6_7.md, F1140, mode_field.csv)','stale','rows 8 to 10 added; list of counts to 19'],
 ['proof/A_all_modes_tensor.md','4','"Not reviewed."','equation of section 1 and the D = ∞ rule reviewed in A_all_modes_shift_review.md 6','stale','pointer added'],
 ['proof/A_all_modes_tensor.md','101','"a table for solutions 1 to 5"','solutions 1 to 10','stale','1 to 10'],
 ['proof/A_all_modes_tensor.md','sections 4 and 8','finite D: "At finite D only the table speaks; a proof for all l ≥ 2 is not found"; Not proved (a) to (d)','still true: Theorem E (D ≥ 10026/13) is for spherical modes; no tensor analogue in main','right',''],
 ['proof/A_all_box_code_review.md','22','"Diffs are in REPORT.md" and folder I361-box-code-review-t5','I361-box-code-review-sprite/REPORT.md exists in choptuik-large-d-raw','stale','folder named'],
 ['proof/A_all_box4_review.md','25','"(text proposed in REPORT.md)"','I361-box4-review-sprite/REPORT.md exists','stale','folder named'],
 ['proof/A_far_weighted_lemmas.md','128-135','section 3 table column K: 88.6 and 44.7','88.5536 and 44.7185 are the sup over n ≤ 3J0 + 40 (far_weighted_quad.csv, far_weighted_quad.py K()); the sup over all n is 89.958 and 45.166 (far_weighted_cert.csv K_all, cert note, review)','stale','column header says "K, n ≤ 3J₀ + 40"; the prose above the table already says it'],
 ['proof/A_far_d100.md','62','"The contraction closes from M2 109 (J₀ 90) and 115 (J₀ 45)"','measured float64; the certified strip (σ ≤ 0.19) needs M2 160 to 168, rows to 225 (block note sections 5, 7)','stale','sentence added'],
 ['proof/A_far_weighted_block.md','8','"No independent review has read this note or the code."','A_far_weighted_block_review.md reads sections 1 to 6 and the code; section 7 is not reviewed','stale','corrected'],
 ['proof/A_far_weighted_block.md','14, 54, 148','"unreviewed" (lemmas of section 2, Lemma R); "an independent review of Lemma R" under not done','Lemma R proved in the review, section 1','stale','corrected'],
 ['proof/A_far_weighted_block.md','149-150','"folder I89-farblock-sprite ... to be pushed by t5"','folder is in choptuik-large-d-raw2 (INDEX.md)','stale','place named'],
 ['proof/A_far_weighted_block.md','152','section 7: "constants are being computed ... This section was written before that run ended"','no CSV or note of that run in main','history','left (the section says itself it precedes the run)'],
 ['proof/A_far_weighted_block.md','173','"certified, no independent review yet" (defect bounds in balls)','no review of far_weighted_defect.py bound in main','right',''],
 ['proof/A_far_weighted.md','11','"the whole bound at D 100 was not run to its end"','A_far_d100.md ran it in float64','stale','pointer added'],
 ['proof/A_far_weighted_lemmas.md','166','"Not done: the tails of D2\'s sums at D 100 ... the interval version"','interval version done for ν1 91, 147 (A_far_weighted_cert.md)','stale','pointer added'],
 ['proof/A_far_weighted_cert.md','24-25','"the best σ of D1 is the largest one scanned, 0.19"','a bound at σ 0.19 is valid; "best" is the best on the grid up to 0.19; float64 scans to 0.5, not certified','right','listed as a wording finding'],
 ['proof/A_far_weighted.md','20','table: "near system: largest strip weight σ ... 0.32 / 0.20"','rows_range, steps of 0.01 on a float64 enclosure cut at 90 harmonics (far_weighted_whole.py high_terms Lop 90: inf above 0.26 at Lop 123, 0.34 at 90)','unclear','reported as finding'],
 ['notes/OLD_ISSUES.md','15, 16','#366 and #1076: "close"','both closed 2026-12-26 (GitHub API)','history','left; closed since'],
 ['notes/SECOND_SOLUTION.md','1-12','"From D = 10002 up its existence is certified (A_all_second_box.md)"; "Numerical evidence, no bound" below','nk_box_solution2.json: D ≥ 10002 and D = ∞, Z 0.9093','right',''],
 ['findings.csv','F1084','"Not reviewed yet" (second program D ≥ 200)','reviewed: proof/A_all_box_second_d200_review.md','stale','not edited (rule)'],
 ['findings.csv','F990','"Not reviewed" (second program D ≥ 240.1)','reviewed: proof/A_all_box_49_review.md','stale','not edited'],
 ['findings.csv','F1003','"The double-double path has had no independent review"','reviewed: proof/A_all_second_nk_review.md','stale','not edited'],
 ['findings.csv','F1029','"One program, no review; nothing between them, or up to D 200, is certified"','D 175 to 200 certified (nk_box5.json) and reviewed (A_all_box5_review.md); D 175 and 150 reviewed (F1061, A_points_review.md)','stale','not edited'],
 ['findings.csv','F980','"The new code has no independent review yet"','reviewed: proof/A_finite_D_close_review.md, A_finite_D_cone_review.md','stale','not edited'],
 ['findings.csv','F1108','"This longer proof is not reviewed yet"','reviewed: proof/A_all_modes_shift_review2.md (stands, seven gaps closed in A_all_modes_shift.md)','stale','not edited'],
 ['findings.csv','F1146','"One program, not reviewed"','reviewed: proof/A_far_weighted_cert_review.md','stale','not edited'],
 ['findings.csv','F1152','"The lemmas on the block have no review yet"','reviewed: proof/A_far_weighted_block_review.md (Lemma R proved; sections 1 to 6)','stale','not edited'],
 ['findings.csv','F965','"nk_second.py ... does not close it ... rests on one program"','F1003: nk_second.py --dd closes on the same zero; reviewed','stale','not edited'],
 ['proof/A_far_d100.md','60','the decay "e^−0.32 per harmonic ... at the strip width σ 0.32 where the bound stays finite"','float64 fields cut at 90 harmonics (far_weighted_whole.py high_terms); the certified strip is σ ≤ 0.19','stale','parenthesis added'],
 ['proof/A_all_modes_disc.md','161','"Not gained: ... (d) a value of N₁"','A_all_modes_box.md: every real D ≥ 10026/13','stale','pointer added'],
 ['proof/A_all.md','11, 12','review column of the mode rows; "gives every D ≥ some N₁ with no value"','box3_review lists D 771.23 to 1113.11; next row gives D ≥ 772','stale','fixed (in the hits list too)'],
 ['findings.csv','F924','"no independent review yet" (#361, P6_route3 Lemma U)','proof/lemmaU_review.md, proof/route3_interval_review.md exist; not read','unclear','not edited'],
]
with open('/home/sprite/outstalenotes/statements.csv','a',newline='') as _f:
    csv.writer(_f).writerows(extra)
from collections import Counter
rows=list(csv.reader(open('/home/sprite/outstalenotes/statements.csv')))[1:]
print(Counter(r[4] for r in rows), len(rows))
