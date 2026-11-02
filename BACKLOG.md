# VP6 backlog

- **[Education]** Take the education work out of VP6: it lives in its own project now, the
  education project beside VP6 (`../education`, with its own `BACKLOG.md`). Do this item only
  once that project has imported vp6edu (its first backlog item), so nothing is lost. What
  VP6 keeps, because it is useful without the courses: the Graph control, maths in Markdown
  (vp6help's `tex.py`/`texdraw.py`, `vpMarkdownMath`), `vp6.runner.try_forms`, `_PanelHost`,
  and everything else listed as kept below.
- **[Education]** Make the Graph independent of vp6edu (VP6 must not need it):
  - the reader of typed maths that `graph.function_of` uses (`vp6edu.answers.read` and the
    node tree `_python` walks) moves into VP6, e.g. `vp6/mathreader.py` (pure Python,
    `read`, `Unreadable`); vp6edu will import it from there (or keep its own copy);
  - `Graph.Intervals` and an interval `Answer` return VP6's own `Interval` (Low, High,
    LowClosed, HighClosed), with the same fields as `vp6edu.answers.Interval` so lessons
    still check it;
  - the Kitchen Sink's pgGraph page checks placed answers without `vp6edu.answers` (it
    compares with the expected point, line or intervals itself);
  - `tests/test_graph.py` stops importing vp6edu (its answer tests move to the education
    project); the docs (`docs/api.md`, the Graph's generated section) stop naming vp6edu.
- **[Education]** Remove the lessons from the IDE:
  - the New Project dialog's Education tab (`TAB_NAMES`' "education", `_education_tab`, the
    `lesson` result action, the settings `education/tab`; a remembered `newproject/tab` of
    "education" falls back to New);
  - Help > Education, View > Lesson Window, `MainWindow.open_lesson`/`show_lesson`/
    `lesson_windows`, the Lesson icon (`icons._lesson`);
  - `vp6/ide/lessonwindow.py`, `vp6/ide/learningpath.py`, `vp6/ide/logic/education.py`
    (they go to the education project's own app: copy them there first);
  - `Project.lesson` (the `.vp6p` key): old projects that have it still open, the key is
    ignored and dropped when saved;
  - their tests (`tests/test_lessons.py`, the Education tab's and Lesson window's tests in
    `test_ide.py`/`test_ide_logic.py`, if any).
- **[Education]** Remove vp6edu from VP6:
  - `packages/vp6edu/` (the code, the subjects with Prealgebra 2e's lessons and labs, the
    other books' `book.json`, LICENSE);
  - the dependency in `pyproject.toml` (`vp6edu>=0.1.5`) and `tests/test_packaging.py`'s
    check of it; the install lines in `README.md` and `docs/development-guide.md`, and its
    part of the development guide's packaging section;
  - `tests/test_vp6edu.py`, `tests/test_answers.py`, the test that runs `vp6edu-check
    --labs`, and `tests/test_docs.py`'s exception for lessons' `exercises.py`;
  - `docs/education.md` (and from `vp6/helpdocs.py`'s `DOCUMENTS`, `README.md`'s table),
    the Lessons section of `docs/ide.md`, every vp6edu file in `docs/source-reference.md`,
    the vp6edu names in `docs/api.md`; `runner.try_forms`' docstring no longer names
    `vp6edu-check`;
  - CLAUDE.md: its course notes (OpenStax's licence and tables of contents, multiple
    choices, lesson files, lab forms, Python 3.10, Be Prepared links, `python -m` tests)
    move to the education project's CLAUDE.md; the install line and vp6edu's mentions go.

  FEATURES.md keeps its history. Then `grep -ri "vp6edu\|prealgebra" vp6 tests docs` finds
  nothing, no lesson code is left over, the Kitchen Sink still shows every feature, and the
  suite passes in a fresh venv without vp6edu installed.
