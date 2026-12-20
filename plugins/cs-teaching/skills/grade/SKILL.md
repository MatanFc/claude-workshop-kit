---
name: grade
description: Grade a student submission against its assignment's rubric and draft feedback for the student. Use when asked to grade, check or give feedback on a submission.
argument-hint: <path to the submission>
---

Grade the submission at: $ARGUMENTS

Course rules (test commands, forbidden constructs, feedback language) come from CLAUDE.md.
The submission is read-only: never edit, move or "fix" it.

1. **Find the assignment** the submission belongs to, and read its rubric and student instructions.
2. **Run the checks** the course uses (see CLAUDE.md) against the submission, without copying it
   into the assignment folder. Search the code for anything CLAUDE.md forbids.
   If a test hangs or crashes, find out why from the code. Don't stop at "timed out".
3. **Score every rubric criterion**, each with its evidence: a test name, or a file and line number.
   Apply the rubric's deductions exactly.
4. **Write the feedback** to `grading/<assignment>/<student_id>.md` using
   [feedback-template.md](feedback-template.md), in the language CLAUDE.md sets for students, with
   code and commands left in English. Be specific and kind: say what to change, not only what is wrong.
5. **Reply** with the total, the single most important issue, and every judgment call you made.
   A lecturer reviews every grade before release, so surface doubts instead of hiding them.
