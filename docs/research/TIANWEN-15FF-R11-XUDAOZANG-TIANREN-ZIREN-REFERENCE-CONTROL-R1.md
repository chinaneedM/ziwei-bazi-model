# 15FF-R11｜續道藏天刃、自刃與祿命羊刃的參照隔離

2026-12-08，基線HEAD 6c795ce66972729ac6f3717f68a6f1cb867fc3a3／tree 5d495cd44cf366697f65e9560c514b6ee130fd5c。精確HEAD20 Actions 19 success、clean-training-system in_progress，continuity 48008869658 success；R2 view fcd73d5f854d23de3964586872cb11429b28c310不變，同會話復用已讀治理與五P0，未在連接器獨立重組21片。不更動六權威輸入。

## 一、交叉術語而非同一術式

復用[14I既核續道藏原葉](TIANWEN-14I-XUDAOZANG-ZIWEI-ORIGINAL-LEAVES-R1.md)的國圖02608、167冊p29–30（原頁據既有校勘，不聲稱本輪新目驗）：生月從子起正逆數天杖，依次逆布異毛刃，正月杖子、異亥、毛戌、刃酉。重新實讀[維基受讀起天杖例](https://zh.wikisource.org/zh-hant/紫微斗數) l317–345、[識典DZ1485_4](https://www.shidianguji.com/book/DZ1485/chapter/DZ1485_4) 對照。另[識典DZ1485_5](https://www.shidianguji.com/zh/book/DZ1485/chapter/DZ1485_5) 與同一維基文本天刃段l1228–1234同見「天刃自刃重疊來，兩般逢此便為災」；重疊/重諜為受讀差，不能宣稱原刻字形。實開[167冊p95](https://upload.wikimedia.org/wikipedia/commons/4/46/NLC892-411999007380-139580_%E7%BA%8C%E9%81%93%E8%97%8F_%E7%AC%AC167%E5%86%8A.pdf#page=95) 提取l1827–1839同見此句，實際screenshot zero-based94不可訪問，沒有本輪p95目驗與新頁hash，不能提升原葉等級。原頁p29–30舊證與p95新定位分層。同一物件及衍生受讀不另計來源。此句提示文本區分二刃；續道藏自刃的完整取法並未在該句提供，不能從精紀反向填入。

[前一精紀卷24雙本校勘](TIANWEN-15FF-R11-JINGJI-24-CROSS-PILLAR-BLADE-CONTROL-R1.md)原字A限定後出2621及06857所見禄前一辰、六自刃及飛刃對宮，並引紫微太乙局。另[續道藏DZ1485_7](https://www.shidianguji.com/zh/book/DZ1485/chapter/DZ1485_7) 為「太乙金井局陰陽玄妙論」；僅題名相似不足以認定兩引書同一作品。維基l1481–1483的天刃段另用羊刃詞，仍不能將斷語詞義當作函數同一。識典頁面作者時代標作南朝宋，非可信獨立紀年；保持14I圖版1445題署、1607館目與原成書時間分離。

## 二、有限條件枚舉

子=0，正月m=1。十八飛星天刃 T(m)=(10-m) mod12；精紀禄前一辰候選 Y(s)=(lu[s]+1) mod12，lu=[2,3,5,6,5,6,8,9,11,0]，與上一專題同一工作表。天干s僅作參照輸入，不暗定年干或日干優先；月份為農曆月序輸入，不裁閏月、節氣或具體合法出生組合。實際JS枚舉：

```js
const lu=[2,3,5,6,5,6,8,9,11,0], mod=x=>(x+120)%12;
let same=0, opposite=0, other=0;
for(let s=0;s<10;s++)for(let m=1;m<=12;m++){
  let t=mod(10-m), y=mod(lu[s]+1);
  if(t===y) same++; else if(t===mod(y+6)) opposite++; else other++;
}
```

結果10同宮、10對宮、100其他。每一干固定時天刃隨月遍歷全十二支，羊刃不變。非120古命例、非出生頻率、非效驗或術式優劣。精紀自刃六組丙午丁未戊午己未壬子癸丑是干支組合，不直接證為道藏自刃的同一算法。未核p95原圖，未獲新獨立早期見證；不因術語交叉而建傳承邊。正式史料1752/349、Matrix222/222、graph819/581、63 OPEN五P0、core CLOSED保持，TRANSMISSION_IMPACT=NONE。局部限定比較完成，不重開羊刃取源；待有獨立早期證據再裁，不終驗。
