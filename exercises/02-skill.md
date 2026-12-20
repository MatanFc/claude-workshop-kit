# תרגיל 2: skill ראשון

**המטרה:** להפוך משימה שאתם עושים שוב ושוב לפקודה אחת.

רעיונות: `/exam-question` (שאלת מבחן + תשובה + מחוון), `/grade` (בדיקת הגשה לפי מחוון), `/explain-for-students` (הסבר מושג ברמת הקורס), `/weekly-quiz`.

1. בחרו משימה אחת. כתבו לעצמכם, בלי Claude, את השלבים שאתם עושים בפועל.
2. צרו את הקובץ `.claude/skills/<name>/SKILL.md`. אפשר להיעזר בדוגמאות שבריפו `os-course-demo` (ענף `stage-2`):

```markdown
---
name: exam-question
description: Write an exam question with a model answer and grading guide. Use when asked for exam or quiz questions.
argument-hint: <topic>
---
Write an exam question about: $ARGUMENTS
1. Read CLAUDE.md for the course level and language.
2. ...
```

3. פתחו session חדש, הקלידו `/` ומצאו את ה-skill ברשימה. הריצו אותו פעמיים על נושאים שונים.
4. מה דרש תיקון? תקנו את ה-SKILL.md, לא את התוצאה. ככה זה משתפר לפעם הבאה.

**שימו לב:** ה-`description` קובע מתי Claude יבחר ב-skill לבד. כתבו בו מתי להשתמש, לא רק מה הוא עושה.
