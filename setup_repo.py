"""Create missing week placeholders for the 24-week field guide.

This is a maintenance helper, not a repository generator. It creates a
week's `README.md` and `resource-notes.md` only when they are missing, using
the layout already present in the repository:

- Weeks 1 and 2 keep notes inside their materials folders.
- Weeks 3 through 24 keep notes at the week root.

Existing files are never overwritten. Run the script from the repository
root with:

    python setup_repo.py
"""

from pathlib import Path

root = Path.cwd() / "agentic-ai-24-week"
weeks_root = root / "weeks"

README_TEMPLATE = """# Week {week:02d} - Awaiting Resources

**Official week title:** To be confirmed from the official materials  
**Status:** Not started  
**Date / schedule:** Week {week:02d} of 24

## Learning objectives

- To be added from the official materials.

## Resources

| Resource | Type | Link | Why it matters | Status |
|---|---|---|---|---|
| Resource 1 | To classify | Add link | Add after review | Not started |

## Weekly checklist

- [ ] Review all assigned resources.
- [ ] Complete the hands-on task.
- [ ] Record notes and questions in `resource-notes.md`.
- [ ] Link any personal deliverable.
- [ ] Update the roadmap.

## Related files

- [Resource notes](<{notes_link}>)
- [24-week roadmap](../../ROADMAP.md)
- [Back to the program overview](../../README.md)
"""

NOTES_TEMPLATE = """# Week {week:02d} - Resource Notes

## Official topic

_To verify from source materials._

## Key concepts

_To add after review._

## Notes by resource

_Add a subsection for each resource, including its link, purpose, useful takeaways, and questions._

## Questions to revisit

_Add questions as they come up._

## My summary

_Write in your own words._
"""


def notes_relpath(week: int) -> str:
    """Return the notes path used by the existing layout for a week."""
    if week == 1:
        return "Week 1 resources/resource-notes.md"
    if week == 2:
        return "resources/resource-notes.md"
    return "resource-notes.md"


def main() -> None:
    created = 0
    skipped = 0

    for week in range(1, 25):
        week_dir = weeks_root / f"week-{week:02d}"
        week_dir.mkdir(parents=True, exist_ok=True)

        notes_rel = notes_relpath(week)
        notes_path = week_dir / notes_rel
        notes_path.parent.mkdir(parents=True, exist_ok=True)

        files = (
            (
                week_dir / "README.md",
                README_TEMPLATE.format(week=week, notes_link=notes_rel),
            ),
            (notes_path, NOTES_TEMPLATE.format(week=week)),
        )

        for path, content in files:
            if path.exists():
                skipped += 1
                continue
            path.write_text(content, encoding="utf-8")
            created += 1

    print(f"Created {created} files; skipped {skipped} existing files under {weeks_root}")


if __name__ == "__main__":
    main()
