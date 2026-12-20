# סדנה: להגדיר את Claude Code לצרכים שלנו

ערכת העבודה לסדנה למרצי מדעי המחשב. בסדנה ניתן ל-Claude Code את אותה משימה חמש פעמים: לכתוב מטלה חדשה לקורס מערכות הפעלה. בכל פעם נוסיף שכבת הגדרה אחת ונמדוד את התוצאה בלוח ניקוד של 8 קריטריונים.

| שלב | מה מוסיפים | איפה זה יושב |
| --- | --- | --- |
| stage-0 | כלום: Claude Code ללא שום הגדרה | — |
| stage-1 | `CLAUDE.md`: מוסכמות הקורס | `CLAUDE.md` |
| stage-2 | Skills: `/new-assignment`, `/grade` | `.claude/skills/` |
| stage-3 | Subagent: `student-simulator` שמנסה לפתור את המטלה כמו סטודנט | `.claude/agents/` |
| stage-4 | Hooks + permissions: כללים שנאכפים בכל פעם, לא רק מתבקשים | `.claude/settings.json`, `.claude/hooks/` |
| stage-5 | Plugin מחלקתי: אותם כלים, מותקנים בפקודה אחת לכל קורס | התיקייה `plugins/` כאן |

## לפני הסדנה (10 דקות)

1. התקינו את Claude Code לפי [מדריך ההתקנה](https://code.claude.com/docs/en/setup) והתחברו עם חשבון ה-Pro: הריצו `claude` פעם אחת.
2. ב-macOS התקינו את כלי הפיתוח: `xcode-select --install`. ב-Windows עבדו בתוך WSL (Ubuntu).
3. שכפלו את שני הריפו זה לצד זה:

```
mkdir claude-workshop && cd claude-workshop
git clone https://github.com/MatanFc/claude-workshop-kit.git
git clone https://github.com/MatanFc/os-course-demo.git
bash claude-workshop-kit/scripts/preflight.sh
```

אם `preflight.sh` מסיים ב-"All set", אתם מוכנים.

## במהלך הסדנה

כל הפקודות רצות מתוך התיקייה `os-course-demo`.

**מעבר לשלב** (שומר את מה ש-Claude יצר בשלב הקודם בתיקייה `../runs/`, כדי שתוכלו להשוות):

```
../claude-workshop-kit/scripts/stage.sh 1
```

אחרי כל מעבר שלב פתחו session חדש של Claude Code (`/exit` ואז `claude`), כדי שייטען הסטאפ של השלב.

**ה-prompt של ההדגמה** (אותו prompt בכל שלב):

```
Create assignment 2 for the OS course: a mini shell that supports pipes (|), input/output redirection (<, >) and background jobs (&). Include the student handout, a reference solution, and tests.
```

בשלבים 2–4 אפשר להפעיל אותו גם כ-skill: `/new-assignment` ואחריו אותו תיאור.

**ניקוד התוצאה:**

```
python3 ../claude-workshop-kit/scripts/score.py
```

**התקנת ה-plugin** (שלב 5), מתוך session של Claude Code:

```
/plugin install cs-teaching --marketplace MatanFc/claude-workshop-kit
```

אחר כך: `/cs-teaching:new-assignment` ו-`/cs-teaching:grade`.

## חשוב לדעת על מכסת השימוש

תוכנית Pro כוללת מגבלת שימוש לכל חלון של חמש שעות, והיא משותפת ל-Claude Code ולצ'אט. כדי לא להיתקע באמצע:
- בשלבים שאתם מריצים בעצמכם, עבדו עם Sonnet: `/model sonnet`.
- בסדנה תריצו בעצמכם את stage-0 ואת stage-4 (לפני ואחרי). את שלבי הביניים נראה על המסך.
- את שאר הזמן נשקיע בתרגילים על **הקורס שלכם**, בתיקייה [exercises](exercises/).

## מה יש כאן

```
exercises/      תרגילים מעשיים על הקורס שלכם (CLAUDE.md, skill, subagent, hook)
templates/      תבנית CLAUDE.md לקורס
cheatsheet.md   דף עזר: מתי מוסיפים מה, ופקודות שימושיות
plugins/        ה-plugin המחלקתי cs-teaching (skills, subagent, hook)
scripts/        preflight.sh, stage.sh, score.py
facilitator/    הערות למנחה: חזרה, תזמון, גיבוי
```
