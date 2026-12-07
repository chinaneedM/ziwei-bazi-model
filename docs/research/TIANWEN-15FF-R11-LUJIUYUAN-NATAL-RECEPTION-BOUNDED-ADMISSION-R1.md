# 15FF-R11｜陸九淵南宋命術外部見證：限定來源准入候選

日期：2026-12-07。基線 `0a9d0502a049bbca5c3f20943979133056717252` / tree `c23aa3a587d2003ee7f413b248c1321d1b121edb`。前序八字史綱受讀檢查點不覆寫。

## 一、精確 HEAD 查重及門禁

[continuity run 47800943812](https://github.com/chinaneedM/ziwei-bazi-model/actions/runs/47800943812/job/146566554617) 已完成，verify job 146566554617 success。實取日誌：分片台帳由固定HEAD重建，4,643,603 bytes，logical blob 64ad3b88e3ca6748b7e579a38d71f3e63bbc4eae，R2 view 6849 bytes，63 OPEN五P0，222/222，1739來源/343片，819/581；forward-only父本63事項保留。這是CI實際重建回執，不冒稱Chat獨立重建。當前其餘Actions 19 success、clean-training-system仍in_progress，未終驗。

完整查重回執（非語義去重）：

```json
{
  "query_id": "15ff-r11-lu-jiuyuan-wang-jianlao-20261207",
  "checkpoint_id": "TW-CHECKPOINT-15FF-R11-NANYANGTANG-CHANGSHENG-TEXT-CHART-20261206",
  "request_blob_sha": "2e07c887bf19335403ad921a8ad5498b32a1436f",
  "registry_manifest_blob_sha": "292298b3e9ecb9328536bd6530e6976d040c14cd",
  "status": "PASS",
  "scope": "ALL_REGISTERED_ROOT_AND_SHARDS_LITERAL_ONLY",
  "files": 344,
  "records": 1739,
  "matching_files": 0,
  "per_term_matching_files": {
    "13646658": 0,
    "陸九淵": 0,
    "陆九渊": 0,
    "陸子靜": 0,
    "陆子静": 0,
    "汪堅老": 0,
    "汪坚老": 0,
    "贈汪堅老": 0,
    "赠汪坚老": 0,
    "贈丁潤父": 0,
    "贈黃舜咨": 0,
    "象山先生全集": 0,
    "象山集": 0,
    "CADAL09007991": 0,
    "1l5hzzzxcj503": 0,
    "BA5804847X": 0,
    "100767069675": 0,
    "SSID-13646658": 0,
    "所值日辰": 0,
    "所直日辰": 0
  },
  "hits": [],
  "truncated": false
}
```

## 二、受讀與版本分層

- [四部叢刊本](https://zh.wikisource.org/wiki/象山先生全集_(四部叢刊本)/卷第二十)：頁首景上海涵芬樓藏明刊本，l341–369為贈汪堅老；出生年月日時、所值日辰、貴賤貧富夭壽禍福。l371–414丁潤父回指前篇，黃舜咨述小命之術當時盛行，汪彦常明述太乙數。三個術者姓名與術類不可混合。
- [四庫受讀本](https://zh.wikisource.org/wiki/象山集_(四庫全書本)/全覽1) l1023–1032 同一主文作所直日辰，另見否秦、天禍等受讀異字；保留原讀不校改。1191題署在贈陳晉卿，不為贈汪堅老確年。兩文本呈現版本標籤不同但實物、傳抄方向未證。
- [識典CADAL09007991](https://www.shidianguji.com/zh/book/CADAL09007991/chapter/1l5hzzzxcj503) l14–17 實際核讀頁標241–242，所值日辰、天壽、顔冉天疾疑提取異字；不作原字裁決。新候選影印入口 [SSID12898706 第三冊](https://upload.wikimedia.org/wikipedia/commons/e/ef/SSID-12898706_%E8%B1%A1%E5%B1%B1%E5%85%88%E7%94%9F%E5%85%A8%E9%9B%86_3.pdf#page=29) 搜索索引見目標續文，PDF直接打開失敗，未取得原頁或完整物件身份，不准入本批，不計獨立證人。山堂肆考此次打開失敗，保留前序候選，無本輪升級。
- [CiNii BA5804847X](https://ci.nii.ac.jp/ncid/BA5804847X) l129–135、175–209：1823重鐫、李紱點次、周毓齡重校、金谿槐堂書屋藏板，2帙16冊，9行20字，卷20–22館號100767069675。1559年譜跋與本篇無確年關係。只證目錄及館藏線索，非該本原文。

## 三、限定判斷

四個來源記錄各有明確入口與用途，非四個獨立古本。三條受讀加一條館目；既有全庫20詞零命中，所選入口、作品名及館號已對應檢索，沒有據零命中斷言所有版本祖本不同。南宋作者作品層有出生四個時間字段及五行論命外部證言；不證每柱均干支、日干專主、十神、格局、納音或當時整套現代算法。倫理批評與命術社會接受不構成預測實驗。保留TW-OPEN-0063及全部既有未決，transmission_impact=NONE。

## 四、候選狀態

四條限定來源等待現有R11只讀preflight；不變更六權威輸入，不提前計數，不開新寫權限。NEXT 領取精確候選驗證回執後按原有受限原子發布方式處理；轉獨立早期紫微及宋元日干機械術式，不重複失效PDF探針。

## 正式有限准入

13CU CURRENT ACTION 15FF-R11: four scoped Lu Jiuyuan Song natal-method reception records (three received texts and one 1823 catalogue); 1743 sources/344 shards, 63 OPEN five P0, Matrix222/222, graph819/581, core CLOSED. Four natal time inputs and five-element method are explicit; day-stem exclusive reference, actual four stem-branch pillars, original glyphs, independent physical witness and direct transmission remain unproven. Resume independent early Ziwei and Song-Yuan day-stem operational evidence.
