# Exp19 v2 — דוח בנייה (2026-12-30, CPU בלבד)

סטטוס: נבנה, לא הוקפא, לא הושק GPU, אין פלט מודל. v1 הקפוא לא נגע
(תיקייה נפרדת `experiment_19_v2_dismantling/`).

## מה השתנה מ-v1 (לפי EXP19_V2_PROTOCOL_DRAFT.md)
- Seeds טריים: main 20270120, smoke 20270121; מאגרי שמות חדשים
  (מומצאים, כי מדבריות=Exp18 וקונסטלציות=Exp12 התגלו בחפיפה בבנייה
  ונדחו — מתועד כאן, seed לא הוחלף).
- A2 M5 הוסר כשער חוסם (main+smoke): pred-YES תיאורי בלבד.
  Degenerate-only stop: A2 pred-YES >=0.98 או <=0.02 בכל 3 ה-skins
  (`a2_degenerate`, נבדק ביחידה כולל דפוס ה-smoke של v1 שאינו degenerate).
- A1 M1-M5 ו-A2 M1-M3 ללא שינוי; estimands/thresholds כ-v1.
- `smoke_gate.py` fail-closed: raw predictions חסר/חלקי =
  Infrastructure FAIL (exit 2), בלי ורדיקט מדעי.

## אימות (הרצות בפועל)
- tests: 19/19 PASS (17 מקוריים + 2 v2).
- validate_build: ALL PASS, כולל אפס חפיפה מול Exp12/14/15/16/17/18
  ומול Exp19 v1 main+smoke (graph-hash/fact/blob/instance).
- Leakage: max heuristic 0.5463 (שער 0.55 — קרוב, מתועד); MI=0.
- Sham length: word ratio 0.9885-0.9905 בכל 1,296 הזוגות.
- Dataset: 432 גרפים / 3,888 שורות; smoke 36/216 (108 לזרוע).
  Blinded sha256: da0b879c11b1767c5892a50d2b4af09af61d7d390bf1155abd3f5aaa9de73f53

## לפני freeze/השקה
1. Red-team לטיוטת v2 (במיוחד degenerate bound).
2. Freeze; חבילה APPROVED=False; GPU חינמי T4 בלבד (~5.5h Stage 1;
   מכסה אחרונה נצפתה 14h55m/30h).
3. Mistral revision עדיין לא נעוץ — Stage 2 חסום עד נעיצה.
