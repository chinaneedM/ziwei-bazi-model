// Tianwen R1 2026-12-30. Conditional comparison only; no historical calendar calculation or production use.
const pol=["P","M","E","J","F"];
const rows=[
  {
    "id": "zeng_999",
    "year": "己",
    "old": 1,
    "cross": [
      1,
      0,
      0,
      0,
      0
    ],
    "observed": [
      "丙寅"
    ]
  },
  {
    "id": "yao_1488",
    "year": "戊",
    "old": 4,
    "cross": [
      0,
      0,
      1,
      1,
      1
    ],
    "observed": [
      "丁巳",
      "戊午"
    ]
  },
  {
    "id": "xiao_1002",
    "year": "壬",
    "old": 6,
    "cross": [
      0,
      0,
      1,
      1,
      0
    ],
    "observed": [
      "丁未"
    ]
  },
  {
    "id": "synthetic_before_term",
    "year": "甲",
    "old": 6,
    "cross": [
      0,
      0,
      1,
      0,
      0
    ],
    "observed": []
  }
];
function pillar(y,m){const a="甲乙丙丁戊己庚辛壬癸",b="子丑寅卯辰巳午未申酉戌亥";if(!a.includes(y)||!Number.isInteger(m)||m<1||m>12)throw Error("scope");return a[(2*(a.indexOf(y)%5)+m+1)%10]+b[(m+1)%12];}

function sig(rs){return pol.map((_,i)=>rs.map(v=>v.cross[i]).join(""))}

function groups(rs){return new Set(sig(rs)).size}

function alt(rs,z,x){return rs.map(v=>v.id==="zeng_999"&&z?{...v,cross:[1,1,0,0,0]}:v.id==="xiao_1002"&&x?{...v,cross:[0,0,0,0,0]}:v)}

function verify(){const eq=(a,b)=>{if(JSON.stringify(a)!==JSON.stringify(b))throw Error("mismatch "+JSON.stringify(a))};for(const v of rows){eq(v.cross.length,5);eq(v.cross.every(x=>x===0||x===1),true);eq(v.cross[2]>=v.cross[3]&&v.cross[3]>=v.cross[4],true);eq(v.observed.every(x=>[pillar(v.year,v.old),pillar(v.year,v.old+1)].includes(x)),true)}eq(rows.map(v=>[pillar(v.year,v.old),pillar(v.year,v.old+1)]),[["丙寅","丁卯"],["丁巳","戊午"],["丁未","戊申"],["辛未","壬申"]]);const main=rows.slice(0,3);eq(sig(main),["100","000","011","011","010"]);eq(sig(rows),["1000","0000","0111","0110","0100"]);const counts=[groups(main),groups(rows),groups(alt(main,true,false)),groups(alt(main,false,true)),groups(alt(main,true,true)),groups(main.slice(1))];eq(counts,[4,5,3,3,2,3]);eq(rows[1].observed[0]!==rows[1].observed[1],true);return {status:"PASS",signatures:sig(main),counts,scope:"conditional structural comparison only"}}
console.log(JSON.stringify(verify(),null,2));
