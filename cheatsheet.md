# דף עזר: הגדרת Claude Code

## מתי מוסיפים מה

| הבעיה | הפתרון | איפה |
| --- | --- | --- |
| Claude טועה פעמיים באותה מוסכמה | שורה ב-CLAUDE.md | `CLAUDE.md` (בריפו) או `~/.claude/CLAUDE.md` (לכל הפרויקטים שלכם) |
| אתם מדביקים את אותו נוהל בפעם השלישית | skill | `.claude/skills/<name>/SKILL.md` |
| משימת צד מציפה את השיחה, או צריך "פרסונה" אחרת | subagent | `.claude/agents/<name>.md` |
| משהו חייב לקרות בכל פעם, בלי לסמוך על Claude | hook | `.claude/settings.json` |
| Claude צריך מידע ממערכת חיצונית (GitHub, Drive, מסד נתונים) | MCP server | `claude mcp add` |
| ריפו נוסף צריך את אותו סטאפ | plugin | marketplace מחלקתי |

**הכלל החשוב:** הוראה ב-CLAUDE.md או ב-skill היא בקשה. Hook הוא התחייבות.

## פקודות בתוך Claude Code

| פקודה | מה היא עושה |
| --- | --- |
| `/init` | יוצרת טיוטת CLAUDE.md מהריפו |
| `/memory` | פותחת את קבצי ה-CLAUDE.md לעריכה |
| `/agents` | יצירה וניהול של subagents |
| `/hooks` | צפייה ב-hooks שמוגדרים |
| `/mcp` | מצב חיבורי ה-MCP |
| `/plugin` | התקנה וניהול של plugins |
| `/model` | החלפת מודל (`/model sonnet` חוסך מכסה) |
| `/clear` | שיחה חדשה, בלי ההקשר הקודם |
| `/usage` | כמה מהמכסה נוצל |
| Shift+Tab | מעבר בין מצבים, כולל plan mode: Claude מציע תוכנית ומחכה לאישור |
| `@path` | הוספת קובץ מסוים להקשר |
| Esc | עצירת Claude באמצע |

## מבנה של skill

```markdown
---
name: exam-question
description: Write an exam question with a model answer and grading guide. Use when asked for exam or quiz questions.
argument-hint: <topic>
---
Write an exam question about: $ARGUMENTS
1. ...
```

## מבנה של subagent

```markdown
---
name: strict-reviewer
description: Reviews a draft exam for ambiguity and errors. Use before publishing an exam.
tools: Read, Grep, Glob
model: sonnet
---
You are a strict second reader of exams...
```

## מבנה של hook ב-`.claude/settings.json`

```json
{
  "hooks": {
    "PostToolUse": [
      { "matcher": "Edit|Write",
        "hooks": [{ "type": "command", "command": "python3 \"${CLAUDE_PROJECT_DIR}/.claude/hooks/check.py\"" }] }
    ]
  }
}
```

קוד יציאה 2 מה-hook מחזיר את ההודעה שלו (מ-stderr) ל-Claude. ב-`Stop` הוא גם מונע מ-Claude לסיים.

## לקריאה נוספת

- [סקירת יכולות ההרחבה של Claude Code](https://code.claude.com/docs/en/features-overview)
- [Skills](https://code.claude.com/docs/en/skills) · [Subagents](https://code.claude.com/docs/en/sub-agents) · [Hooks](https://code.claude.com/docs/en/hooks-guide) · [Plugins](https://code.claude.com/docs/en/plugins/overview)
