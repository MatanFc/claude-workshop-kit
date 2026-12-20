# תרגיל 3: subagent

**המטרה:** "קורא שני" שעובד בהקשר נפרד, עם הוראות והרשאות משלו, ומחזיר רק סיכום.

רעיונות:
- `strict-reviewer`: עובר על טיוטת מבחן ומחפש ניסוחים דו-משמעיים, שאלות שאפשר לענות עליהן בשתי דרכים, וטעויות בפתרון.
- `student-simulator`: מנסה לפתור את המטלה מתוך ההוראות בלבד (ראו `os-course-demo`, ענף `stage-3`).
- `ta-on-call`: עונה על שאלות סטודנטים מהפורום, ברמת הקורס, בלי לחשוף פתרונות.

1. הריצו `/agents` וצרו agent חדש ברמת הפרויקט, או כתבו בעצמכם את `.claude/agents/<name>.md`:

```markdown
---
name: strict-reviewer
description: Reviews a draft exam or assignment for ambiguity and errors. Use before publishing.
tools: Read, Grep, Glob
model: sonnet
---
You are a strict second reader. ...
```

2. הגבילו את `tools` למה שבאמת צריך. למבקר מספיקים כלי קריאה.
3. בקשו מ-Claude: `Use the strict-reviewer agent on <file>`. שימו לב שהשיחה הראשית מקבלת רק את הסיכום.
