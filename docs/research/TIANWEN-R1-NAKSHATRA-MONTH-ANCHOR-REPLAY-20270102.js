#!/usr/bin/env node
"use strict";

/*
 * Formal compatibility test for the monthly full-moon nakshatra anchors
 * reported by Zhou Liqun (2017) and the P.4058CV day-to-mansion excerpt.
 *
 * This is NOT an astronomical ephemeris, historical calendar reconstruction,
 * or claim that the manuscript has been directly verified from source pixels.
 * It tests only whether a 28-mansion daily cycle, with day 15 anchored to the
 * reported monthly full-moon mansion, reproduces the cited P.4058CV control:
 * day 1/day 29 = 室; day 2/day 30 = 壁.
 */

const MANSIONS = [
  "角", "亢", "氐", "房", "心", "尾", "箕",
  "斗", "牛", "女", "虚", "危", "室", "壁",
  "奎", "娄", "胃", "昴", "毕", "觜", "参",
  "井", "鬼", "柳", "星", "张", "翼", "轸"
];

// Monthly full-moon mansion anchors as listed in Zhou Liqun (2017).
const FULL_MOON_ANCHORS = [
  "翼", "角", "氐", "心", "箕", "女",
  "室", "娄", "昴", "觜", "鬼", "星"
];

function mansionForDay(anchor, day) {
  const anchorIndex = MANSIONS.indexOf(anchor);
  if (anchorIndex < 0) throw new Error("Unknown mansion anchor: " + anchor);
  if (!Number.isInteger(day) || day < 1 || day > 30) {
    throw new Error("Day must be an integer from 1 to 30");
  }
  return MANSIONS[(anchorIndex + day - 15 + 28 * 2) % 28];
}

function buildRows() {
  return FULL_MOON_ANCHORS.map((anchor, index) => ({
    month: index + 1,
    fullMoonAnchor: anchor,
    day1: mansionForDay(anchor, 1),
    day2: mansionForDay(anchor, 2),
    day15: mansionForDay(anchor, 15),
    day29: mansionForDay(anchor, 29),
    day30: mansionForDay(anchor, 30)
  }));
}

function verify() {
  if (MANSIONS.length !== 28 || new Set(MANSIONS).size !== 28) {
    throw new Error("Mansion sequence must contain 28 unique names");
  }
  if (FULL_MOON_ANCHORS.length !== 12) {
    throw new Error("Expected 12 monthly anchors");
  }

  const rows = buildRows();
  for (const row of rows) {
    if (row.day15 !== row.fullMoonAnchor) {
      throw new Error("Day-15 anchor mismatch in month " + row.month);
    }
  }

  const firstMonth = rows[0];
  const p4058cvControl =
    firstMonth.day1 === "室" &&
    firstMonth.day2 === "壁" &&
    firstMonth.day29 === "室" &&
    firstMonth.day30 === "壁";

  if (!p4058cvControl) {
    throw new Error("P.4058CV reported day/mansion control did not match");
  }

  return {
    status: "PASS",
    model: "28-mansion cycle; day 15 anchored to monthly full-moon mansion",
    p4058cv_control: {
      day1: firstMonth.day1,
      day2: firstMonth.day2,
      day29: firstMonth.day29,
      day30: firstMonth.day30
    },
    rows,
    scope: "formal sequence compatibility only; not original-calendar or astronomical verification"
  };
}

if (require.main === module) {
  process.stdout.write(JSON.stringify(verify(), null, 2) + "\n");
}

module.exports = { MANSIONS, FULL_MOON_ANCHORS, mansionForDay, buildRows, verify };
