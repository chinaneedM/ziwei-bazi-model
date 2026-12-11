# R11 — 五行精纪卷十、十一：六甲日时格表交集候选（2026-12-11）

Status: CANDIDATE_ONLY; not a registered source, adjudication, new ledger issue ID, or production rule. Baseline formal state 1.1686.0. Preserve exact active admission parent df2edc2160eb76d6f9b8c4d9e3a67eed9fa54528; do not advance the authorized branch for this independent checkpoint. Existing registered sources, prior findings and all open issues remain unchanged. No claim of exhaustive semantic dedup.

## Scope and source anchors

- 06857 carrier, volume 10, sections 释时贵格 (lines 50–73) and 释日时凶中贵格 (305–326): https://www.shidianguji.com/book/NGJ892411999013122114408/chapter/1lmyja469rqk3
- 2621 carrier, volume 10, lines 384–408: https://www.shidianguji.com/zh/book/NGJ8922621209348/chapter/1lnvyvc5tli5f
- 06857 carrier, volume 11, 释日时凶中凶格, lines 8–32: https://www.shidianguji.com/book/NGJ892411999013122114408/chapter/1lmyja58xnlzu
- Received-text crosscheck: https://zh.wikisource.org/zh-hans/五行精紀 (volumes 10–11, B lines 3283–3295 and C lines 3404–3420).
- These are online text extractions, not original-folio adjudications. Multiple digital interfaces need not imply independent historical witnesses. A = 释时贵格, B = 释日时凶中贵格, C = 释日时凶中凶格. Compare membership only, not glosses or predicted outcomes. A uses normalized 06857 received tokens, B uses received text with 2621 heading crosscheck, C uses received text including the variant 甲辰/甲戌 not seen in 06857 extraction.

## Bounded transcription and actual set calculation

|日|A|B|C|
|---|---|---|---|
|甲子|丙寅 己巳 辛未 乙亥|己巳 癸酉 乙亥|丁卯 甲戌|
|甲寅|甲子 乙丑 丙寅 戊辰 己巳 辛未|壬申 甲戌|丁卯 壬申|
|甲辰|乙丑 丙寅 庚午 甲戌|乙丑 戊辰 庚午 甲戌|丁卯 戊辰 甲戌|
|甲午|甲子 辛未 壬申 癸酉|甲子 庚午|甲子 丁卯|
|甲申|乙丑 丙寅 己巳 辛未 壬申 乙亥|己巳 壬申 甲戌|丙寅 丁卯 己巳|
|甲戌|甲子 丙寅 辛卯 乙亥|乙丑 戊辰 辛未|乙丑 辛未|

JS set comparison executed over six day rows, retaining day and hour as a composite key: A=28 B=17 C=14; pairwise inclusive intersections AB=8 AC=4 BC=7; ABC=3; union=43. Triple keys: 甲辰/甲戌, 甲午/甲子, 甲申/己巳. If 06857 C extraction is used instead (exclude 甲辰/甲戌), C=13 AC=3 BC=6 ABC=2, union remains 43. Thus non-exclusivity survives this specific variant; no claim about all sixty days or historical exclusivity.

## Discriminating controls and limits

1. 06857 B extraction lacks an explicit 甲申 heading between 甲午 and 甲戌. 2621 extraction and received text retain it. Do not concatenate those hours into 甲午. This is a bounded text-structure recovery, not an original glyph verdict.
2. 甲戌/辛卯 in A is retained literally; under the conventional 五鼠遁 for 甲日, 卯时 corresponds to 丁卯. Do not silently normalize a stem inconsistency. Whether historic transmission, edition difference, or extraction error requires original folio examination.
3. C 甲辰/甲戌 appears in received text but not the cited 06857 extraction. Keep both candidate variants. Even excluding it, two triple intersections remain.
4. Membership overlap establishes that these tables cannot simply be implemented as an exclusive enumeration of day-hour pairs. It does not determine the interpretation, priority, chronology, or accuracy of the traditional glosses. Keep natal-method evidence separate from Ziwei; no production changes.

## Next

Reconcile with existing Jingji day-hour research and the risk ledger after the exact-parent source admission publishes; determine whether these are existing issues or genuinely new leads, retrieve original folios, expand to remaining stems only with text-variant controls. This separate candidate branch is temporary recovery evidence, not the canonical project state. 
