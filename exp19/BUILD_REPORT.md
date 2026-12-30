# Exp19 — דוח בנייה (BUILD_REPORT)

נבנה על CPU בלבד, 2026-12-30. **לא הוקפא, לא הושק GPU, אין שום
פלט מודל.** הפרוטוקול נשאר `EXP19_PROTOCOL_DRAFT.md` (טיוטה).
Freeze והשקה ממתינים לביקורת בריצת הסטטוס הבאה.

## מה נבנה

- `exp19/` — חבילה עצמאית במבנה Exp18: `generate.py` (גרפים
  טריים, seed 20270110 כמוצע בטיוטה), `prompts.py`,
  `grammar.py` (מצב connected ל-A1, מצב sham ל-A2),
  `enumeration.py` (parser + M1–M5 לכל זרוע), `inference.py`
  (early-stop ל-A0, logit-masking ל-A1/A2), `runner.py`
  (checkpoint לכל stage+arm), `analysis.py` (§3 בטיוטה בדיוק),
  `skins.py` (זהה ל-Exp18/Exp15).
- Dataset: 432 גרפים × 3 skins × 3 arms = **3,888 שורות**
  Stage 1 (1,296 לכל זרוע); Stage 2 = תת-קבוצת A0/A1,
  2,592 שורות, אותם גרפים (paired, מוצהר). Strata:
  k{1,2,3} × label{YES,NO} × hops{3,4,5}, 24 גרפים לתא;
  YES/NO 216/216 בכל תא (skin, arm); verdict_map מאוזן מול
  label (108 בכל שילוב). תקציבי confound כמו Exp18: F=3·hops+
  {8,9,10} facts, בדיוק 4 negated, 14+2·hops entities, pad
  מנותק מהשרשראות.
- Smoke נפרד: seed 20270111 (מוצע בבנייה, לאשר ב-freeze),
  מאגר שמות נפרד, 36 גרפים × 3 skins × {A1,A2} =
  **108 שורות לזרוע, 216 סה"כ**. Smoke של Stage 2 = תת-קבוצת
  A1 (108).
- A0 ו-A1 זהים מילה-במילה ל-Exp18 v2 (system prompt, פורמטים,
  user_prompt, ו-choice sets של הגרמר — נבדק מול מודול Exp18
  עצמו ב-`scripts/validate_build.py`). A1 מקבל adjacency
  מ-endpoints גלויים בפרומפט בלבד (`scaffold_adjacency.json`,
  1,404 רשומות = A1 main+smoke; אין holds/label/chain).
- A2 sham: exactly-k שורות, min..max links, link marks, P/Q
  counterbalanced, ANSWER חופשי — אבל כל fact ID בכל slot
  (אין connectivity, אין endpoint, אין [NONE]), ו-verdict
  חופשי לחלוטין (לא מוכרח ע"י marks/אורך/terminal).
- `scripts/`: generate_dataset, validate_build, run_stage
  (שערי smoke/Stage-2/revision נעוץ), smoke_gate, analyze,
  make_package, mock_synthetic. `kaggle/`: notebook
  (APPROVED=False), הוראות, verify_environment, חבילת tar.gz.
- Labels/key/IR של ה-main נשארים offline
  (`dataset/*.locked.jsonl`) ולא נכנסים לחבילת Kaggle; smoke
  key/IR בחבילה במכוון (שער לפני main, כמו Exp18).

## תוצאות בדיקות (הרצות בפועל)

- `python3 -m unittest discover -s tests`: **17/17 PASS**
  (grammar A1 oracle + connectivity, A2 any-ID + verdict-freedom
  לשני הטוקנים בכל מצב marks/אורך, parser, M4 לא-מגודר ב-A2,
  איזון strata, אורך sham בכל 1,296 הזוגות, דטרמיניזם,
  analysis סינתטי עם ערכים ידועים, runner mock + resume +
  סירוב leak fields).
- `python3 scripts/validate_build.py`: **ALL PASS** (44 בדיקות:
  hashes, ספירות/איזון, allowlist, rebuild זהה, skins verbatim
  Exp15, A0/A1 verbatim Exp18 כולל choice sets, adjacency רק
  A1, leakage, sham length, ground truth מה-IR, polarity
  3,888 שורות, חפיפות, תוכן חבילה).
- Leakage: max heuristic **0.5139** (שער 0.55); MI של
  skin/arm/k/hops/verdict_map מול label = **0** כולם.
- אורך sham: יחס מילים A2/A1 בפרומפט המלא **0.9884–0.9905**
  (ממוצע 0.9896) בכל 1,296 הזוגות — בתוך ±5%. יחס chars
  0.9749–0.9865. יחס tokens אמיתי ייבדק ב-smoke עם ה-tokenizer.
- Mock plumbing: smoke mock מלא 108+108 שורות; smoke_gate
  נכשל כצפוי על mock שתמיד NO (A1: M4+M5; A2: M5 בלבד, M4
  לא מגודר) — מכניקת השער עובדת. ה-mock חשף ותוקן באג
  (slot [NONE] ראשון ב-A1).
- Mock סינתטי ל-analysis (לא ראיה,
  `results/mock_synthetic_NOT_EVIDENCE/`): D_A0=+200pp,
  D_A1=0, D_A2=+50pp, Δ_sham=+50pp MATERIAL, P3 עובר,
  S1 gaps=0, S2 pooled — סיווג
  INTEGRATION-CONNECTIVITY+GENERALIZES+STRENGTH-RESOLVED,
  כמצופה מהבנייה. בדיקת gate-fail נותנת INCONCLUSIVE-GATE.

## Leakage / overlap audit

אפס חפיפה מול Exp12/14/15/16/17/18 (כולל Exp18 v1+v2+smoke)
בכל המדדים: graph hash (IR של Exp15/16/17/18; ל-Exp12/14 אין
IR, שם blob-hash מכסה), fact text, row blob hash, instance
names. גם smoke מול main: אפס. פירוט:
`dataset/overlap_audit.json`. ה-seed 20270110 לא יצר חפיפה —
לא הוחלף.

## החלטות בנייה שדורשות אישור ב-freeze

1. **hops {3,4,5}, לא {2,3,4}**: הטיוטה כותבת hops{2,3,4}
   "כמו Exp18", אבל ב-Exp18 hops הם {3,4,5}. נבנה כמו Exp18
   בפועל, אחרת A1 אינו רפליקציה וחישובי ה-power מהטיוטה לא
   תקפים. אם הכוונה הייתה {2,3,4} — זה שינוי פרוטוקול
   שדורש בנייה מחדש, לא תיקון שקט.
2. Smoke seed 20270111 ומאגרי שמות (rivers/mountains) — מוצעים
   בבנייה, לאשר ב-freeze.
3. ספי smoke ל-A2: M1/M2≥0.95, **M3≥0.50** (main 0.55 פחות
   היסט ה-smoke של Exp18), M4 לא מגודר, M5 טווחי smoke.
   מוצהר לפני כל פלט.
4. Bootstrap seed 20270112; Holm family גודל 2 עד שיש Stage 2,
   אז 3 (P3 נכנס).
5. תווית FIDELITY-GAP-PERSISTS נקבעת לפי S1 derived gap
   (ראשי); link gap מדווח עם material flag משלו.
6. ניסוח פרומפט A2: הוסרה הוראת ה-connectivity וה-verdict
   מוגדר כשיפוט המודל (טוקני P/Q שומרים משמעות
   complete/broken counterbalanced). ההבדל A1–A2 הוא
   connectivity+forcing כחבילה, כמוצהר בטיוטה.
7. Stage 2 revision של Mistral-7B-Instruct-v0.3 **לא נעוץ**
   (`runner.STAGES[2].revision=None`; run_stage מסרב HF
   Stage 2 עד נעיצה). Fallback מוצהר: Llama-3.1-8B-Instruct.

## מגבלות

- אין human QA (מגבלה רשומה, כמו Exp16/18).
- אורך sham נבדק במילים/chars; tokens ייבדק ב-smoke.
- A2 verdict עם משמעות מוצהרת אך חופשי: derived accuracy של
  A2 מדווח, לא מגודר, ולא מתפרש כ-faithfulness.
- Stage 2 אותם גרפים כמו Stage 1 (paired by design, מוצהר);
  טריים רק ביחס למודל השני.
- P1 מזהה Δ_sham חומרי (≥20pp) בלבד; אפקטים קטנים לא
  ייפתרו ב-n=432 (כמוצהר בטיוטה §5).

## מה נשאר לפני freeze והשקה

1. ביקורת ואישור החלטות 1–7 למעלה; הקפאת פרוטוקול סופי
   (עדכון הטיוטה לגרסה קפואה + hash).
2. נעיצת revision של Mistral (או בחירת fallback) לפני כל
   פלט Stage 2.
3. אישור GPU מפורש; העלאת החבילה כ-dataset פרטי ל-Kaggle,
   T4 בלבד, בלי כרטיס.
4. הערכת GPU (קצב Exp18, ~733 שורות/שעה): Stage 1
   3,888+216 smoke ≈ **5.5 שעות**; Stage 2 2,592+108 ≈
   **3.8 שעות**; סה"כ ≈ **9.3 שעות** T4 חינמי, ניתן לפיצול
   בין שבועות מכסה, checkpoint לכל זרוע. Stage 2 רק אחרי
   manipulation PASS של Stage 1 בניתוח offline.
