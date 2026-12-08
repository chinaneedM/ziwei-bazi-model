# 15FF-R11 — palace terminology, later reception, and Taiwan edition identity (candidate only)

Date: 2026-12-09; baseline `41fcbe00142d1c268a40e7b66f882c218f50a4cc`, tree `c3a01e8a28c97c50b418f6012adafcca04b4c6df`. State 1.1672.0 remains authoritative. No algorithm, ledger, graph, source-registry or state mutation. All observations below are bounded candidate evidence pending duplicate and source-authority checks.

## 1. Ziwei: modern regional bibliographic identity

First-party catalog pages read:
- https://ci.nii.ac.jp/ncid/BA73215453 — 1971.3, 新竹竹林書局, fifth edition, one volume, 19 cm; Tokyo Metropolitan Central Library C1488||5001||71, item 400005728.
- https://ci.nii.ac.jp/ncid/BA73215996 — 1975.8, 台北, publisher not identified in record, 448 pages, 20 cm; C1488||5002||75, item 400005729. Catalog note associates 童彭年 with 校梓 and 南北山人. Do not fill the missing publisher from a different edition.
- https://ndlsearch.ndl.go.jp/books/R100000002-I025581126 — 1982.9, 台北宏業書局, 208 pages, 19 cm; HR511-C72. Distinct catalog object; textual identity with the previous two unverified.

These are evidence of modern publication and holdings, not evidence of ancient origin, an identified school lineage, or independent ancient originals. Different pagination alone does not establish doctrinal difference. Catalog acquisition does not establish that the books were read. Retain as a single coherent candidate unit and check existing modern edition registry first.

## 2. Bazi reception: distinguish later historiography from early operational evidence

https://zh.wikisource.org/zh/通俗編/21, lines 176–181, received Qing text: the 子平 entry transmits a distinction between 徐子平 and 徐彦升; the 八字 entry distinguishes 三命、四命、五命 and questions whether an earlier Tang poem implies the method. This is a later compilation citing earlier works, not a new independent Song witness or proof of identity/chronology. It supplies a source for the history of claims about the system rather than a day-stem algorithm. Text contains conspicuous corrupt readings; keep exact source and uncertainty. No early original located through this text in this round.

## 3. Palace language: textual cross-check, no premature Ziwei identification

https://www.shidianguji.com/zh/book/CADAL01036856/chapter/1lcjvntnh24hf lines 90, 93–94: 猗覺寮雜記卷下 describes twelve-palace natal reading, invokes Li He's third-palace phrase and Du Mu's eighth/eleventh-palace discussion, and separately associates the northern seven stars with twelve birth hours. Compare 通俗編卷21 line 180: heading 十一宮 but body 十二宮; differences in received character readings (八釘 versus 八殺, for example) cannot be decided by either electronic transcription alone.

The Song text's explicit twelve-palace statement is already covered in the earlier 15CJ focus; reuse it rather than count it as new discovery. New comparison is the scope separation of the later heading from body and the separate hour/star passage: shared numbers and star terminology do not supply the fourteen principal stars, their placement formula, or a transmission edge to Ziwei. The two electronic texts do not establish independent manuscript witnesses. No original-image glyph decision. Do not identify the seven-star association with modern Ziwei without operational evidence. The proposed alternative interpretation in 有恒心齋前集卷一 was not confirmed by direct search of the returned chapter, so it is not asserted or counted.

## 4. Cheng Dachang: bounded follow-up, not a repeated research unit

https://upload.wikimedia.org/wikipedia/commons/1/16/NLC892-411999013154-102875_%E7%A8%8B%E6%B0%8F%E6%BC%94%E7%B9%81%E9%9C%B2_%E7%AC%AC1%E5%86%8A.pdf#page=78 — search-extracted heading identifies 男起寅/女起申 target; surrounding OCR unreliable. PDF screenshots at zero-based 77/78 inaccessible.
https://upload.wikimedia.org/wikipedia/commons/8/84/NCL-07115_%E7%A8%8B%E6%B0%8F%E6%BC%94%E7%B9%81%E9%9C%B2.pdf#page=79 — search-index target; screenshot 78 inaccessible. NCL07115 and received texts already covered in 13ZX. Do not upgrade to original-image evidence or count prior arithmetic/control as new. No original-image reading confirmed. No paid or account-gated access attempted.

## Gate and continuation

Three bounded substantive candidate units (modern Taiwan catalog comparison; later Bazi reception; palace terminology scope comparison). Cheng locator follow-up and prior query receipt are supporting work only. Zero new admitted source records or completed historical adjudications. Candidate count below normal target; actual bottlenecks include duplicate overlap, inaccessible original page images, and exact-head main CI still in progress. Reuse prior controls; prioritize genuinely independent early operational texts rather than increasing count with repeat copies. All 63 open risks, five P0, all 222 matrix items, and closed deterministic product remain unchanged. Full registry query requested in this same commit; no uniqueness assertion before receipt. Next: read exact-head query output, inspect matched shards, compare bibliographic/semantic identity, and admit only supported new evidence after applicable gates. Continue early Ziwei and Song–Yuan day-stem evidence independently.


## 2026-12-09 — exact-head query and forward-only scope correction

Head `52851a83f41c35c5679024d4a86d93931ee90f44`, tree d1df82f02483dc0af1cf194724c111a43141f75a; continuity 48119145057/job147664656052 success; 17/18 Actions success, main 48119145013 in progress at observation. SHARDED logical blob 333ef6f26a195793095bf2528944e055b3771e10 / 4941939 bytes; parent preservation 63/63, 63 risk tests and 26 context tests PASS. Full registry request `15ff-r11-three-palace-taiwan-editions-20261209`, blob `cb839bc76f9f486571e72166dca4a8e9550c0702`, manifest `7c913e60b186a196232c9bbe78157c71c5ca4d38`, 360 files/1798 entries, 19 terms, two matching files, not truncated. Both matching shards directly reread.

- Taiwan 1971/1975/1982: `47e07619ef833669a3434e9c09f9b97736a70aab`, reuse EXT-TIANWEN-13ZT-CINII-ZHULIN-XINZHU-1971-FIFTH, EXT-TIANWEN-13ZT-CINII-NANBEISHANREN-TAIPEI-1975, EXT-TIANWEN-13ZT-NDL-HONGYE-TAIPEI-1982. All three original URLs reread, agree with catalog claims; no new source, no new substantive research unit for the repeated comparison. 1975 catalog explicitly identifies 南北山人 as 童彭年, not merely association.
- Tongsubian: `35ba14024d22fd90c948bb5daf37c4dbc2710773`, reuse EXT-TIANWEN-13ZW-ZHAI-HAO-TONGSUBIAN; the 八字 and palace entries already in 13ZW. Child section on 子平 remains later reception, not a new historical witness. Do not re-admit the same work/section just for a second URL.
- ZHUYI source family: reread registered 15CJ shard; its original 12-palace evidence and Du Mu material are reused. The CADAL01036856 alternative and specific 北斗七星 / 廉貞 cross-source question are bounded separate candidates; no original glyph adjudication. See following topical batch. Earlier three-unit candidate label preserved as history, not three completed independent results.
- 63 open issues, five P0, 1798/359 registry, 222/222 matrix, 819/581 graph, core CLOSED unchanged.
