---
name: new-assignment
description: Create a new course assignment with handout, starter code, reference solution, tests and rubric, following the course repo's CLAUDE.md. Use when asked to create, draft or write an assignment, exercise or homework.
argument-hint: <topic and requirements>
---

Create a new assignment for: $ARGUMENTS

This skill works for any course. The course's own rules (language, folder layout, compiler
flags, forbidden constructs, language of student-facing text, test commands) come from the
repository's CLAUDE.md. Where CLAUDE.md and this skill disagree, CLAUDE.md wins.

1. **Study the course.** Read CLAUDE.md, then read the most recent existing assignment end to end
   and match its structure, tone and level of detail. If the repo has no assignment and CLAUDE.md
   doesn't describe a layout, stop and ask what layout to use.
2. **Specify before coding.** Write the student instructions first: exact input and output formats,
   exit codes or return values, and what happens on every error. If a requirement can't be tested,
   rewrite it until it can.
3. **Write the reference solution**, following every convention in CLAUDE.md.
4. **Derive the starter code** from the solution by removing the core logic. Keep the boilerplate that
   isn't the point of the exercise. The starter code must build.
5. **Write the tests.** Cover the normal case, empty and minimal input, every error the instructions
   promise, unusually large input, and every specified exit code or return value.
6. **Write the rubric**: criteria with points totalling exactly 100, in the format of earlier
   assignments, with evidence a grader can check for each criterion.
7. **Verify** with the test commands from CLAUDE.md. Do not finish while the reference solution fails
   anything. The starter code must build, even though its tests fail.
8. **Test the instructions on a "student".** Copy only the student-facing folder to a fresh temporary
   folder (`mktemp -d`) and delegate to the `student-simulator` subagent with that folder's path.
   Fix every *blocking* ambiguity it reports, then verify again.
9. **Report**: estimated student hours, topics covered, and the ambiguities the simulator found and
   how you resolved them.
