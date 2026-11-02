# VP6 features

**Version:** 0.4.75
**Date:** 2026-11-01

## The courses move out of VP6

- The courses are a project of their own now, beside VP6: vp6edu with Prealgebra 2e, its tests and the guide to writing lessons, planned there to deliver lessons where a learner needs them (placement tests and a map of skills)
- VP6 no longer has them: no `packages/vp6edu`, no Education tab in the New Project dialog, no Help > Education, no View > Lesson Window, and VP6 doesn't depend on vp6edu; a project file with a `lesson` key still opens (the key is dropped when it's saved)
- The Graph reads typed maths itself (`vp6.mathreader`: `read`, `Unreadable`, `Interval`): `AddFunction("2x + 1")` and the rest work as before, and placed intervals are `mathreader.Interval`s, which the courses still check
- Kept in VP6: the Graph, maths in Markdown and in the help, `vp6.runner.try_forms`, and the New Project dialog remembering its tab
- Fixed: a control's event bridge could get a Qt event before it knew its control, an error printed while a form was being made

**Version:** 0.4.74
**Date:** 2026-11-01

## Education: Prealgebra 2e written in full

- Chapters 2–11 of *Prealgebra 2e* written as chapter 1 is: The Language of Algebra, Integers, Fractions, Decimals, Percents, The Properties of Real Numbers, Solving Linear Equations, Math Models and Geometry, Polynomials, Graphs: 50 sections, each with objectives, Be Prepared, worked examples, Try Its, key concepts, 10–13 exercise makers and a lab, and each chapter's review and practice test (75 lessons in all)
- Labs for every lesson: an order-of-operations stepper, like-term tiles, balances, a hundred chart with the sieve of Eratosthenes, factor trees, integer counters with neutral pairs, fraction bars and circles, an area model, a zooming decimal number line, long division that marks the repeat, dot plots and dice, a till, interest graphed, the sets of real numbers, a unit converter, an undo machine, a triangle and shapes with draggable corners, boxes and their nets, the box method for binomials, powers of ten, a geoboard, intercepts to drag; a game for each review (with a best score) and a calculator or checker for each test
- Exercises in chapter 11 place points and lines on a Graph
- vp6edu 0.1.5: `Number(..., form="primes")` checks a prime factorization (`2^3 × 3^2 × 5`), saying which factor isn't prime

## The education plan moves out

- The backlog now plans the courses' move to a project of their own (no code changes yet): VP6 keeps the Graph, maths in Markdown and `try_forms`, makes the Graph independent of vp6edu, then removes the Education tab, the Lesson window, vp6edu and Prealgebra 2e's lessons; the education project takes them over and delivers lessons by placement tests and a map of skills

**Version:** 0.4.73
**Date:** 2026-10-27

## Education: multiple choices as buttons

- A multiple choice in a lesson (a Try It or an exercise) is answered with buttons under the question, not typed: radio buttons when one option is right (a, b, c or d), check boxes when every option that's right is to be checked (a, b, c, a and b, a and c, b and c, all of them, or none of them)
- With check boxes, checking nothing answers "none of them"; checking some of the right ones says how many more there are (vp6edu 0.1.4: `Choice([], options)` for none, `"none"` typed)
- The pilot chapter's questions no longer list their options in the text; `vp6edu-check` warns of a `Choice` without options, and Writing Lessons says how to write each kind

**Version:** 0.4.72
**Date:** 2026-10-27

## Education: the Education tab and the first chapter

- The New Project dialog's Education tab (also Help > Education): choose a subject and see its learning path drawn as a map of books, each with its title and a progress bar of the lessons done, arrows to the books that follow and the Statistics branch leaving Intermediate Algebra; it scrolls when wider than the dialog, light and dark
- Choose a book on the map (click or arrow keys) to list its chapters and lessons with their states: not started, in progress, done, or greyed out while not written yet; under the list, the lesson's objectives and the lessons before it
- Open makes or reopens the lesson's project under the Location (`VP6 Lessons` in the projects' folder by default) and opens it with its Lesson window; the tab, the subject and the book are remembered
- Prealgebra 2e's chapter 1, Whole Numbers, written in full as the model for every later chapter: five lessons (whole numbers, adding, subtracting, multiplying, dividing), each with objectives, a Be Prepared check linking back to the lessons it needs, worked examples and Try Its, key concepts, 12 to 13 generated exercises with word problems, and a lab: place value with draggable digits and rounding on a number line, column addition step by step, subtraction as hops on a number line, arrays and area with partial products, counters shared into groups with a remainder
- The chapter ends with a review (an arithmetic game as its lab, keeping its best score) and a practice test (a whole-number calculator to extend)
- Links to other lessons in a lesson's text open them; chapters can end with a review and a test (vp6edu 0.1.3: lesson kinds, `label`, `heading`, `answer_of`)
- `vp6edu-check` checks written lessons in depth: formulas laid out, Try Its' answers, links to lessons, a section's parts, 10–20 exercises each tried over many seeds (`--seeds`), and with `--labs` every lab's forms run offscreen; the tests run it
- Writing Lessons (`docs/education.md`, also in VP6's help): Markdown and maths, `exercises.py` and the answer kinds, the lab project, attribution, `vp6edu-check`

**Version:** 0.4.71
**Date:** 2026-10-27

## Education: lesson projects and the Lesson window

- A lesson becomes a VP6 project made from its lab, in `VP6 Lessons/<subject>/<book>/<section>`; its project file says which lesson it is (`"lesson"`) and has the lesson's title as its Description; opened again, the same project comes back with the student's changes
- Opening such a project opens the Lesson window beside its forms (View > Lesson Window), with three tabs: the lesson with its maths and Try Its checked in place, the attribution and a link to the section on openstax.org; the exercises one after another, typed or placed on a Graph (a point, a line, intervals on a number line), with Check, Hint, Show Solution, New Numbers, Next Exercise and a score; the lab, what to try with it, Run the Lab (F5) and its forms
- Previous Lesson and Next Lesson along the learning path; progress kept per lesson in the IDE's settings (read, exercises right and tried, the lab run; not started, in progress or done), with Reset Progress
- Lessons' `lesson.md`: Try It answers as `answer` blocks, the Lab tab's text from its `## Lab` section; vp6edu 0.1.2: an exercise can be answered on a Graph (`Exercise.graph`)
- Light and dark

**Version:** 0.4.70
**Date:** 2026-10-27

## The Graph control

- A coordinate plane for mathematics (Toolbox: Graphics): axes, a grid with finer lines between, numbered ticks that fit (or `XStep`/`YStep`), ticks in multiples of π for trigonometry (`PiTicks`), equal or free scales, the axes' names (with maths), panned by dragging and zoomed with the wheel, `ZoomToFit`, `ResetView`
- Functions as Python functions or as typed maths (`"2x + 1"`, `"x²"`, `"sin x"`, `"y = 1/(x - 2)"`, read as answers are), over a domain; asymptotes and holes are left unjoined; parametric and polar curves; points (closed or open), segments, rays, lines, vectors, polygons, regions shaded between curves, inequalities shaded where they hold (their edge dashed when strict), labels with maths
- Lines, segments, vectors and polygons can follow points the user drags; a point can slide along a curve (`On`); `PointMoved(Item)` as it moves, in steps of `Snap`
- A number line mode: open and closed points, intervals with arrows for no end
- A data mode for statistics: histograms (Sturges' rule or bins of your own), dot plots, box plots (the quartiles as OpenStax's statistics takes them), scatter plots with the least-squares line, its slope, intercept and correlation; the view fits the data
- `Click(X, Y)` and the mouse events in the graph's coordinates; answers placed with the mouse (`PlaceMode`: a point, a line through two points, intervals on the number line), read as `Answer` in the shapes `vp6edu.answers` checks
- Each plot is a `GraphItem` in `Items` (by Index or Key), with its color (the next of six, light or dark, unless set), width, style, fill, label and its own values; changing one redraws the graph
- The graphics methods draw in the graph's coordinates over the plots, in Paint or kept as the view moves; `Picture`, `EditCopy`; light and dark
- The Kitchen Sink's Graph (mathematics) page: functions and dragged points, trigonometry, inequalities, a number line and a point to place and check, statistics, a scatter plot

**Version:** 0.4.69
**Date:** 2026-10-26

## Education: checking answers

- vp6edu 0.1.1 with `vp6edu.answers` (pure Python, no sympy): a student's typed maths read leniently: `2x`, `x^2`, `x²`, `3(x+1)`, `sqrt(x)`, `√x`, `π`, `½`, mixed numbers (`2 1/3`), percents, `1,000`, `×`, `÷`, `−`, `|x|`, `sin^2 x`, scientific notation; when it can't be read, the message says why
- Answers of every kind, each checked as right, not yet or unreadable, with a message: a choice (one or many, by letter, number or the option's text); a number (exact with fractions, within a tolerance, rounded to some places, in a form: integer, fraction, simplest form, mixed number, decimal, percent, scientific notation, simplified roots; with units, converted when allowed); an expression (equal at random points, exactly where it can be; simplified, expanded, standard or completely factored when asked); an equation (the same equation however written; slope-intercept or standard form, solved for a letter); an equation's solutions as a set (`x = ±3`, no solution, all real numbers); an inequality's solution in inequality or interval notation, or as a number line's intervals; an ordered pair or tuple; a point or a line placed on a graph
- Known mistakes get their own feedback: a sign error, the reciprocal, an unsimplified answer, the wrong form, rounding, an approximation where the exact value is wanted, a percent or place value slip, missing or other units, coordinates swapped, an endpoint included or not, an inequality pointing the wrong way, the right slope with the wrong intercept; lessons add their own
- Exercises: a prompt (Markdown with maths), an answer, hints given one at a time, a worked solution; made by the functions in a lesson's `exercises.py` from a seeded random generator, so each try can have new numbers; `verify` checks that every exercise's own answer passes over many seeds

**Version:** 0.4.68
**Date:** 2026-10-26

## Mathematics in Markdown

- Formulas in TeX: `$…$` in the text, `$$…$$` displayed on lines of their own (centred), in VP6's help and help files made with vp6help, in the MarkdownBox's visual editor and preview, and in the Claude and Codex chats' answers
- Laid out as TeX does: its spacing between symbols (ordinary, operators, binary, relations, opening, closing, punctuation), display and text styles, scripts and scripts of scripts smaller, fractions on the maths axis, roots, big operators centred on the axis with their limits below and above when displayed
- The TeX that lessons need: fractions and binomials, exponents, subscripts and primes, roots, Greek letters, relations, operators and arrows (negated with `\not`), absolute values, norms and delimiters that grow (`\left`, `\middle`, `\right`, `\big` to `\Bigg`), sums, products, integrals and limits with their bounds, functions, matrices, `cases`, `aligned`, `gathered`, `array`, text, fonts (`\mathbb{R}`...), accents and vectors, `\overline` for repeating decimals, rays and lines, braces, `\overset`, `\boxed`, `\cancel`, colours, spaces and styles; commas between digits separate thousands
- Drawn in the text's font, size and colour, light or dark, sharp at any resolution, on the text's baseline; zooming the help makes them bigger; a formula that can't be read shows its source in red (its tooltip says why)
- `$5 and $10` stays text, `\$` is a dollar sign, code is never maths
- The source stays `$…$` in the MarkdownBox's `Text`; copying formulas gives their TeX, pasting `$…$` text makes formulas, the source editor colors them, a dollar typed in the visual editor is written as `\$`
- `ApplyFormat(vpMarkdownMath)`: the TeX selected becomes a formula, a formula becomes its TeX again to edit (in the source: `$` around the selection); the Kitchen Sink's Markdown page has a Math button and formulas
- vp6help 0.1.1: `vp6help.tex` (pure Python: finding formulas in Markdown, reading TeX, laying it out as text, rules and shapes) and `vp6help.texdraw` (Qt: measuring a font, painting, formulas as inline objects in a `QTextDocument`); its README and VP6's API reference list the TeX understood

**Version:** 0.4.67
**Date:** 2026-10-26

## Education

- vp6edu, the courses, a package of its own that VP6 depends on (pure Python): subjects as data, each with learning paths of books, chapters and lessons, nothing specific to one subject
- Mathematics: the whole outline of OpenStax's Prealgebra 2e, Elementary Algebra 2e, Intermediate Algebra 2e, Algebra and Trigonometry 2e, Precalculus 2e, Calculus Volumes 1, 2 and 3, and Introductory Statistics 2e (branching from Intermediate Algebra 2e): 564 sections, each a lesson planned until written, with its number, title and openstax.org link
- `load_subjects()`, lesson ids (`math/prealgebra-2e/1.2`), each lesson's prerequisites (the sections before it on its path and links of its own)
- Lessons that books share (the same OpenStax page) referenced rather than copied: Precalculus 2e's chapters 4, 6 and 8–11 are Algebra and Trigonometry 2e's, Calculus Volume 2's chapters 1–2 are Volume 1's 5–6, Volume 3's chapter 1 is Volume 2's 7
- Every lesson's attribution line (section, book, authors, link, "adapted from", the licence: OpenStax's books are now CC BY-NC-SA 4.0, so the lessons are too)
- `vp6edu-check`, the validator: paths, numbering, page names, shared and required lessons, prerequisite cycles, written lessons' files and attribution, stray folders

## Fixes

- The Immediate window's assignments in break mode change the program's variables on Python 3.10–3.12 too (they were lost before 3.13)
- Quitting the IDE no longer crashes now and then after the New Project dialog was shown (Ctrl+C at the start dialog crashed about half the time): the dialog is deleted after use, and the window before PySide shuts down

**Version:** 0.4.66
**Date:** 2026-10-25

## Backlog

- Education, planned as backlog items: a curriculum package (vp6edu) with subjects, learning paths and lessons following OpenStax's mathematics books (Prealgebra 2e to Calculus Volume 3, with Introductory Statistics 2e as a branch), mathematics in Markdown, checking typed answers, a Graph control and a 3D one, lesson projects with a Lesson window (lesson, exercises, lab), the New Project dialog's Education tab, statistics tools, and the books' chapters as lessons, exercises and labs

**Version:** 0.4.65
**Date:** 2026-10-25

## IDE

- The Toolbox's buttons without a frame on macOS (its style framed every one): only the chosen tool, a pressed button and the one under the mouse show it, in both views and on the view buttons along the top

**Version:** 0.4.64
**Date:** 2026-10-25

## IDE

- Fixes: a stray tab bar left by QMainWindow between the panels, the bottom panels' area growing when tabbed (their contents' least height), new bottom panels joining as the last tab, the toolbar's icons growing to 32 pixels after the dark look, the Make dialog cutting its text, a code window's editor not taking the focus, the execution arrow's outline
- The IDE's logic apart from its windows, without Qt (vp6.ide.logic: the command line, the outline, searching, the Menu Editor's model, the Object Browser's library, the code window's model, themes, projects, Claude's and Codex's protocols and what their chats show, the debugger's protocol), tested without a window

## Controls

- FlexGrid as a property grid: EditorsShown (every cell's editor shown: a list's box, a field, a field with "…", a combo, a color's button with ButtonMenu's menu, a check box in the middle), CellPlaceholder, ExtendLastCol, StretchCol, ColorPicker (CellButtonClick for a picker of your own), ButtonStyle, SelectionMode None, RowHeight(-1) for every row, Row -1 (none); the TextButton and Combo editors
- ListView: LabelEdit (Manual, StartLabelEdit, AfterLabelEdit refusing a name), columns sized to their contents or filling the rest, Bold items, SetSubItemColor, AlternatingRowColors, the Icon view's GridWidth and GridHeight; TreeView: MultiSelect, SelectedNodes, a Node's ToolTipText; ListBox and ComboBox: ItemToolTip
- Menu: Checkable, MenuRole (About, Preferences, Quit in macOS's application menu), Description (the status bar's tip), the system's standard keys as Shortcuts ({Copy}, {Preferences}...); Toolbar: a <> spacer, TextAlignment None, a button's Description; StatusBar: ShowMessage, ClearMessage, Message, SizeGrip, AutoSize
- ToolButton: AutoSize, IconSize, Alignment, DblClick; Label: VerticalAlignment, Selectable, a Sunken BorderStyle, Margin, access keys underlined as the system shows them; TextBox and RichTextBox: Placeholder, ContextMenu, StandardMenu; RichTextBox: AppendHTML, LinkClick, Margin; SpinBox: SpecialValueText
- CodeBox: SetFoldMarker and FoldMarkerColor, ProtectedShading (the text only), SelBackColor and SelForeColor, its colors in the palette, the gutter as the IDE's (markers at the left, a breakpoint's dot, ring and the execution arrow drawn as shapes, the numbers in the code's font); SetSyntaxColor, gutter colors, SetLineMarker with a color of its own
- Terminal: KeyDown while no program runs, ContextMenu, SelText, Display; DockPanel: QDockWidget's title bar, Resizing, the system's separator; TabStrip: DocumentMode; Splitter: the system's handle (Style); PictureBox: BackStyle, a Styled border, controls aligned in it; ScrollPanel: ScrollBarWidth
- Every control: PreferredWidth and PreferredHeight (as tall or wide as it wants to be); forms: WindowWidth, WindowHeight, MenuBarHeight, DockTabPosition
- DesignerView: the window frame drawn by the program (DrawFrame and DesignerFrame), FormRenamed, DragDrop and DragOver with DropControl, LoadForm with a text, Source set, Reload; the Format and Menu Editor methods; ShowGrid, PreferredWidth and PreferredHeight
- Winsock.Bind; Terminal.Kill(Wait=True); menu shortcuts: more than one, between semicolons
- ListBox and ComboBox: List(i) = Text changes an item in place (its ItemData and the selection kept)
- Terminal: MouseDown and MouseUp while no program runs
- MarkdownBox: colored text (HTML spans and font tags, the Markdown inside them still working, written back by the visual editor), AppendText(Markdown) and ScrollToEnd()
- Toolbar.Appearance (3D: a main window's toolbar, the default; Flat); TabStrip's DocumentMode tabs as a lone tab bar's; TextBox and RichTextBox colors in the palette (the frame unchanged, the placeholder and disabled text the ForeColor at half opacity), SelBackColor and SelForeColor; ListView colors in the palette (headers as the system draws them, in the list's font); StatusBar: the size grip in the corner, messages placed as a QStatusBar's; FontSize with fractions (VB's Single)
- DockPanel: MinWidth and MinHeight; split panels' resizing edges drawn as one separator
- FlexGrid: shown editors changing kind keep the cells' text (an old field no longer commits over it), heading rows become current, not selected, RowHeight 0 hides a row
- Form.ShowInTaskbar (False: a dialog window owned by the form that shows it); Form.SetFocus keeps the focus on its active control; an MDI child placed by its size where it overlaps least; menu separators drawn as lines only
- DesignerView: PaintFrame (the frame painted straight onto the designer, Frame.Part for the rounded corners); App.ColorScheme Light or Dark forces the application's look (and a System form then follows the operating system)
- CodeBox: ScrollToCaret(Center=True)

## Graphics

- System colors (vpButtonFace, vpInfoBackground, vpActiveBorder...) following the light or dark look
- DrawCap and DrawJoin (the ends and corners of lines), FontScale (text magnified as in a scaled drawing), a Picture's fractional FontSize; GraphicsPath's Unite, Subtract and Intersect
- DrawText(Text, X1, Y1, X2, Y2, Alignment, VerticalAlignment, EndEllipsis): text in a box, cut off (or shortened with …) at its edges, as Windows' DrawText; GraphicsPath.Transform (drawn through a transformation, its pen and gradient too, as a painter's); a rectangle path filled as Qt fills rectangles; FontWeight for forms, controls and Pictures (VB's StdFont.Weight: 600 semibold...)
- Picture.PixelRatio: pictures with twice the pixels, sharp on a Retina display; DisabledPicture and Faded; FileIcon (the system's icon for a file or folder); DrawWidth takes fractions

## Functions

- InputNumber (a whole number, in a box with arrows); MsgBox's vpSaveDiscardCancel (vpSave, vpDiscard) and ExtraButton (vpExtraButton); MoveToTrash
- Screen: FontName, FontSize, FontDPI, LayoutSpacingX and LayoutSpacingY; ControlTypes(AsRegistered=True)
- ShowHelp: Index, Context, Tab (its Search tab, the focus in its box)

## Kitchen Sink

- The Lists page renames an item in place (List(i) = Text); the Terminal page starts the shell again with a click once it has ended (MouseDown); the Markdown page's sample has colored text and an Append button (AppendText, ScrollToEnd)
- The Building an IDE page: a property grid and a table of colors, lists, a code box with a fold marker, a chat box, pictures drawn like icons, a toolbar, a status bar and the questions an IDE asks

## Backlog

- Self-hosting abandoned: the IDE written in VP6 (the studio) and its steps left out; what VP6 gained for it kept

**Version:** 0.4.63
**Date:** 2026-10-12

## Projects

- Projects in a package: a project whose folder is part of a Python package (its Package, e.g. myapp.gui) has its forms and modules imported by package name (myapp.gui.Form1, relative imports between them), so module names like options or designer shadow nothing; it is started from the package (vp6.runner.run_package, for a console entry point or the package's __main__), keeps the working folder it was started in, and finds its files there (App.Path, LoadPicture, ShowHelp)
- vp6-make builds a project in a package into the wheel of its whole package (every file of the top package, the project at its place), its command running the package's __main__ (one is written when the project has none); setuptools builds of a larger package list the project as package data and an entry point
- A project's Command: the command its wheel installs (e.g. myapp-gui), in the Properties window and Project Properties beside Package
- App.Path is the project's folder however the program was started (vp6-run and wheels too)

## Backlog

- The VP6 IDE written with VP6 itself, as fourteen implementation steps (the studio: a package project started by vp6-ide)

**Version:** 0.4.62
**Date:** 2026-10-12

## Controls

- Winsock: TCP connections and servers, as VB's: Connect, Listen with ConnectionRequest and Accept (on a control array element), SendData, DataArrival with GetData and PeekData (text or bytes), SendComplete, Close at either end, Error with VB's numbers, State
- FileWatcher: tells when files change (written, replaced by an editor, removed and made again: FileChanged) and when files come and go in folders (FolderChanged)
- DesignerView: a form designer in a program: a form's file shown as the IDE's designer shows it (selecting, grab handles, rubber band, the grid, moving into containers and pages, arrow keys, drawing new controls with Tool, locked controls), its properties (GetProperty, SetProperty), AddControl, DeleteSelection, Undo, Redo, Save, and events for every change (SelChange, ControlAdded, ControlDeleted, ControlMoved, ControlResized, PropertyChanged, Change, GoToCode)
- Process: an Environment collection (the system's variables to start with; add, change, remove before Start) and an Arguments list after the command line, each argument as it is
- CommonDialog.ShowFolder: choose a folder (VB's BrowseForFolder)
- CodeBox for a code window: a completion list at the caret (CompletionRequest while typing or on Ctrl+Space, ShowCompletion, CompletionChosen), Find, FindAll and Replace with match case, whole words and regular expressions, marks apart from the coloring (MarkRange, wavy underlines, MarkLine, ClearMarks), ReplaceRange as one undo step keeping the caret and scrolling, ToggleComment, CommentLines, UncommentLines
- FlexGrid as a property grid: outline rows that collapse into the row above them (RowOutlineLevel, IsCollapsed, AfterCollapse), heading rows across the grid (RowHeading), a description pane (DescriptionVisible, RowDescription), and number, font and picture editors; the color editor is a palette with a System tab of the theme's colors, (Default) and More...
- DockPanels tabbed together (TabWith: tabs under them; a hidden one's tab gone, back in front when shown), side by side in one place (SplitWith, the edge between them dragged), Separate, Activate, TabPanels, SplitPanels, ActiveTab; DockPanels around an MDIForm's workspace
- Menu items with pictures (a file and its dark version, a Picture, or an ImageList's ListImage shared with a Toolbar button) and groups of choices (Group: choosing one checks it and unchecks the others); the Menu Editor has both

## Forms

- MDIForm.ViewMode: the children in tabs (closable, movable), several instances of one form class as children
- SaveLayout and LoadLayout: the window's place, size and state and all its DockPanels (their tabs and panels side by side too), as text for SaveSetting
- AppActivate and AppDeactivate on every loaded form when the program becomes the active application or stops being it

## Graphics

- RGBA colors you can see through, RoundRect, LinearGradient fills and GraphicsPath shapes of lines and Bézier curves (DrawPath), on forms, PictureBoxes and Pictures
- LoadPicture(FileName, Dark=True): a picture's dark version beside it (name.dark.png)

## The program

- App.ColorScheme: the whole program's light or dark scheme, changeable while it runs (every Project Default form follows and gets ColorSchemeChanged); App.Style and App.Styles: native or Fusion
- App.RunOnMainThread: the safe way for a worker thread to update forms (Wait for a result); App.Active
- ShellExecute: a URL, document or folder opened with what the system uses for it, or a file shown in its folder
- The control metadata: ControlTypes (the Toolbox's order), ControlCategories, ControlInfo (properties with their kinds, defaults, choices, categories and descriptions; events with their arguments; size; icon)

## Kitchen Sink

- New pages: Network and files (a Winsock server and client, a FileWatcher) and Designing forms (a DesignerView and the control metadata); the new features on the Docking, Menus, FlexGrid, CodeBox, Drawing, Dialogs, Color schemes, App and Running programs pages and in the Notes window

## Backlog

- The self-hosting gaps implemented, all but two: projects inside packages, and the steps to write the IDE in VP6

**Version:** 0.4.61
**Date:** 2026-10-12

## Backlog

- The gaps between VP6 and what its own IDE uses from Qt directly, written as backlog items for self-hosting (writing the IDE in VP6): Process environment and arguments, opening URLs and folders, choosing a folder, TCP sockets, watching files, application and thread events, the app-wide color scheme and style, docking and tabbed MDI windows, menu pictures, richer graphics, code completion and search, the Properties grid, control metadata, a form designer control, and projects inside packages

**Version:** 0.4.60
**Date:** 2026-10-12

## Sample Projects

- Projection and Perspectives draw with OpenGL where it works: the model's faces and the axes or perspective lines with a depth buffer, so each pixel shows what is nearest (the model hides just the parts of the lines behind it; the torus and parts that cross need no sorting), shaded by the same light, smoothed by multisampling
- Perspectives' curvilinear pictures (cylindrical, fisheye, spherical) are drawn as six linear pictures around the eye, then each pixel looked up on them, so every line and edge bends as it should
- The names, the wireframe, the vanishing points and the rims are drawn over OpenGL's picture as before; dragging, double-clicking and the controls work the same on both
- An OpenGL check box beside Reset view switches between OpenGL and the PictureBox drawn with the graphics methods; without OpenGL (or when its shaders don't compile) the PictureBox draws, and the box is off and disabled

## Controls

- OpenGLView: the graphics methods (Line, Circle, Polygon, PSet, Print, PaintPicture, Cls, TextWidth, ScaleMode, CurrentX/CurrentY, ForeColor, Font) draw over what OpenGL drew in Paint; drawn outside Paint, they stay over every frame until Cls
- OpenGLView.Available: whether OpenGL draws it (False in the designer, without QtOpenGLWidgets, or where OpenGL doesn't work), so a program can draw another way; OpenGLView.Samples: multisampling for smoother edges
- The Kitchen Sink's OpenGL page shows them: Samples, a circle and the frame count over OpenGL's square, Available

**Version:** 0.4.59
**Date:** 2026-10-12

## IDE

- The Toolbox's order button, beside List View and Group by Category: the tools in their own order, by name A to Z, or by name Z to A (each click the next order; the Pointer stays first)
- Grouped by category, the categories are sorted by name too, and the tools in each; the order stays the same in the icon and list views, and is remembered

**Version:** 0.4.58
**Date:** 2026-10-12

## IDE

- Codex in the IDE, through OpenAI's Codex CLI (the `codex` command, run as `codex app-server`): View > Codex Window, a panel at the bottom with the Immediate window
- Its login: whether Codex is logged in (and as whom), Log In (ChatGPT's login page in the browser, noticed when done; Cancel Login) and Log Out; the login is Codex's own, so one lasts across projects, sessions and restarts of the IDE (and is shared with `codex` in a terminal); Locate… when the `codex` command isn't found
- The project folder's sessions, the latest first, Codex's own (sessions started in a terminal or Codex's app too): New, Open, Rename, Delete, Refresh, also in a context menu
- Each session in a window of its own among the designers and code windows: Codex's answers as Markdown, the commands it runs and the files it changes, Enter to send and Shift+Enter for a new line, Stop, the model and the time of each answer; a resumed session shows what was said before
- Codex asks before doing what its mode doesn't allow: Allow, Always Allow (for the rest of the session) or Deny; modes Ask Outside the Folder, Ask Before Running Commands, Read Only and Full Access (new sessions start in the last one chosen)
- Files Codex changes are shown at once in the form designer and the code window; the files changed in the IDE are saved before each message
- One Codex server for the window and every session, started only when first needed and ended with the IDE

**Version:** 0.4.57
**Date:** 2026-10-12

## IDE

- Files Claude changes are shown at once in the form designer and the code window (the open forms and modules are read again after each tool Claude uses); so are files any other program changes (watched, and checked when the IDE becomes active)
- Only what changed is replaced, as one edit that Undo takes back: the code window's cursor, its scrolling and the breakpoints stay where they were
- The files changed in the IDE are saved before each message to Claude, so it works on them as they are; a file changed both in the IDE and on disk is read again only if the user says so

**Version:** 0.4.56
**Date:** 2026-10-12

## IDE

- Claude in the IDE, through Claude Code (the `claude` command): View > Claude Window, a panel at the bottom with the Immediate window
- Its login: whether Claude Code is logged in (and as whom), Log In (`claude auth login` in the Terminal window, noticed when done) and Log Out; the login is Claude Code's own, so one lasts across projects, sessions and restarts of the IDE; Locate… when the `claude` command isn't found
- The project folder's sessions (the home folder's without a project), the latest first, Claude Code's own (sessions started in a terminal too): New, Open (or a double click), Rename, Delete, Refresh, also in a context menu
- Each session in a window of its own among the designers and code windows: the conversation (Claude's answers as Markdown, the tools it uses), Enter to send and Shift+Enter for a new line, Stop, the model, the cost and time of each answer; a resumed session shows what was said before
- Claude asks before using a tool: Allow, Always Allow (for the rest of the session) or Deny; or a permission mode: Ask Before Using Tools, Accept Edits, Plan Only, Bypass Permissions (remembered for new sessions)
- Edit > Copy and Select All in a chat; closing a chat, its project or the IDE ends Claude Code (the session can be resumed)

**Version:** 0.4.55
**Date:** 2026-10-12

## Controls

- SpinBox: a number box with arrows in one control: Value between Min and Max in steps of Increment, DecimalPlaces (the Value a float), Prefix and Suffix, Wrap, Locked, StepUp/StepDown, Change; data-bound
- DTPicker: VB's date and time picker: Value (a datetime), Format (short date, long date, time, CustomFormat), MinDate/MaxDate, a CalendarDropDown or UpDown arrows, Year...Second, Change, DropDown and CloseUp; data-bound (ISO text saved)
- MonthView: VB's month calendar: Value, MinDate/MaxDate, StartOfWeek, ShowWeekNumbers, a "Today:" link (ShowToday), DayBold[date], DateClick, DateDblClick, SelChange(StartDate, EndDate)
- Dial: a knob like the Slider (Min, Max, SmallChange/LargeChange, Wrapping, NotchesVisible; Scroll while dragged, Change once changed)
- LCDNumber: a seven-segment display: Value or Text, Digits, Mode (decimal, hex, octal, binary), SegmentStyle, SmallDecimalPoint, colors, Overflow
- FontComboBox: the fonts, each drawn in its own font: FontName, FontFilters (all, scalable, non-scalable, monospaced, proportional), List, Click
- HotKey: records a shortcut: Keys ("Ctrl+Shift+S"), KeyCode and Shift, MaxKeys, ClearButton, Clear, Change
- CommandLink: the Vista-style link button (Caption, Description, Picture, Default and Cancel, Click)
- ToolButton: a flat button: Picture, ButtonStyle, AutoRaise, Checkable/Value, ArrowType, a drop-down PopupMenu (one of the form's menus) with PopupMode, Click and ButtonMenuClick(ButtonMenu)
- ButtonBox: the platform's dialog buttons in its order (OK, Cancel, Yes, No, Apply, Help...), buttons of your own with a role (Caption|role), ButtonClick(Index), Accepted, Rejected; its accept button the form's Default, its reject button its Cancel; AddButton, RemoveButton, ButtonCaption, ButtonEnabled
- ToolBox: the Outlook-style accordion container: Pages (Caption, Key, ToolTipText, Picture from an ImageList, Enabled), CurrentPage, SelectedItem, PageChange; controls on each page
- PageFrame: pages without tabs, one shown at a time: PageCount, CurrentPage, AddPage, RemovePage, PageChange
- Controls' Page: the page a control is on in a ToolBox, a PageFrame or a WizardForm (written by the designer after its container, `Page=1`; set at run time to move it)
- ScrollPanel: a container whose controls scroll: ScrollBars, ScrollLeft/ScrollTop, ScrollWidth/ScrollHeight (or as far as its controls reach), EnsureVisible(control), Scroll
- ColumnView: a Finder-style column browser over Nodes like a TreeView's (Items in the designer, NodeClick, Expand), a PreviewWidget for leaf nodes, FileSystem browsing folders (SelectedPath)
- DBGrid: a grid bound to a Data control: columns from its fields or Columns (Caption, DataField, Width, NumberFormat, hidden), rows following the Data control both ways, editing written back (AllowUpdate, BeforeUpdate/AfterUpdate), AllowAddNew (a new row), AllowDelete (BeforeDelete), Row, Col, Bookmark, RowColChange; rows read as shown, so large tables stay fast
- GraphicsView: a canvas of shapes as objects: Items (rectangles, ellipses, lines, polygons, SVG paths, text, pictures, groups) with Left/Top, Rotation, Scale, ZOrder, colors, Movable, Selectable; Zoom, ZoomToFit, ScrollTo, MouseMode (items, pan, rubber band); ItemClick, ItemMoved, SelectionChanged; Picture (SavePicture) and PrintOut
- Chart (Qt Charts): VB's MSChart: ChartType (line, spline, area, bar, stacked bar, percent bar, horizontal bar, pie, scatter), ChartData from a table, rows of numbers or a Recordset, RowLabel/ColumnLabel, Data/SetData, axes' titles and range, LogScale, Legend, Title, Animations, the light or dark theme following the form, PointSelected, EditCopy, Picture
- SvgImage: an Image for SVG files that stays sharp at any size (Stretch, KeepAspect); LoadPicture, PictureBox and Image read SVG files sharp too
- MediaPlayer: sound and video: FileName or URL, Play, Pause, Stop, Position/Duration, Volume, Mute, Loop, PlaybackRate, AutoPlay, ShowControls (a bar of controls), State, StateChange, PositionChange, Done, Error
- PdfViewer: FileName, Page/PageCount, Zoom and ZoomMode (fit width, fit page), PageMode (single, multi-page), Find (highlighted), SelectedText, PageText, PrintOut, PageChange
- OpenGLView: drawn with OpenGL in its Paint, Resize and InitializeGL events (GL: Qt's OpenGL functions; or PyOpenGL), Update, Animate at a FrameRate, FrameCount, ElapsedTime, PixelRatio
- QuickView: a QML user interface (Source or QmlText): a Context of values for QML, `vp6.raiseEvent` and the root's signals firing QmlEvent(Name, Args), `vp6.get`/`vp6.set` reaching the form's controls, ResizeMode, Root, SetProperty/GetProperty, Errors
- UndoView and UndoStack: an undo history list over an UndoStack (Push(Text, DoCode, UndoCode), Undo, Redo, CanUndo, CanRedo, Index, SetClean, CleanIndex), or over a text control's own undo history (Editor)

## Forms and functions

- WizardForm: a form that is a wizard: Pages (title and subtitle) edited in the designer, Back/Next/Finish/Cancel, WizardStyle (classic, modern, macOS, Aero), Form_ValidatePage, Form_NextPage, Form_PageChange, Form_Finish, Form_Cancel, Next(), Back(), Accepted
- ProgressBox(Prompt, Max): a progress dialog shown after a delay, modal or not, with Value, Text and Cancelled
- ShowError(Message, Kind): an error message with "Show this message again"
- App.ShowSplash(Picture, Message), App.SplashMessage, App.HideSplash: a splash screen that closes when the first form shows

## IDE

- The Toolbox's new tools, and its categories Input, Buttons and Media
- Designing pages: click a ToolBox's page header, or Previous Page / Next Page in the designer's context menu, to edit a ToolBox's, PageFrame's or WizardForm's page; selecting a control shows its page; the mouse wheel scrolls a ScrollPanel
- Project > Add Wizard Form and Add Splash Screen (a form with the project's title, version and company that closes itself)
- The Properties window edits numbers (int or float) for SpinBox's and the others' number properties

## Kitchen Sink

- New pages: Calendars, numbers and keys; ColumnView; DBGrid; Link, tool and dialog buttons; Charts; GraphicsView; OpenGL and QML; Media, SVG and PDF; Undo history; Pages and scrolling panels; the Dialogs page's ProgressBox, ShowError, a wizard (frmWizard) and a splash screen

**Version:** 0.4.54
**Date:** 2026-10-11

## IDE

- The Toolbox's view buttons along its top:
  - List view: each tool's icon with its name beside it, one tool per row, top to bottom (names cut short with an ellipsis when the panel is narrow; the panel widens to show them in full the first time); back to the icon view, the panel goes back to the width it had there
  - Group by category: the tools under the headings Common, Containers, Graphics, Lists, Text, Files, System, Web and Data, then the project's User Controls (the Pointer above them all); in the icon view the columns line up from one category to the next; in the list view too
  - Both remembered between sessions

**Version:** 0.4.52
**Date:** 2026-10-11

## Sample Projects

- Sample Projects > Graphics > Perspectives: a single form with a model turning in perspective, solid and shaded or as a wireframe, Rotate; the same models, turn and rate sliders as Projection
  - Perspective: 1-point, 2-point or 3-point (linear); 4-point (curvilinear: cylindrical, four vanishing points on the horizon, upright lines straight), 5-point (curvilinear: a fisheye of the half in front, one in the middle and four on the rim) or 6-point (curvilinear: the whole sphere as two fisheyes touching, the one behind too); what the perspective has become is named as the vanishing points move (N-point, or a parallel projection with none)
  - Perspective lines instead of axes (Lines): the edges of a cube around the model extended to their vanishing points both ways, bending as the perspective bends them, and the horizon
  - Drag a vanishing point to move it (one off the picture or at infinity is shown at the edge, an arrow its way); drag the space to turn the whole scene (sideways around the vertical, so upright lines stay upright); drag the model to turn it; double-click or Reset view to go back to the perspective chosen
  - Vanishing points: each axis's at a point or at infinity up, down, left or right (its lines parallel that way; in a curvilinear perspective, square to the line of sight: on the rim)
  - Distance: the eye nearer or farther, the vanishing points staying; even inside the model, its faces seen from inside all round
  - Faces cut where the picture ends (behind the eye, the rim, the cylinder's seam) and their edges bent; only those facing the eye drawn, the parts back to front

## Backlog

- The backlog has an item for each Qt widget that VP6 doesn't have a control for yet: SpinBox, DTPicker, MonthView, Dial, LCDNumber, FontComboBox, HotKey, CommandLink, ToolButton, ButtonBox, ToolBox, PageFrame, ScrollPanel, ColumnView, DBGrid, GraphicsView, Chart, SvgImage, MediaPlayer, PdfViewer, OpenGLView, QuickView, UndoView, the Wizard form, ProgressDialog and ErrorMessage, SplashScreen

**Version:** 0.4.51
**Date:** 2026-10-06

## Help system (vp6help, a package of its own)

- Help files that work like the old .chm help: one `.vp6help` file with a table of contents, an index and full-text search
- `vp6help-make` makes one from Markdown and HTML documents (in the order given, or folders of them), with the pictures and files they link to; links between the documents become links between pages
- The contents: each document with its headings (`--toc-depth`; `--flat` for documents without them)
- The index: headings, names in code that start a table row or stand alone in a paragraph, `<!-- keywords: ... -->` comments and HTML pages' keywords
- Python packages documented from their code, javadoc-style (`--package`): a page per module with its classes (methods, properties, attributes, what they inherit, bases linked), functions and constants (grouped by `# --- Title ---` comments); read without importing; compiled modules inspected; `--follow` documents the packages they import too (`--follow-stdlib`, `--private`, `--exclude`)
- `vp6help` shows a help file: Contents, Index (narrowed as you type: text or a regular expression, matching case or not; keywords with several topics list them) and Search (text or a regular expression, matching case or not; the most matches first; the matches highlighted on the page) on the left, the page on the right with Back, Forward, Home and Locate; web links open in the browser; colors follow the light or dark palette
- Any page, keyword, index filter or search from the command line (`vp6help FILE docs/guide.html#heading`, `--keyword`, `--index`, `--search`, `--regex`, `--case`; `--list` prints instead) or from Python (`show_help`)

## Runtime

- `ShowHelp(HelpFile, Keyword, Search, Page, Regex, MatchCase)`: a help file in its window, at a keyword, a search, a page or the contents; `App.HelpFile` is the program's help file (VP6's own help otherwise)
- CommonDialog: `ShowHelp` shows a `.vp6help` HelpFile as `HelpCommand` asks (`vpHelpContents`, `vpHelpKey`, `vpHelpPartialKey`, `vpHelpSearch`) with `HelpKey`

## IDE

- VP6's help: the README, the IDE guide, the API reference, the development guide, the architecture, the source reference, vp6help's guide, the release notes and the Python reference of every `vp6` module, with an index of every control, property, event, function, class and constant
- Help > Contents, Index, Search…
- F1 (Help > Context Help): help on the word at the cursor in the code (a control's name: its type), the property chosen (for the selected control's type), the control selected in the designer, the tool chosen in the Toolbox, or the Object Browser's member; a word the index doesn't have is searched for
- The help is in the wheel (made when it's built) and in executables; run from the source, VP6 makes it again after a change

- New Project: the templates in categories (a tree of folders on the left; double-click a folder to open it): Standard EXE and Console Application at the top level, the samples in Sample Projects
- Sample Projects > Graphics > Projection: a single form with a model turning in a parallel projection, solid and shaded or as a wireframe (Wireframe), Rotate, the axes drawn behind it
  - Model: a cube, a pyramid, a torus, a house (a gable roof, a door and windows), a few boxes of different sizes apart in one scene, or a simple downtown (a ground slab, streets, office blocks, a tower with a spire, a park with trees)
  - The parts drawn back to front: of two whose pictures overlap, the one behind the plane of a face between them first (worked out once for each model), the farthest first otherwise; a part's own faces farthest first (the torus)
  - Projection: elevation, plan, isometric, dimetric or trimetric orthographic; military, cavalier or top-down oblique; what the projection has become is named as the axes are moved (isometric, dimetric, trimetric… or a general parallel projection)
  - Drag an axis's end to move just that axis (the angles between the axes no longer right ones); drag the empty space to turn all of them (azimuth and elevation); drag the model to turn it; double-click or Reset view to go back to the projection chosen
  - Sliders with their values for the model's roll (X), pitch (Y) and tumble (Z), and for Rotate's roll, pitch and tumble rates (0 to 100%)
  - The angles between X and Y, Y and Z, Z and X on the screen, and the axes' lengths

## Runtime

- `Polygon(Points, Color)`: a graphics method for forms, PictureBoxes, Pictures and the Printer: a closed polygon, filled as FillStyle says, outlined with the pen

## Kitchen Sink

- The Dialogs page's Help button: `ShowHelp(Keyword="MsgBox")`
- The Drawing page's shapes include a Polygon star

---

**Version:** 0.4.50
**Date:** 2026-10-02

## IDE

- Edit and Continue: change the code while the program is paused, then Continue or step: the changes go into the running program first; its forms, and whatever refers to its procedures, use the new code; its variables keep their values (names in capitals are constants and take the new values)
- Debug > Apply Code Changes (Alt+F10): apply them without going on (then try them in the Immediate window)
- A procedure that is running goes on with its old code (the Immediate window says so): the change applies from its next call
- An error in the changes (a syntax error) keeps the program paused until it is fixed or undone; the Immediate window says what was applied
- The execution point and the breakpoints move with the lines edited in break mode

---

**Version:** 0.4.49
**Date:** 2026-10-02

## IDE

- A debugger, as VB6's: every program the IDE starts runs under it; the title shows [break] while it is paused
- Breakpoints: F9 or a click in the gutter (a red dot, the line tinted), on lines of code; they move with their lines as you edit, and reach a program that is already running; Debug > Clear All Breakpoints (Ctrl+Shift+F9)
- Stopping: at a breakpoint, with Run > Break (Ctrl+Break, or Cmd+. on macOS; also in an endless loop, or between events), and at an error an event handler didn't handle (at its line, instead of the error box); the code window opens at the line with a yellow arrow, and the status bar says why
- Stepping: Step Into (F8; before the program runs, it starts paused at its first line), Step Over (Shift+F8), Step Out (Ctrl+Shift+F8); Start becomes Continue (F5); only the program's own code is stepped through (not VP6's, Qt's or Python's)
- The Immediate window while paused: an expression's value (`? x` too) or a statement run in the paused procedure (changing its variables); between events, VP6's names and the forms by name
- The Debug window (View > Debug Window), tabbed with the Immediate window: the Watches, the Call Stack and the Breakpoints side by side
- Watches (Debug > Add Watch…): expressions with their values and types each time the program stops; double-click to edit, Delete to remove
- The Call Stack: the paused program's procedures, innermost first; choosing one shows its line and makes the Immediate window and the watches evaluate in it
- The Breakpoints list: every breakpoint of the project with its line of code, following the edits; double-click to go to one, a check box to disable it (a red ring in the margin: kept, but not stopped at), Delete to remove; Enable All, Disable All, Delete All
- Theme colors for breakpoint lines and the execution point

---

**Version:** 0.4.48
**Date:** 2026-10-02

## Appearance

- Title bars in the form's scheme: on macOS and Windows a Light or Dark form's window gets a light or dark title bar to match, whatever the OS appearance (a System form's follows the OS, also while the IDE forces its own scheme); on Linux the window manager's appearance as before

## IDE

- The designer's macOS and Windows 11 window frames have rounded bottom corners, as the real windows do
- The designer draws a form's title bar light or dark as the real window will have it (the form's scheme on macOS and Windows)

---

**Version:** 0.4.47
**Date:** 2026-10-02

## IDE

- The Terminal window (View > Terminal Window, Ctrl+`): a shell in the IDE, tabbed with the Immediate window; it starts in the project's folder the first time the window is shown, in the editor theme's colors and font (following the theme)
- When the shell ends, Enter starts a new one; its menu copies, pastes, clears, starts a new shell and ends the one running; closing the IDE ends it
- The Toolbox can be resized: its buttons fill as many columns as fit, and once the edge is let go its width snaps to a whole number of columns (two by default; at the top or bottom edge, a row as wide as the window); it scrolls when the buttons don't all fit its height

## Controls

- The Terminal: a program ended at once no longer hangs on macOS while its output is unread

---

**Version:** 0.4.46
**Date:** 2026-10-02

## Controls

- The MarkdownBox: Markdown (GitHub's: tables, task lists, strikethrough) in one of three modes (`Mode`): the source in a plain-text editor with its syntax colored (headings, emphasis, code and fenced code, links, pictures, lists, quotes, rules, tables; light and dark colors), a visual editor that writes what is typed and formatted there back as Markdown, or a rendered, read-only preview; Mode can change at run time
- Editing it: `ApplyFormat` for bold, italic, strikethrough, code, headings 1 to 3, bulleted and numbered lists, quotes and plain paragraphs in either editor (the same again removes it), Ctrl+B and Ctrl+I; Enter continues a list and an empty item ends it; Enter after a heading starts a plain paragraph
- Links in the preview fire `LinkClick` (without a handler, the browser opens them; Ctrl+click in the visual editor); pictures are found in the form's folder and fitted to the width; `TextHTML`, `LoadFile`, `SaveFile`; it can be bound to a Data control's field

## Language and runtime

- Constants: vpMarkdownSource, vpMarkdownVisual, vpMarkdownPreview (Mode); vpMarkdownBold... (ApplyFormat)

## Kitchen Sink

- A Markdown page: the same text in a source editor, a visual editor and a preview, kept in step by their Change events, with buttons formatting the editor used last
- The pages are listed in the index's new order (grouped and alphabetical)

---

**Version:** 0.4.45
**Date:** 2026-10-02

## Controls

- The Data control (VB's): a SQLite database's records (DatabaseName, RecordSource: a table or a SELECT), one at a time, its arrows going to the first, previous, next and last; what was changed is saved when it moves on (Validate(Action, Save) first, which can cancel; Reposition after); EOFAction (stay, EOF, or a new record) and BOFAction; ReadOnly; Error; Refresh, UpdateRecord, UpdateControls; Recordset and Database
- Data-bound controls: DataSource and DataField (lists of the form's Data controls and of the record's fields in the Properties window) on TextBox, RichTextBox, CodeBox, Label, ComboBox, ListBox, CheckBox (NULL grayed) and Image and PictureBox (pictures kept in the database); DataChanged; a FlexGrid bound to a Data control shows all its records, and choosing a row goes to that record

## Language and runtime

- DAO's Recordset: MoveFirst, MoveLast, MoveNext, MovePrevious, Move, BOF, EOF, RecordCount, AbsolutePosition, Bookmark, Fields (and `rs("Name")`, `rs["Name"] = x`), AddNew, Edit, Update, CancelUpdate, EditMode, Delete, FindFirst / FindLast / FindNext / FindPrevious with SQL conditions and NoMatch, Requery, Updatable
- OpenDatabase and CreateDatabase: a Database with Execute (parameters; several statements), OpenRecordset, Close; Pictures saved as PNGs
- Constants: vpEOFAction..., vpBOFAction..., vpDataAction... (Validate's Action), vpEdit... (EditMode)

## Kitchen Sink

- A Data control page: pets in a SQLite database it makes the first time, in bound text boxes, a combo box, a check box, a picture and a grid; adding, deleting, finding, undoing and saving, read-only, and a summary by a GROUP BY query

---

**Version:** 0.4.44
**Date:** 2026-10-02

## Controls

- True color in the Terminal: the xterm types tell programs they have 24-bit RGB colors (`COLORTERM=truecolor`; the terminfo capabilities RGB, Tc, setrgbf and setrgbb answered by XTGETTCAP), so vim, neovim, bat, delta and the like use them
- Ligatures in the Terminal (`Ligatures`, on by default): a font that has them (Fira Code, JetBrains Mono, Cascadia Code...) shows `->`, `!=`, `>=`... as one sign; text is drawn a run at a time where the font keeps it in its cells; the cursor's cell shows its own character

## Language and runtime

- `Screen.FixedFonts`: the fixed-width (monospaced) fonts installed, sorted like `Screen.Fonts`

## Kitchen Sink

- The Terminal page's demo writes a gradient in true color and a few ligatures, and shows COLORTERM; a Ligatures check box; a Font box (the system's, or one of Screen.FixedFonts) setting the terminal's FontName

---

**Version:** 0.4.43
**Date:** 2026-10-02

## Controls

- Sixel graphics in the Terminal (the xterm types; `img2sixel`, `chafa -f sixel`, `timg -ps`, gnuplot's sixelgd...): color registers set in RGB or HLS (1024, the VT340's 16 colors to start with, each picture's own or shared with mode 1070 reset), repeats, the pixels' shape by P1 or the raster attributes, a clear or filled background; shown at the cursor, which goes below the picture or (mode 8452) to its right; sixel display mode (80) at the top left; scrolling with the text like the other pictures; Device Attributes say so (4), XTSMGRAPHICS answered (color registers, the largest picture)

## Kitchen Sink

- The Terminal page's demo shows VP6's icon a third time, in sixel graphics (encoded by the page from a Picture's pixels)

---

**Version:** 0.4.42
**Date:** 2026-10-02

## Controls

- iTerm2's inline images in the Terminal (the xterm types; `imgcat`, `chafa -f iterm`, `timg -pi`...): PNG, JPEG, GIF and BMP pictures sent in the output, whole or in parts, sized in cells, pixels, percent of the screen or their own size (no wider than the screen), their shape kept or stretched, the cursor after them or kept; scrolling with the text like Kitty's pictures; ReportCellSize answered

## Kitchen Sink

- The Terminal page's demo shows VP6's icon twice: by the Kitty graphics protocol and as an iTerm2 inline image

---

**Version:** 0.4.41
**Date:** 2026-10-02

## Controls

- Pictures in the Terminal: the xterm types speak the Kitty graphics protocol (`kitty +kitten icat`, chafa, timg, yazi...): PNG, RGB and RGBA pictures, zlib compressed or not, sent in chunks or as a file (or a temporary file); shown at the cursor, part of one, scaled to columns and rows, offset in the cell, over or under the text (or under the cells' backgrounds), moved by placement id, deleted every way the protocol has; answered (OK or an error, as quietly as asked); scrolling with the text, into the history too; the alternate screen's own; sharp on Retina displays (sizes in device pixels)
- The Terminal tells programs its size in pixels (the pseudo-terminal's size, xterm's `CSI 14 t` and `CSI 16 t`); `Clear` clears its pictures too

## Kitchen Sink

- The Terminal page's demo shows VP6's icon in the terminal (the Kitty graphics protocol, from its file)

---

**Version:** 0.4.40
**Date:** 2026-10-02

## Controls

- Terminal types: the Terminal is an xterm-256color by default, or an xterm, vt100, vt102, vt220 or ansi terminal (TerminalType, the vpTerm constants, TermName): the program gets it as TERM, the keys are that terminal's (xterm's Shift/Alt/Ctrl with arrows, Home, End and F-keys; a vt220's Find and Select; a vt100's PF and keypad keys; application cursor and keypad keys) and it answers as itself (Device Attributes, the cursor's position, xterm's size, modes, settings, colors and terminfo questions)
- More of the terminals: the DEC line drawing characters (boxes drawn as solid lines), 8-bit controls, insert, origin, autowrap and new line modes, tab stops, repeated characters, dim, italic, strikethrough and hidden text, the cursor's shape (block, underline, bar), reverse video, xterm's title stack, mouse reporting (Shift+mouse still selects), focus reporting, bracketed paste, soft reset; DCS, APC, PM and SOS strings no longer show on the screen

## Kitchen Sink

- The Terminal page: a terminal type to choose (the shell starts again as one), and a line drawing box and the TERM in the demo

---

**Version:** 0.4.39
**Date:** 2026-10-02

## Controls

- The Terminal control: your shell (or another program) in a terminal on the form, speaking ANSI: colors, bold, underline, inverse, cursor movement, erasing, scroll regions, the alternate screen, the title; in a pseudo-terminal on macOS and Linux (an interactive shell, Ctrl+C, its size following the control's), pipes on Windows; your keys go to it, copy and paste, mouse selection, a scrollback; CommandLine, WorkingDirectory, AutoStart, Start, Write, Kill, Clear, Text, Title, Exited and TitleChange

## Kitchen Sink

- A Terminal page: your shell, a demo of colors and a title, Clear and Restart

---

**Version:** 0.4.38
**Date:** 2026-10-02

## Language and runtime

- `ScaleMode` on forms, PictureBoxes, Picture objects and the Printer: the graphics methods, CurrentX / CurrentY, ScaleWidth / ScaleHeight and the mouse events' X, Y in pixels (the default), twips, points, characters, inches, millimeters or centimeters, or a User scale (`Scale(X1, Y1, X2, Y2)`, or setting `ScaleLeft`, `ScaleTop`, `ScaleWidth`, `ScaleHeight`)
- `ScaleX` / `ScaleY` convert between units; `Screen.TwipsPerPixelX` / `TwipsPerPixelY`
- A PictureBox's mouse events' X, Y are from inside its border, where its drawing is (they were off by the border's width)

## Kitchen Sink

- The Drawing page's clock is drawn in a User scale (its center 0, 0, up is up)

---

**Version:** 0.4.37
**Date:** 2026-10-02

## Language and runtime

- The `Process` control: running another program while the form keeps working (`Start` with a command line or a list, `WorkingDirectory`); its standard output and error as they come (`Output`, `ErrorOutput` events), its end (`Exited(ExitCode)`), a program that can't be started (`Error`); `Write` / `WriteLine` to its input, `CloseInput`, `Terminate`, `Kill`, `WaitForExit`; `Running`, `ExitCode`, `ProcessID`; ended with its form
- VB's `Shell(PathName, WindowStyle)`: a program started on its own, its process ID returned (with VB's WindowStyle constants)

## Kitchen Sink

- A Running programs page: a program that answers what you send it, its output and errors, its exit code, Kill, a missing program, and Shell opening the project's folder

---

**Version:** 0.4.36
**Date:** 2026-10-01

## Language and runtime

- MDI forms, as VB's: an `MDIForm` is a window whose workspace holds the forms with `MDIChild = True` (showing or loading one shows it there, loading the MDI form first; AutoShowChildren); aligned controls stay around the workspace; `ActiveForm`, `Arrange` (vpCascade, vpTileHorizontal, vpTileVertical, vpArrangeIcons), the children's Activate and Deactivate; the active child's menus replace the MDI form's; a Menu's `WindowList` lists the children; closing the MDI form unloads its children first (vpFormMDIForm); handlers `MDIForm_Load` and so on
- `Form.ShowPopup(X, Y, Owner)`: a form shown as a popup, borderless and on top, without taking the focus from the form that opened it (e.g. suggestions under a TextBox)

## IDE

- Project > Add MDI Form (one a project), designed with its workspace; MDIChild in a form's properties; WindowList in the Menu Editor

## Kitchen Sink

- An MDI and popup forms page: a Notes window (an MDI form with note forms, their menus, Window list, tiling) and fruit suggestions in a popup under a TextBox

---

**Version:** 0.4.35
**Date:** 2026-10-01

## Language and runtime

- `Form.DarkMode` (whether the form looks dark now; a form shown in another: like it) and `Screen.DarkMode` (the OS appearance)
- `Form_ColorSchemeChanged(Dark)`: the form turned light or dark (its ColorScheme or its window's, the OS switching, the IDE's theme), to draw again what it draws itself
- Programs run from the IDE with the "IDE" color scheme follow the IDE's theme live, not only its theme at launch

## IDE

- The designers pick up the OS switching between light and dark live for System forms, also while the IDE is forced to Light or Dark

## Kitchen Sink

- The Color schemes page shows DarkMode and Screen.DarkMode, and redraws its picture (a sun or a moon) in Form_ColorSchemeChanged

---

**Version:** 0.4.34
**Date:** 2026-10-01

## IDE

- File > Save Project As…: a copy of the project in a new folder (named after the new project file, or the empty folder chosen), unsaved changes included, without its dist, build or hidden files; the IDE then works on the copy, and the original stays as it was last saved
- The Project Explorer's Project view renames and deletes a form's or module's file too (Rename File…, Delete File…: imports follow a new name; a deleted file goes to the Trash and leaves the project)

---

**Version:** 0.4.33
**Date:** 2026-10-01

## IDE

- The Object Browser (View > Object Browser, F2), as VB's: a library list (All Libraries, VP6, the project), the classes and their members, and each member's declaration and description in the details pane
- VP6: the controls and Form (properties with their types, choices and defaults, methods with their arguments, events with theirs), the other classes (Picture, ControlArray...), the objects (App, Screen, Clipboard, Debug, Printer, Printers, Forms), the functions (Globals) and every group of constants
- The project: its forms and user controls (controls, methods, a user control's properties and events) and modules (functions, classes, constants, variables), read from the code as it is; double-click one to go to its code, or a control to its form's designer
- Search lists the classes and members whose names match

---

**Version:** 0.4.32
**Date:** 2026-10-01

## IDE

- The Properties window's Alphabetic and Categorized tabs, as VB's: Categorized lists the properties under Appearance, Behavior, Font, List, Misc, Position and Text headings, which collapse and expand with a click; the view chosen is remembered
- A user control's `Property(..., category="Appearance")` chooses its category
- Format > Lock Controls: the form's controls can't be moved or resized with the mouse or the arrow keys (hollow handles, as in VB); the Properties window and the Format menu still place them; remembered for each form

---

**Version:** 0.4.31
**Date:** 2026-10-01

## IDE

- Find and Replace in the whole project, as VB's Search: Current project: Find Next and Find Previous go from file to file (opening each code window), Replace All replaces in every form, user control and module (not in designer regions; unsaved, one undo step a file); Find All lists every match (in the module or the project), a double-click goes there

---

**Version:** 0.4.30
**Date:** 2026-10-01

## Packaging

- `vp6-make Name.vp6p` builds a wheel by default: the program as a Python package to install with pip, with a command named after the project (a GUI script for a windowed program, a console script for a console one; also `python -m name`), requiring VP6 and the packages its code imports; its version, summary and author from the project's Version, Description and CompanyName; built by VP6 itself, no extra tools
- Project > Build Wheel in the IDE builds it too, its output in the Output window
- Standalone executables are now `vp6-make --exe` (or `--onefile`); File > Make Executable is unchanged

---

**Version:** 0.4.29
**Date:** 2026-10-01

## Language and runtime

- The `Printer` object: printing text and graphics with the graphics methods (`Print`, `Line`, `Circle`, `PSet`, `PaintPicture`, `TextWidth` / `TextHeight`) page by page (`NewPage`, `EndDoc`, `KillDoc`, `Page`), with `Orientation`, `PaperSize`, `Copies`, `ColorMode`, `Duplex`, the page's `Width` / `Height` / `ScaleWidth` / `ScaleHeight` (96 an inch) and fonts in points; `OutputFile` prints to a PDF file
- The `Printers` collection: the system's printers; `Printer.DeviceName` chooses one
- `CommonDialog.ShowPrinter` with `PrinterDefault`: the Printer prints with the Print dialog's choices
- The `VP6_PRINT_TO_PDF` environment variable sends every document to PDF files in a folder instead of the printer

## Kitchen Sink

- The Dialogs page prints: Print (ShowPrinter, then the pages chosen), Print to PDF, and a list of the printers

---

**Version:** 0.4.28
**Date:** 2026-10-01

## Language and runtime

- Picture objects: `LoadPicture` and `SavePicture`; `Picture(Width, Height, BackColor)`, a picture in memory drawn on with the graphics methods (Line, Circle, PSet, Print, PaintPicture...); every picture property (Picture, Icon, MouseIcon, DragIcon, the buttons' pictures, ListImages) takes a Picture as it takes a file
- A form's or PictureBox's `Image` (what it shows, as a Picture) and `PaintPicture` (a picture, or a part of it, scaled)
- A form's `Picture`: a picture on its background
- The clipboard: pictures (`Clipboard.GetData`, `SetData`, `GetFormat` with `vpCFBitmap` / `vpCFDIB`), rich text (`GetText` / `SetText` with `vpCFRTF`) and files; a picture dropped from another program in OLEDragDrop's Data

## Kitchen Sink

- The Pictures page makes a Picture in memory (also its MouseIcon), saves and loads it, copies and pastes it, and sets the form's own Picture

---

**Version:** 0.4.27
**Date:** 2026-10-01

## Language and runtime

- Drawing on forms and PictureBoxes (and a user control's Surface) with VB's graphics methods: `Line` (lines, from the current point, Step, boxes with "B" and "BF"), `Circle` (circles, ellipses with Aspect, arcs, pie slices), `PSet`, `Print` (like Python's print, at CurrentX / CurrentY), `Cls` (the drawing, not the Picture), `Point`, and `TextWidth` / `TextHeight` for measuring text
- Drawing properties: `DrawWidth`, `DrawStyle` (with the new `vpSolid` ... `vpInsideSolid` constants; dashed at any width, and a line drawn bit by bit, e.g. following the mouse, keeps its pattern going), `FillStyle`, `FillColor`, `CurrentX` / `CurrentY`, and PictureBox's `ScaleWidth` / `ScaleHeight` and Font
- `AutoRedraw` keeps what is drawn; without it the `Paint` event (`Form_Paint`, a PictureBox's, `UserControl_Paint`) fires whenever it needs drawing again, e.g. after `Refresh()`
- `PictureBox.Cls()` now clears the drawing and keeps the Picture, as in VB

## Kitchen Sink

- A Drawing page: a sketch pad drawn with the mouse, shapes, DrawWidth and DrawStyle, Cls, a clock drawn in its Paint event, and the page's own Form_Paint

---

**Version:** 0.4.26
**Date:** 2026-10-01

## IDE

- The splash screen's version is dark blue-grey in every appearance (it was white on the grey splash screen when macOS or the IDE was Dark)

---

**Version:** 0.4.25
**Date:** 2026-10-01

## Command line

- `--help` everywhere: `vp6 --help` (the IDE: a project to open, `--no-splash`, its environment variables), `vp6-run --help` (and `python -m vp6.runner --help`), `vp6-make --help`
- VP6 programs take `--help` too (the project file, `vp6-run PROJECT --help`, a made executable): the product name, version and description, the usage, and the program's own arguments from the project's new ArgumentsHelp property (Project Properties and the Properties window); a windowed executable without a console shows it in a message box
- The Kitchen Sink's `--help` lists its `--page NAME`

---

**Version:** 0.4.24
**Date:** 2026-10-01

## Language and runtime

- Per-user settings as in VB: `SaveSetting`, `GetSetting` (with a default), `GetAllSettings` and `DeleteSetting` (a setting, a section or all of a program's), kept where the system keeps settings (the registry on Windows, a preferences file on macOS, ~/.config on Linux)
- More of VB's `App`: `Major`, `Minor`, `Revision`, `ProductName`, `CompanyName`, `FileDescription` from the project's new Version, ProductName, CompanyName and Description properties, and `PrevInstance`; `App.Title` without a project is the program's name
- `Command()`: the program's command line arguments; the project's Arguments property is what the IDE runs it with (`python -m vp6.runner` passes arguments on too)
- `Screen.Fonts` (also `Screen.Fonts(i)`) and `Screen.FontCount`: the installed fonts
- ComboBox: adding items no longer chooses the first one or fires Click, as in VB (ListIndex stays -1)

## IDE

- Project Properties: Version (Major, Minor, Revision), Product Name, Company Name, Description and Command Line Arguments, also in the Properties window

## Kitchen Sink

- The App, Screen, settings page shows the App information, PrevInstance and Command(), remembers its text with SaveSetting, and lists the fonts; the project has a version and descriptions, and `--page NAME` on its command line opens that page

---

**Version:** 0.4.23
**Date:** 2026-10-01

## Controls

- WebBrowser: a web browser in the form, Qt WebEngine (Chromium), with the WebView's VB WebBrowser names and more: `BeforeNavigate(URL)` (return True to stay), `NewWindow(URL)` (new windows open in it, unless True), `StatusTextChange(Text)` (the link under the mouse), GotFocus and LostFocus
- The Kitchen Sink's Web pages page shows a WebView or a WebBrowser, with the browser's own events

---

**Version:** 0.4.22
**Date:** 2026-10-01

## Controls

- WebView: a web page shown by the platform's own web view (Qt WebView's QWebView: WebKit on macOS, WebView2 on Windows), with VB's WebBrowser names: `URL`, `Navigate` (web addresses, files, domains), `GoBack`, `GoForward`, `Refresh`, `Stop`, `LoadHTML`, `RunScript` (with a callback for the result), `LocationURL`, `LocationName`, `Busy`, `Progress`, `CanGoBack`, `CanGoForward`, and the `DocumentComplete`, `NavigateError`, `TitleChange` and `ProgressChange` events
- The Kitchen Sink's Web page: an address box, Back, Forward, Refresh, HTML of its own and a script

---

**Version:** 0.4.21
**Date:** 2026-10-01

## Controls

- CommonDialog, as in VB: `ShowOpen` and `ShowSave` (VB's Filter syntax, FilterIndex, InitDir, DefaultExt, FileName, FileTitle, FileNames with multi-select, the overwrite prompt), `ShowColor` (Color), `ShowFont` (FontName, FontSize, FontBold, FontItalic, FontUnderline, FontStrikethru), `ShowPrinter` (Copies, Orientation, FromPage to ToPage) and `ShowHelp` (HelpFile); DialogTitle, Flags (`vpOFN...`, `vpCC...`, `vpCF...`, `vpPD...`); each returns True or False, or with CancelError raises `DialogCancelled` (error 32755)
- The Kitchen Sink's Dialogs page uses one for Open, Save As, Color, Font and Print setup

## IDE

- Fixed: moving an ImageList in the designer gave it Width and Height in the form file, which then failed to run; icons such as Timer, ImageList and CommonDialog keep no size of their own

---

**Version:** 0.4.20
**Date:** 2026-10-01

## Language and runtime

- `MousePointer` and `MouseIcon` on controls and forms (VB's pointer shapes, or a picture with vpCustom), and `Screen.MousePointer` for every window (e.g. vpHourglass)
- VB drag and drop: `DragMode` (Automatic: pressing drags), `Drag` (begin, end, cancel), `DragIcon`, and the `DragOver(Source, X, Y, State)` and `DragDrop(Source, X, Y)` events on controls and forms
- Drops from other programs: `OLEDropMode` Manual, `OLEDragOver` and `OLEDragDrop` with a Data object (`GetFormat`, `GetData`, `Files`) for text and files
- The Kitchen Sink's Mouse page: pointers, fruit dragged into a basket, and a drop zone for text and files

---

**Version:** 0.4.19
**Date:** 2026-10-01

## Language and runtime

- Moving a control to another container at run time, as VB's `Set Command1.Container = Frame1`: `Command1.Container = self.Frame1` (its form, a Frame, PictureBox or DockPanel); its Left and Top stay, now in the new container; option buttons join the new container's group
- The Kitchen Sink's Buttons page: a button hopping into a frame and out

---

**Version:** 0.4.18
**Date:** 2026-10-01

## Language and runtime

- The `Validate` event and `CausesValidation` property, as in VB, for every control that takes the focus: returning True from Validate keeps the focus in the control (no LostFocus, GotFocus or Click elsewhere); controls with CausesValidation = False (a Help button) don't wait for it
- `Form.ActiveControl` and `Screen.ActiveControl`: the control with the focus
- `SendKeys(Keys, Wait)` with VB's syntax (`+` `^` `%`, groups, `~`, `{ENTER}`, `{TAB}`, `{F1}`, `{LEFT 3}`...), reaching whatever has the focus as each key arrives, including menu shortcuts and Label access keys
- The Kitchen Sink's Keyboard page: a validated Age box, the active control, and keys typed by SendKeys

---

**Version:** 0.4.17
**Date:** 2026-10-01

## Language and runtime

- Default form instances, as in VB: a form's class name stands for one instance made on first use (`frmOptions.Show()`, `frmOptions.txtName.Text`, `frmOptions.Caption = "x"`); `run(Form1)` makes the running form the default one
- `Form_QueryUnload(UnloadMode)` before `Form_Unload`, telling why the form closes (`vpFormControlMenu`, `vpFormCode`, `vpAppTaskManager`, `vpFormOwner`); returning True keeps it open
- A form's `Icon` property: its own window icon (an image file), else the program's
- The Kitchen Sink's dialog is used through its default instance, has its own icon and tells why it closed

---

**Version:** 0.4.16
**Date:** 2026-10-01

## Kitchen Sink

- Closing the Kitchen Sink no longer asks for confirmation; its File > End menu item is now "End (at once)"

---

**Version:** 0.4.15
**Date:** 2026-10-01

## Language and runtime

- `PopupMenu(Menu, Flags, X, Y, DefaultMenu)`, a Form method, as in VB: one of the form's menus (typically an invisible menu-bar menu) shown as a context menu at the mouse or at X, Y, aligned left, centered or right (`vpPopupMenuLeftAlign`, `vpPopupMenuCenterAlign`, `vpPopupMenuRightAlign`), with DefaultMenu in bold; it waits for the choice and returns the chosen item (or None)
- The Kitchen Sink's Menus page: a popup menu on a right-click, and one under a button

---

**Version:** 0.4.14
**Date:** 2026-10-01

## Controls

- User controls (VB's UserControl): your own controls, designed like forms and placed on forms from the Toolbox
  - A `UserControl` subclass with its constituent controls on its `Surface`, its properties declared with `Property(...)` and its events with `Events` (with arguments, `"Change(Value)"`), raised with `RaiseEvent`
  - Its own events: `UserControl_Initialize`, `UserControl_PropertyChanged(PropertyName)`, `UserControl_Resize`, Click, mouse and key events; its controls' events are its methods; `UserMode`
  - It runs on forms in the designer (showing its property values), without its controls' events

## IDE

- Project > Add User Control (and in the Project panel), a User Controls group, the project's `user_controls`
- A user control's designer: its surface without a window frame, its own properties only; its code window's UserControl events
- The project's user controls in the Toolbox; placed on a form, the form imports their class, and the Properties window and code window know their properties and events
- User controls are loaded from their current text and again a moment after an edit; forms using them are redrawn

## Kitchen Sink

- A user control, `ctlRating` (stars), and a "Your own controls" page using it three times

## Other

- The backlog's related items combined

---

**Version:** 0.4.13
**Date:** 2026-10-01

## Controls

- Shape, as in VB: a rectangle, square, oval, circle, rounded rectangle or rounded square (`Shape`), with a border (`BorderStyle`, `BorderColor`, `BorderWidth`), a solid or hatched fill (`FillStyle`, `FillColor`) and, opaque, a `BackColor` (`BackStyle`); no events, clicks go through
- Constants `vpShape...`, `vpFS...` and the hatch styles, and `vpBS...` border styles (for Shape and Line)
- The Kitchen Sink's "Lines, shapes and z-order" page shows every kind of Shape and changes one from lists

---

**Version:** 0.4.12
**Date:** 2026-10-01

## Controls

- DockPanel, a dockable tool window (a container with a caption bar):
  - Docked to an edge of its form (`Align`), sharing the edges with the form's other docked controls; its inner edge resizes it (`Resizable`)
  - Floating in a window of its own (`Floating`, `Float()`, `Dock(Align)`, `FloatLeft`, `FloatTop`, `FloatWidth`, `FloatHeight`, `FloatMove`), showing and hiding with its form
  - Dragging its caption bar floats it and docks it on the edge it is dropped near (a frame shows where); double-clicking it or its float button floats or docks it (`Floatable`)
  - Its close button hides it (`Closable`; the `Close` event can cancel); `Visible = True` shows it again where it was
  - `DockChange` and `Resize` events
- The form's `DockLayout`: where all its DockPanels are, as text to keep and set again
- A Kitchen Sink page, "Docking panels": Tools, Properties and Output panels to float, dock, close, show again and save the layout of

---

**Version:** 0.4.11
**Date:** 2026-10-01

## Projects

- New projects (and the Kitchen Sink) no longer get a copy of the VP6 icon in an `icons` folder: without an icon of their own they use the VP6 icon from the VP6 installation (their windows, the Dock or taskbar, and executables made with vp6-make)

---

**Version:** 0.4.10
**Date:** 2026-10-01

## Controls

- FlexGrid, a grid like VB's MSFlexGrid:
  - `Rows`, `Cols`, `FixedRows` and `FixedCols` (headings that stay put while scrolling), `TextMatrix(r, c)` and `TextMatrix[r, c] = "x"`, `FormatString`
  - The current cell and the selection: `Row`, `Col`, `Text`, `RowSel`, `ColSel`, `SelectionMode`; `EnterCell`, `LeaveCell`, `RowColChange`, `SelChange`
  - `CellBackColor`, `CellForeColor`, `CellFontBold`, `CellFontItalic`, `CellAlignment`; `ColWidth`, `RowHeight`, `ColAlignment`, `RowData`
  - `AddItem`, `RemoveItem`, `Clear`, `Sort` (generic, numeric, text with or without case, both ways); `TopRow`, `LeftCol`, `Scroll`, `MouseRow`, `MouseCol`; `AllowUserResizing`, `GridLines`
  - Editing (beyond MSFlexGrid): `Editable`, editors per column (`ColEditor`, `ColList`) or cell (`CellEditor`, `CellList`): text, list, check box, color, a `...` button (`CellButtonClick`) or none; `BeforeEdit`, `ValidateEdit`, `AfterEdit`; `EditCell()`
- Constants `vpGridEdit...`, `vpGridSort...` and `vpGridSelection...`
- A Kitchen Sink page, "FlexGrid": a sortable price list and an editable property sheet with an editor per cell

---

**Version:** 0.4.9
**Date:** 2026-10-01

## Controls

- CodeBox, a code editor control:
  - Syntax coloring: `Language` (Python, in light or dark colors) and a `Highlight(Line, Text, State)` event coloring parts of each line with `HighlightText`, its returned State carried to the next line; `Rehighlight()`
  - A gutter with line numbers (`LineNumbers`), markers (`LineMarker[Line] = "●"`, moving with their lines) and `GutterClick(Line)`
  - The current line shaded (`HighlightCurrentLine`, `CurrentLineColor`)
  - Hidden (folded) lines: `HideLines`, `ShowLines`, `IsLineHidden`, a + in the gutter
  - Protected lines the user can't change but code can: `ProtectLines`, `UnprotectLines`, `IsLineProtected`, `ProtectedColor`, the `ProtectedEdit(Line)` event
  - Auto-indent (`AutoIndent`), Tab and Shift+Tab indenting (`TabWidth`, `UseTabs`, `AcceptsTab`), `WordWrap`, `Locked`, a fixed-width font, and the TextBox editing API
- A Kitchen Sink page, "CodeBox": Python code with TODO and FIXME marked, breakpoints and a foldable, protected region in the gutter

---

**Version:** 0.4.8
**Date:** 2026-10-01

## Controls

- An editing API shared by TextBox and RichTextBox (a line is a paragraph, lines and columns count from 0):
  - Lines and columns: `LineCount`, `GetLine`, `GetLineFromChar`, `GetCharFromLine`, `GetColumnFromChar`, and the caret's `CurrentLine` and `CurrentColumn` (setting them moves it)
  - The caret on screen: `CaretLeft`, `CaretTop`, `CaretHeight`; `GetCharFromPoint(X, Y)`
  - Scrolling: `FirstVisibleLine`, `ScrollLeft`, `ScrollToCaret()`
  - Undo: `Undo()`, `Redo()`, `CanUndo`, `CanRedo`, `ClearUndo()`
  - `AcceptsTab`: Tab types a tab instead of moving to the next control
  - TextBox gets the `SelChange` event
- A Kitchen Sink page, "Editing text": a small code editor with line and column, Undo/Redo, Indent, Go to line, Tab, the word under the mouse, and completions under the caret

---

**Version:** 0.4.7
**Date:** 2026-10-01

## Controls

- RichTextBox: text with fonts, colors, bold, italic, underline and strikethrough, and aligned paragraphs
- The selection's format: `SelBold`, `SelItalic`, `SelUnderline`, `SelStrikeThru`, `SelColor`, `SelFontName`, `SelFontSize`, `SelAlignment`; None (VB's Null) when the selection is mixed; with nothing selected, the format of what is typed next
- `SelStart`, `SelLength`, `SelText`, and the `SelChange` event
- `AppendText(Text, Color, Bold, Italic, Underline)`: formatted text added at the end without moving the selection, following the end like a log
- `Find` (whole word, match case, no highlight: `vpRtfWholeWord`, `vpRtfMatchCase`, `vpRtfNoHighlight`), `GetLineFromChar`
- Formatting as HTML instead of VB's RTF: `TextHTML`, `SelHTML`, `LoadFile`/`SaveFile` with `vpRtfHTML` or `vpRtfText`
- `Locked`, `MaxLength`, `ScrollBars`, `BorderStyle`; pasting keeps formatting but leaves out pictures and tables
- A RichTextBox Toolbox icon
- A Kitchen Sink page, "RichTextBox": a small word processor (formatting buttons kept in step with the selection, Find, Save and Load as HTML, a word count) and a colored log

---

**Version:** 0.4.6
**Date:** 2026-09-30

## Controls

- DriveListBox, DirListBox and FileListBox, VB's file system controls, linked in their Change events (`Dir1.Path = Drive1.Drive`, `File1.Path = Dir1.Path`)
- DriveListBox: `Drive` (drive letters on Windows; `/` and the mounted volumes on macOS and Linux), `Refresh`, `Change`
- DirListBox: `Path` under its parent folders and above its subfolders, opened by double-click (`Change`); VB's negative `List` indexes (`List(-1)` is Path, `List(-2)` its parent, `List(0)`... its subfolders), `ListIndex`, `ShowHidden`, `Refresh`, `Click`
- FileListBox: the files in `Path` matching `Pattern` (`"*.png;*.jpg"`, not case-sensitive), `FileName` (setting it changes Path, Pattern or the selection), `Hidden`, `Refresh`, `PathChange` and `PatternChange`; otherwise a ListBox (selection, MultiSelect, Click, DblClick)
- Toolbox icons for all three
- A Kitchen Sink page, "Drives, folders and files": the three linked, a pattern chooser, hidden files, and the chosen file's size and picture

---

**Version:** 0.4.5
**Date:** 2026-09-30

## Controls

- Label `BackStyle`, as in VB: Opaque (the default) fills the label's box with its BackColor, or its container's color, hiding what is behind it; Transparent lets a picture or other controls behind it show through, and ignores BackColor. Constants `vpTransparent` and `vpOpaque`
- The Kitchen Sink's Pictures page has an opaque and a transparent label on its picture

---

**Version:** 0.4.4
**Date:** 2026-09-30

## Controls

- Label access keys, as in VB: an `&` before a letter in a Label's Caption underlines it, and Alt+the letter (on macOS Control+Option+the letter, which leaves Option+letter for typing accented letters) moves the focus to the next control in the tab order (going round, skipping hidden and disabled ones)
- Label `UseMnemonic`: False shows the `&` as it is, with no access key; `AccessKey` gives the key's letter
- The Kitchen Sink's Text page has access keys on its labels, and a label with UseMnemonic = False

---

**Version:** 0.4.3
**Date:** 2026-09-30

## Repository

- The Calculator and GuessNumber samples are gone (the Kitchen Sink template demonstrates every feature); the executables workflow no longer makes the Calculator sample, and the source distribution has the docs and the tests

---

**Version:** 0.4.2
**Date:** 2026-09-30

## Controls

- ListBox and ComboBox `NewIndex` (where the item AddItem added last is, also when Sorted moved it) and `TopIndex` (the item at the top of the list; setting it scrolls)
- ListBox `SelCount`, and `Selected` can be set: `List1.Selected[2] = True` (VB's `List1.Selected(2) = True`)
- ListBox `Style = 1` (Checkbox): a check box in front of every item, `Selected` while checked, and the `ItemCheck(Item)` event when the user checks or unchecks one
- ComboBox `Style = 1` (Simple Combo): an editable text above a list that is always shown; and the ComboBox `DropDown` event, just before its list drops down
- The Kitchen Sink's Lists page has a Checkbox ListBox, a Simple Combo, a ComboBox adding what was typed when it drops down, and uses NewIndex and TopIndex

---

**Version:** 0.4.1
**Date:** 2026-09-30

## Controls

- ListBox and ComboBox `ItemData`: a value kept with each item, like VB's (`ItemData(i)` reads it, `ItemData[i] = 42` sets it), moving with its item when the list is sorted or items are removed
- Per-item pictures and fonts for ListBox and ComboBox: `ItemImage` (a Key or Index in the control's new `ImageList`, or a picture file), `ItemBold`, `ItemItalic` and `ItemForeColor`
- The Kitchen Sink's Lists page keeps its colors in `ItemData`, shows each color's name in its color, and gives the list pictures, with a star and italics for added items

---

**Version:** 0.4.0
**Date:** 2026-09-30

## Distribution

- VP6 is ready to publish on PyPI as `vp6` (`pip install vp6`, `pip install "vp6[make]"` for standalone executables): MIT license (`LICENSE`), author, classifiers and keywords in `pyproject.toml`; the wheel has the package with its pictures and Kitchen Sink templates and the `vp6`, `vp6-run` and `vp6-make` commands, the source distribution also the docs, samples and tests
- Publishing: pushing a tag `v<version>` runs a GitHub Actions workflow that checks the tag against the version, builds and checks the distributions and uploads them with PyPI's trusted publishing; "Releasing" in the development guide has the one-time PyPI setup and the manual alternative
- `vp6-make` no longer gives PyInstaller VP6's folder when VP6 is a normal install (in site-packages), which PyInstaller warned about and will refuse

---

**Version:** 0.3.36
**Date:** 2026-09-30

## IDE

- File > Make Executable… makes the project a standalone program that runs without Python, PySide6 or VP6 installed (VB's Make Project1.exe): a macOS app, a Windows .exe or a Linux program, in the project's `dist` folder, optionally as one file; its output shows in the Output window, and a message gives where it is (Show in Folder)

## Projects and programs

- `vp6-make Name.vp6p [--onefile] [--dist DIR]` (or `python -m vp6.make`) makes the executable from the command line, with PyInstaller (`pip install "vp6[make]"`)
- The executable has the project's files in their folders (so forms find their pictures and code its data files), everything its code imports, VP6 and PySide6, and the project's icon
- Executables are made for the system they are made on; a GitHub Actions workflow makes and runs one on Linux, Windows and macOS, and makes the Calculator sample for each

---

**Version:** 0.3.35
**Date:** 2026-09-30

## Controls

- Graphical buttons (`Style = 1`, as in VB): a CommandButton shows its `Picture` above its Caption, its `DownPicture` while pressed and its `DisabledPicture` while disabled (else the Picture grayed)
- Toggle buttons: a Graphical CheckBox stays pressed while its Value is `vpChecked`; Graphical OptionButtons are pressed one at a time, like a toolbar's group (exclusive with the container's ordinary option buttons too); both show pictures like a Graphical CommandButton
- A Graphical button's Caption is as large as an ordinary button's; changing Style keeps a CheckBox's or OptionButton's Value without a Click
- The Kitchen Sink's Buttons page has a picture button, a toggle CheckBox (Underline) and toggle OptionButtons (Alignment)

---

**Version:** 0.3.34
**Date:** 2026-09-30

## Controls

- ListView: items shown as large icons, small icons, a list, or a report with columns (`View`), keeping the selection when the view changes. Items have a Text, pictures from two ImageLists (`Icon` for the Icon view, `SmallIcon` for the others) and SubItems, their texts in the Report view's other columns; columns have a title, a width and an alignment. With `Sorted` the items stay sorted by the `SortKey` column, A to Z or Z to A (`SortOrder`). `MultiSelect`, `Checkboxes`, `HideColumnHeaders`, `SelectedItem`, `HitTest`. `ItemClick` gets the ListItem, `ColumnClick` the ColumnHeader, `ItemCheck` the ListItem
- The ListItems collection (`ListItems(Index)` or `ListItems(Key)`, `Count`, `Add`, `Remove`, `Clear`) and ListItem objects (`Text`, `Key`, `Index`, `Icon`, `SmallIcon`, `SubItems`, `Selected`, `Checked`, `ToolTipText`, `Tag`, `EnsureVisible`); `item.SubItems(1)` reads and `item.SubItems[1] = "x"` sets a SubItem
- The ColumnHeaders collection and ColumnHeader objects (`Text`, `Key`, `Index`, `Width`, `Alignment`, `SubItemIndex`, `Tag`)
- In the designer, `ColumnHeaders` and `ListItems` are lists of lines: `Text|Key|Width|alignment` and `Text|Key|Icon|SmallIcon|SubItem 1|SubItem 2...`
- Constants `vpLvwIcon`, `vpLvwSmallIcon`, `vpLvwList`, `vpLvwReport`, `vpLvwColumnLeft`, `vpLvwColumnRight`, `vpLvwColumnCenter`, `vpLvwAscending`, `vpLvwDescending`
- A new Kitchen Sink page, "ListView"

## Fixes

- Pictures from an ImageList shown smaller than they are (e.g. 32-pixel pictures in a 16-pixel ImageList) are sharp on high-DPI screens

---

**Version:** 0.3.33
**Date:** 2026-09-30

## IDE

- A splash screen when the IDE starts: the VP6 logo with the version centered under it, for two seconds, while the IDE window is built; it can't be moved, resized or closed, and closes itself. `vp6 --no-splash` starts without it (options may come before or after a project file)

---

**Version:** 0.3.32
**Date:** 2026-09-30

## Controls

- ImageList: a collection of pictures for other controls, invisible at run time. A TreeView's, TabStrip's or Toolbar's `ImageList` names it, and their nodes', tabs' and buttons' `Image` is a picture's Key or Index. All its pictures get one size (`ImageWidth` × `ImageHeight`, or the first picture's); the controls using it follow its changes, and it may come before or after them
- The ListImages collection: `ListImages(Index)` or `ListImages(Key)`, `Count`, `Add`, `Remove`, `Clear`; a ListImage's `Picture` (its file, also usable as an Image's or PictureBox's `Picture`), `Key`, `Index`, `Tag`, `Width`, `Height`
- In the designer, `ListImages` is a list of `path|key` lines, with an **Add Pictures…** button to pick files
- TreeView: `ImageList`, and `Image` in the designer's outline (`Text|key|image`); TabStrip: `ImageList`, and a tab's `Image` (`Caption|Key|ToolTipText|Image`)
- Toolbar: a row of buttons docked to the top of a form (or the bottom, or the sides as a vertical toolbar), as tall as its buttons need. Buttons show a picture from an ImageList and a Caption (under the picture or beside it: `TextAlignment`); they are ordinary buttons, Check buttons (pressed or not), ButtonGroup buttons (adjacent ones of which one is pressed) or separators. `ButtonClick` gets the Button
- The Buttons collection: `Buttons(Index)` or `Buttons(Key)`, `Count`, `Add`, `Remove`, `Clear`; a Button's `Caption`, `Key`, `Index`, `Image`, `Style`, `Value`, `ToolTipText`, `Enabled`, `Visible`, `Tag`, and its `Left`, `Top`, `Width`, `Height`
- In the designer, `Buttons` is a list: one button per line, `Caption|Key|Image|ToolTipText|options` (check, group, pressed, disabled, hidden), `-` for a separator
- Constants `vpTbrDefault`, `vpTbrCheck`, `vpTbrButtonGroup`, `vpTbrSeparator`, `vpTbrUnpressed`, `vpTbrPressed`, `vpTbrTextAlignBottom`, `vpTbrTextAlignRight`
- The Kitchen Sink's TreeView and TabStrip pages show pictures from ImageLists, drawn when the project is created
- The Kitchen Sink window has a Toolbar: previous and next page, the navigation pane (a Check button) and the color schemes (a ButtonGroup), in step with the View menu

## Fixes

- Opening a new Kitchen Sink in the IDE could fail with "Internal C++ object (QCommonStyle) already deleted": a form with a forced light or dark scheme kept the shared Fusion style's Python wrapper, which PySide invalidated when a widget it was set on (a Toolbar's rebuilt button) was destroyed. The style is now fetched each time it is needed, with a fresh wrapper when the old one was invalidated

---

**Version:** 0.3.31
**Date:** 2026-09-30

## Controls

- TabStrip: a row of tabs, on any side (`Placement`). Like VB's it isn't a container: each tab's Frame goes over its client area (`ClientLeft`, `ClientTop`, `ClientWidth`, `ClientHeight`, right already in `Form_Load`) and `Click` shows the selected one. `Click` fires when another tab is selected, by the user or by code; returning `True` from `BeforeClick` keeps the current tab
- The Tabs collection: `Tabs(Index)` or `Tabs(Key)`, `Count`, `Add`, `Remove`, `Clear`; a Tab's `Caption`, `Key`, `Index`, `ToolTipText`, `Tag`, `Selected`; `SelectedItem` (a Tab, Index or Key), kept when tabs are added or removed
- In the designer, `Tabs` is a list: one tab per line, `Caption|Key|ToolTipText`
- Constants `vpTabPlacementTop`, `vpTabPlacementBottom`, `vpTabPlacementLeft`, `vpTabPlacementRight`
- A new Kitchen Sink page, "TabStrip"

---

**Version:** 0.3.30
**Date:** 2026-09-30

## Controls

- StatusBar: a bar of panels docked to the bottom of a form (or the top), like an aligned PictureBox. Panels show a text, the time, the date, or the state of Caps Lock, Num Lock, Insert or Scroll Lock (dimmed while off); they are Spring (sharing the space left), as wide as their contents, or a fixed width, aligned left, center or right. `PanelClick` and `PanelDblClick` get the Panel. Style = Simple shows `SimpleText` across the bar
- The Panels collection: `Panels(Index)` or `Panels(Key)`, `Count`, `Add`, `Remove`, `Clear`; a Panel's `Text`, `Key`, `Width`, `AutoSize`, `Style`, `Alignment`, `ToolTipText`, `Visible`, `Enabled`, `Tag`, `Left`
- In the designer, `Panels` is a list: one panel per line, `Text|Key|options` (e.g. `Ready|status|spring`, `|clock|time 80 right`)
- Constants `vpSbrNormal`, `vpSbrSimple`, `vpSbrText` … `vpSbrDate`, `vpSbrNoAutoSize`, `vpSbrSpring`, `vpSbrContents`, `vpSbrLeft`, `vpSbrCenter`, `vpSbrRight`
- The Kitchen Sink window has a StatusBar (status text, Caps Lock, and a clock that shows the date when clicked) instead of a PictureBox with a Label

---

**Version:** 0.3.29
**Date:** 2026-09-30

## IDE

- VP6 has an icon: the VP6 cubes, in four sizes (32 to 256 pixels), for the IDE's window and in the Dock or taskbar
- New projects (Standard EXE, Console Application and the Kitchen Sink) get the VP6 icon as the program's icon, in an `icons` folder, to replace with your own
- The project's `Icon` in the Properties panel: choose an image file in the project's folder (empty: the VP6 icon)

## Projects and programs

- The project file's `icon`: image files relative to the project, sizes of one picture (or one file); a windowed program shows it for its windows and in the Dock or taskbar
- A VP6 program without an icon of its own shows the VP6 icon

---

**Version:** 0.3.28
**Date:** 2026-09-30

## Controls

- ProgressBar: a bar filled from `Min` to `Max` as `Value` grows (a Value outside them is kept at the nearer end), horizontal or vertical
- Slider: a thumb on a scale with tick marks (`TickStyle`, `TickFrequency`), `SmallChange` / `LargeChange`, horizontal or vertical; `Scroll` while the thumb is dragged, `Change` once the value has changed
- UpDown: arrow buttons stepping a `Value` by `Increment` between `Min` and `Max` (`Wrap` to go round), vertical or horizontal, repeating while held; `Change`, `UpClick`, `DownClick`. A buddy control (`BuddyControl`, `BuddyProperty`, `SyncBuddy`) shows the value, and a number typed into it is where the next click starts
- Constants `vpOrientationHorizontal` / `vpOrientationVertical` and `vpTickBottomRight`, `vpTickTopLeft`, `vpTickBoth`, `vpTickNone`
- All three in the Toolbox (with icons), the designer, the API reference, and a new Kitchen Sink page, "Sliders, progress and spinners"

---

**Version:** 0.3.27
**Date:** 2026-09-30

## IDE

- The Project panel is organized in groups and subgroups instead of reflecting folders on disk: a group can hold forms, modules and other groups, and files can also sit at the top level. Forms and Modules are the default groups, and new forms and modules go where files of their kind are; nothing else about them is special. The context menu has New Group…, Rename Group…, Delete Group (what it held moves up), and Move to (the project or any other group); items can also be dragged onto a group, a file (into its group) or the project. A new form or module goes in the selected group. Within each group, subgroups come first, then files, each sorted by name. Duplicate names among siblings are refused with a message
- Selecting a group shows its (Name) in the Properties panel, where it can be renamed (any name except a sibling's)
- The Project panel's Name button cycles through four orders: A to Z with the groups first, A to Z with the groups among the forms and modules, and the same two Z to A; the IDE remembers the choice
- The project file stores the groups (`"groups"` in `PROJECT`, written over several lines); `forms` and `modules` still say what each file is, and projects without groups get the two default groups
- The Kitchen Sink's pages are in a Pages subgroup of Forms
- The project item at the top of the Project panel can't be collapsed (no arrow; double-click and the Left/minus keys leave it open)
- The Project panel's +/- button expands every group, or collapses them all when everything is open; groups you collapse stay collapsed when the panel is refilled (e.g. after adding a form)
- The Project panel has two views: Project (the groups) and Files, the project's folder as it is on disk, with folders and all files (hidden files and folders with the Hidden button; never the project file, `.git` or `__pycache__`). In the Files view forms and modules open, set the startup object and are removed as in the Project view; it follows changes on disk; sorting and +/- work on its folders. The IDE remembers the view
- The Files view changes the project's folder: new folders and subfolders (its New Folder button, New Folder… in the context menu of a folder or file, or Project > Add Folder…, which shows the Files view), Rename… (files and folders), Delete (to the Trash; forms and modules in it leave the project, after asking) and Move to, or drag and drop onto a folder. The forms and modules in a renamed or moved file or folder stay in the project, in their groups, with their windows open; renaming a form's or module's file updates the imports of it in the other files. A form's or module's file keeps a Python name, unique in the project. New forms and modules go in the selected folder
- Several items can be selected in the Project panel (Ctrl/Cmd-click, Shift-click) and moved at once, in both views: dragged onto a group or folder, or with the context menu's Move N Items to. A selected group or folder takes what is in it; the moved items stay selected; any that can't move are listed in one message while the others move
- Forms and modules in subfolders run: the program imports them by name from every folder holding one
- The Outline highlights the item the code editor's cursor is in: the function or method (inside its class), class, variable or top-level code, from a definition's first decorator to its last line; it follows as you move and type, in any sort order
- Panels sharing a place (Immediate and Output, Properties and Outline) have their tabs above them instead of below
- About VP6 shows the VP6 logo, and is in the Help menu on every platform (on macOS Qt had moved it to the application menu, where it also stays)

## Fixes

- The Project panel no longer uses `QTreeWidgetItemIterator`, whose items' Python wrappers could crash the IDE the next time the panel was refilled (e.g. after a drag and drop)

---

**Version:** 0.3.26
**Date:** 2026-09-30

## IDE

- The Project panel lists its forms and modules sorted by name, A to Z by default (they were in the order they were added to the project); its Name ▲/▼ button reverses the order, keeping the selected file selected, and the IDE remembers the choice

---

**Version:** 0.3.25
**Date:** 2026-09-30

## IDE

- The Outline window and the Properties panel take turns in one place: while a code window is active the Outline window replaces the Properties panel, and for a designer (or when no window is open) the Properties panel is back; View > Outline Window and F4 switch them by hand
- A panel closed with its close button stays closed (neither comes back by itself) until View > Outline Window or F4 opens it

---

**Version:** 0.3.24
**Date:** 2026-09-30

## Programming model (the `vp6` library)

- Menu negotiation, like VB's: a form shown in another form (`ShowIn`) has no menu bar of its own; while it is visible, its menu bar menus join the window's menu bar, placed by their `NegotiatePosition`: None (the default, not shown), Left (before the window's menus), Middle (after its first menu), Right (after its menus, before its own Right ones, e.g. Help); constants `vpNegotiateNone`, `vpNegotiateLeft`, `vpNegotiateMiddle`, `vpNegotiateRight`
- The merged menus leave when the form is hidden, replaced or unloaded; popped out with `ShowIn(None)` it has its own menu bar again; choosing a merged item or its Shortcut fires the inner form's handler; menus added in code and changed positions apply at once
- `Form.NegotiateMenus` (default True) on the window turns this on or off; a window without menus gets a menu bar for the merged ones
- Also on macOS: the merged menus are on the window's system menu bar, instead of an embedded form's bar attached to a child widget

## IDE

- The Menu Editor has VB's NegotiatePosition box

## Kitchen Sink

- The Menus page has a Page menu of its own that joins the window's menu bar while the page is visible; the window's Help menu has NegotiatePosition = Right, so it stays last

---

**Version:** 0.3.23
**Date:** 2026-09-30

## Programming model (the `vp6` library)

- Fix: `End()` ran every form's `Form_Unload` before ending the program (it closed the windows first), so e.g. a "Close?" question appeared and its answer was ignored; now it ends at once without any Unload event, like VB's `End` (the Kitchen Sink's File > End and the End button on its App page)

---

**Version:** 0.3.22
**Date:** 2026-09-30

## Kitchen Sink

- Redesigned explorer-style: Form1 is a window with a TreeView index of the topics on the left (with a Splitter), the page title across the top, a status bar across the bottom, and a scrolling content pane showing the chosen topic's page; all laid out with docked PictureBoxes (Align Bottom, Left, Top and Fill), without layout code
- Each topic is a page, a form of its own designed on its own (pgText, pgLists, …), shown in the content pane with `ShowIn`; a page is loaded the first time it's chosen and shown again afterwards; the first page is an introduction (a Markdown Label whose links open the pages)
- Pages: Text and labels, Buttons and options, Lists, Scroll bars, Pictures, Lines and z-order, TreeView, Timer (runs only while visible), Docked panes and Splitter, Scrolling (a page taller than the pane), Forms inside forms (pops out and back), Dialogs (MsgBox, InputBox, the modal dialog, Beep), Color schemes, Keyboard, Mouse, Control arrays, Menus, App/Screen/Clipboard/Debug/DoEvents/End
- Menus: File (End with Ctrl+Q, Close), View (the navigation pane, the color schemes as a menu control array kept in step with the Color schemes page), Bookmarks (a menu control array the Menus page adds pages to at run time), Help (Keys with F1, About)
- Closing the window asks first, then unloads every page (also one popped out)

## Controls

- The Splitter's bar uses the button color when it has no BackColor (it was drawn black in the designer)

---

**Version:** 0.3.21
**Date:** 2026-09-30

## Programming model (the `vp6` library)

- A form shown in a container (`ShowIn`) gets `Form_Activate` when it becomes visible there (after `Form_Load` the first time, and whenever it or its container is shown again) and `Form_Deactivate` when it stops being visible (hidden, its container hidden, replaced, moved out with `ShowIn(None)`); window activation no longer fires them for it; an unloaded form gets `Form_Unload`, not `Form_Deactivate`
- A form shown filling a container replaces the other forms filling it: they are hidden and deactivated, not unloaded, so coming back to one doesn't fire `Form_Load` again (forms shown with `Fill=False` are left alone)
- Fix: moving a form that was showing as a window into a container now activates it there

## Kitchen Sink

- frmEmbedded counts the seconds it has been visible in its pane: `Form_Activate` starts its Timer and `Form_Deactivate` stops it (e.g. when the pane is hidden)

---

**Version:** 0.3.20
**Date:** 2026-09-30

## Controls

- PictureBox `Align = 5 - Fill` (`vpAlignFill`): the PictureBox takes all the space the edge panes (Top, Bottom, Left, Right, Splitters) leave, placed after them whatever its creation order, and follows that space as the form resizes or a Splitter is dragged; several Fill panes share the space (hidden ones take none), e.g. one page per pane

## Kitchen Sink

- frmEmbedded is laid out with two docked panes instead of Form_Resize code: `picButtons` at the bottom and `picInfo` filling the rest, each sizing what is on it in its Resize event

---

**Version:** 0.3.19
**Date:** 2026-09-30

## Controls

- Label `TextFormat`: Plain (the default, as before), Rich Text (HTML: bold, italic, headings, colors, links) or Markdown (`**bold**`, `# heading`, lists, `[text](link)`); constants `vpPlainText`, `vpRichText`, `vpMarkdown`
- Label `LinkClick(URL)` event when a link in a formatted caption is clicked (also with the keyboard); without a handler, the link opens in the default browser; links aren't clickable in the designer
- A Label's Caption can have several lines, edited with the "…" button in the Properties window; in plain text `&` access-key marks are still hidden, formatted captions are shown as written

## Kitchen Sink

- frmEmbedded's description is a Markdown Label with bold text, code and a link that pops the form out

---

**Version:** 0.3.18
**Date:** 2026-09-30

## Controls

- PictureBox `ScrollBars` (None, Horizontal, Vertical, Both): the PictureBox scrolls the controls in it, with scroll bars that appear only when they reach beyond its edges in that direction (at run time); controls keep their positions and the picture stays in place
- `ScrollLeft` and `ScrollTop` read or set the scroll position (setting it right after adding controls works), and the PictureBox `Scroll` event fires when it changes (also by the mouse wheel); clicks on the empty area are still the PictureBox's `Click`
- Constants `vpSBNone`, `vpHorizontal`, `vpVertical`, `vpBoth` for `ScrollBars` (TextBox and PictureBox), like VB's
- A form shown in a scrolling PictureBox (`ShowIn`) fills the visible width and height but keeps at least its own designed size, so a taller form scrolls

## Kitchen Sink

- `picEmbed` has vertical scroll bars, and `frmEmbedded` is designed taller than the pane, which therefore scrolls down to its Pop out button

---

**Version:** 0.3.17
**Date:** 2026-09-30

## Controls

- Splitter control: a bar the user drags to resize a docked pane; it docks with `Align` (Left by default) like an aligned PictureBox, right after the pane it resizes (the nearest earlier control docked to the same edge)
- Dragging resizes the pane's Width (Left, Right) or Height (Top, Bottom) live, the right way for every edge; `Moved` fires when the user lets go; `MinSize` keeps both the pane and the space beside it from getting smaller; `BackColor`, `Enabled`, split cursors and a grip
- PictureBox `Resize` event, like VB's: fires when the PictureBox's size changes, e.g. when the form or a Splitter resizes a docked pane
- A PictureBox always paints its background (its `BackColor`, or the color scheme's window color), like VB's, so a docked pane covers what is underneath
- Docked panes are all in place before any `Resize` handler runs (moves are applied before resizes), and a docked pane's `Width`/`Height` is its thickness, applied by the form's layout

## IDE

- Splitter in the Toolbox, with its own icon; in the designer it docks beside the pane before it

## Kitchen Sink

- The TreeView index and the embedded form are in a side pane docked to the right, with a Splitter beside it; dragging it resizes the pane, whose `Resize` event keeps the index and the embedded form as wide as the pane, and the status bar stops at the Splitter

---

**Version:** 0.3.16
**Date:** 2026-09-30

## Controls

- PictureBox `Align` like VB (`vpAlignNone`, `vpAlignTop`, `vpAlignBottom`, `vpAlignLeft`, `vpAlignRight`): a PictureBox directly on the form docks to that edge of its client area and follows the form's size; Top and Bottom panes span the width and keep their Height, Left and Right panes span the height and keep their Width
- Several docked panes stack in the order they were created, each taking its edge of the space the earlier ones left; hidden panes take no space; setting a pane's Left or Top has no effect, its thickness can be changed at run time
- Panes are placed before `Form_Resize` fires, below an in-window menu bar, and also in a form shown in a container (`ShowIn`)

## IDE

- The designer docks aligned PictureBoxes live, also while the form is resized, and stores where they are docked; a docked pane dragged away goes back to its edge

## Kitchen Sink

- frmEmbedded's button sits on a PictureBox docked to the bottom (`Align = 2 - Bottom`) instead of being moved in `Form_Resize`

---

**Version:** 0.3.15
**Date:** 2026-09-29

## Programming model (the `vp6` library)

- Forms inside forms: `form.ShowIn(Container)` shows a form designed on its own inside a PictureBox or Frame of another form, or inside another form; `Form_Load` fires as for `Show`
- A form shown in a container fills it (inside a Frame: below the caption) and follows its size, firing `Form_Resize`; with `ShowIn(Container, Fill=False)` it keeps its size at its `Left` and `Top`
- `ShowIn(None)` makes it a window again, and `ShowIn` another container moves it there; `Form.Container` tells where it is (None for a window)
- While in a container, the form has no title bar and its `Caption`, `BorderStyle`, `WindowState` and `StartUpPosition` apply only as a window; it hides and shows with its container; its Default and Cancel buttons work inside it
- `Unload()` unloads just that form; when the host form unloads, the forms shown in it get `Form_Unload` after the host's own and can't cancel it, then become (hidden) windows again; a form can't be shown inside itself or a form it holds

## Kitchen Sink

- A new form, `frmEmbedded`, shown in Form1's PictureBox `picEmbed` below the TreeView index; its button pops it out into a window of its own and puts it back; closing the Kitchen Sink also closes it when popped out

---

**Version:** 0.3.14
**Date:** 2026-09-29

## IDE

- A form's designer window (the startup form when the IDE opens a project, or any form opened later) is just large enough to show the whole form with its window frame; if that doesn't fit, it fills the main area, like maximized but without maximizing (which would make the following windows open maximized too)
- Code windows and other windows open entirely inside the main area: they are made smaller if needed and moved in, also when a closed window is reopened
- Windows opened before the IDE's window is shown are fitted once it is

---

**Version:** 0.3.13
**Date:** 2026-09-29

## Controls

- TreeView control, like VB's: a hierarchical list of nodes with `LineStyle` (tree lines or root lines), `Indentation`, `Checkboxes`, `Sorted`, `PathSeparator`, colors, font and the common properties
- The `Nodes` collection: `Nodes(key)`, `Nodes[key]` or by Index from 1, `Count`, iteration, `in`, `Add(Relative, Relationship, Key, Text, Image)` with VB's relationships (`vpTvwFirst`, `vpTvwLast`, `vpTvwNext`, `vpTvwPrevious`, `vpTvwChild`), `Remove` (with the node's children) and `Clear`
- `Node` objects: `Text`, `Key`, `Tag`, `Index`, `FullPath`, `Expanded`, `Selected`, `Checked`, `Bold`, `ForeColor`, `Image` (a picture file), `Sorted` (its children), `EnsureVisible()`, and the relatives `Parent`, `Child`, `Children`, `Next`, `Previous`, `FirstSibling`, `LastSibling`, `Root`
- `SelectedItem` (read, or select a node by Node or key) and `HitTest(X, Y)`
- Events `NodeClick`, `Expand`, `Collapse` and `NodeCheck` get the Node; they fire for the user's actions (clicks, also on the selected node, and keyboard moves), not when code changes the tree; also Click, DblClick, the mouse, key and focus events
- Filling a TreeView in the designer, which VB couldn't: the `Items` property is an outline, one node per line, indented under its parent, with `|key` at the end to give a node a key; in code, assigning `Items` rebuilds the tree
- Constants `vpTvwFirst`, `vpTvwLast`, `vpTvwNext`, `vpTvwPrevious`, `vpTvwChild`, `vpTvwTreeLines`, `vpTvwRootLines`

## IDE

- TreeView in the Toolbox, with its own icon; the designer shows the whole outline expanded; the Properties window edits `Items` in a dialog ("(Tree: N nodes)")

## Kitchen Sink

- A TreeView index of the Kitchen Sink's sections on the right (the form is wider): nodes typed in the designer, one added in code with `vpTvwChild`, `NodeClick` naming the control a node's key points at, and `Expand` counting a node's children

---

**Version:** 0.3.12
**Date:** 2026-09-29

## Controls

- Image control, a lightweight picture like VB's: `Picture`, `Stretch`, `BorderStyle` (None or Fixed Single), `Enabled`, `Visible`, `ToolTipText`, `Tag`, `ZIndex` and position/size; events `Click`, `DblClick`, `MouseDown`, `MouseMove`, `MouseUp`
- Unlike a PictureBox, an Image isn't a container, never takes the focus (no `TabIndex`) and has a transparent background; a disabled Image isn't grayed, it just gets no events
- With `Stretch = False` an Image takes the size of its picture (plus its border), also when the picture or the border changes at run time; with `Stretch = True` the picture is scaled to fill it

## IDE

- Image in the Toolbox, with its own icon; in the designer, choosing a picture for an Image without Stretch resizes it to the picture

## Kitchen Sink

- A stretched Image thumbnail of the logo under the big picture; clicking it shows or hides the big picture

---

**Version:** 0.3.11
**Date:** 2026-09-29

## IDE

- Fix: hovering the mouse over an end of a selected Line in the designer raised an error (`KeyError: 'p2'`) instead of showing the move cursor

## Tests

- A test now fails when Python code called by Qt raises (an event handler such as `mouseMoveEvent`, or a slot run from the event loop); PySide only printed those errors, so such bugs could hide behind a passing run

---

**Version:** 0.3.10
**Date:** 2026-09-29

## Controls

- Line control: a straight line from (`X1`, `Y1`) to (`X2`, `Y2`) in its container's coordinates, with `BorderColor` (unset: the color scheme's text color, so it follows light/dark), `BorderStyle` (Transparent, Solid, Dash, Dot, Dash-Dot, Dash-Dot-Dot, Inside Solid), `BorderWidth`, `Visible`, `Tag` and `ZIndex`; all changeable at run time with immediate effect
- A Line has no events and never takes the focus; clicks go through it to what is underneath

## IDE

- Line in the Toolbox (with its own icon): draw it from where the mouse is pressed to where it's released (a click makes a 100-pixel horizontal line)
- Selecting a Line by clicking near it (not anywhere in its bounding box, which may cover other controls); handles at its two ends drag one end, dragging the line moves it; the ends snap to the grid of its container (Alt: no snapping)
- Arrow keys move a Line, Shift+arrows don't resize it; pasted Lines are offset like other controls

## Kitchen Sink

- A dashed white Line over the Z-order labels (ZIndex 3), and a gray divider above the status bar that `Form_Resize` stretches to the window width

---

**Version:** 0.3.9
**Date:** 2026-09-29

## Programming model (the `vp6` library)

- Menus on forms: the `Menu` control, whose parent is the form (a menu on the menu bar) or another menu (an item or submenu of it), e.g. `self.mnuFileOpen = Menu(self.mnuFile, Caption='&Open...', Shortcut='Ctrl+O')`
- Menu properties: `Caption` (`&` access keys; `-` makes a separator line), `Checked`, `Enabled`, `Visible`, `Shortcut` (VB's list of keys: Ctrl+A..Z, F1..F12, Ctrl/Shift/Ctrl+Shift+F-keys, Ctrl+Shift+A..Z, Ctrl+Ins, Shift+Ins, Del, Shift+Del, Alt+Backspace) and `Tag`, all changeable at run time
- Menu `Click` event: when an item is chosen (also with its shortcut), and for a menu with items just before it opens; choosing an item doesn't change `Checked` (the handler does, like VB)
- Menu control arrays, e.g. a recent files list: `Load(self.mnuRecent, i)` adds an item right after the array's last element, `Unload` removes it
- On Windows and Linux the menu bar is inside the window, above the form's area: the window grows, and `Height`, `ScaleHeight` and control positions stay those of the area below the menu bar; on macOS the menus are in the macOS menu bar

## IDE

- Menu Editor (Tools > Menu Editor, Ctrl+E, also in the designer's context menu), like VB's: Caption, Name, Index, Shortcut, Checked, Enabled and Visible for each item; ← → to change an item's level, ↑ ↓ to move it, Next, Insert and Delete; the indented list of all items; OK checks the menus (names, arrays, levels, separators)
- Renaming a menu in the Menu Editor renames its event handlers; making it a control array (or not) adds (or removes) their `Index` parameter; one undo step
- The designer shows the form's menu bar under the title bar in every frame style; clicking a menu there shows its drop-down as it will look (shortcuts, check marks, separators, submenus), and choosing an item opens its Click code
- Menus appear in the Properties window's object list and can be edited there (including the Shortcut list); they aren't on the canvas, so selecting, aligning, copying and moving leave them out
- Menus appear in the code window's Object list with their Click event

## Kitchen Sink

- File (Dialog... with Ctrl+D, a separator, Close), View (Clock running, checked while the clock runs; the color schemes as the menu control array `mnuScheme`, whose check marks follow the option buttons) and Help (Keys, About) menus

---

**Version:** 0.3.8
**Date:** 2026-09-29

## Programming model (the `vp6` library)

- Control arrays: controls of one type sharing a name, told apart by `Index` (0 - 32767, not necessarily contiguous), declared as `self.cmdDigit = ControlArray()` with elements `self.cmdDigit[0] = CommandButton(...)`
- One event handler per control array, getting the element's `Index` first: `def cmdDigit_Click(self, Index)`, `def cmdDigit_MouseDown(self, Index, Button, Shift, X, Y)`
- Elements as `self.cmdDigit[i]`, VB's `self.cmdDigit(i)` or `Item(i)`; iteration in Index order, `Count`, `len()`, `LBound`, `UBound`, `i in array`
- `Load(self.cmdDigit, i)` / `self.cmdDigit.Load(i)` adds an element at run time (a hidden copy of the lowest element, last in the tab order); `Unload(self.cmdDigit, i)` removes elements added that way
- Every control has a read-only `Index` (`None` outside control arrays); control array elements can be containers (`CheckBox(self.fraGroup[1], ...)`)

## IDE

- Creating control arrays in the designer like VB: pasting a copy of a control asks "You already have a control named ... Do you want to create a control array?"; further copies join the array without asking
- Giving a control the name of another control of the same type asks the same question and makes it an element of that array; giving it a new name takes it out
- Index property in the Properties window, right under (Name): makes a control a one-element array, moves an element to another Index, or (cleared) makes a lone element a plain control again
- When a control becomes a control array (or stops being one), its event handlers get the `Index` parameter added (or removed); new handlers are created with it
- The Properties window lists elements as `cmdDigit(0)`; the code window's Object list shows an array once; completion knows `ControlArray` members (`self.cmdDigit.`) and element members (`self.cmdDigit[i].`, `self.cmdDigit(i).`)
- Fix: possible crashes when a code window or designer was closed or deleted while a deferred update was pending (deferred calls now have a context object; the designer follows OS light/dark changes through a bound method)

## Kitchen Sink and samples

- Kitchen Sink: the color-scheme option buttons are the control array `optScheme` with one handler, and the `cmdMore` "+" button loads and unloads control array elements at run time
- The Calculator sample uses control arrays (`cmdDigit`, `cmdOperator`) instead of attaching handlers in code

---

**Version:** 0.3.7
**Date:** 2026-09-29

## IDE

- Find as you type: while you type the text to find (or change Match case, Whole word or Regular expressions), the code window highlights the first match from the cursor, wrapping around the file; the match grows as you type, nothing stays highlighted when there's no match, and an unfinished regular expression doesn't move the selection

---

**Version:** 0.3.6
**Date:** 2026-09-29

## IDE

- Edit > Go to Line (Ctrl+L / ⌘L): jump to a line of the current code window; the current line is suggested, and a line in the folded designer region unfolds it
- Edit > Find (Ctrl+F / ⌘F), Find Next (F3), Find Previous (Shift+F3) and Replace (Ctrl+H, or ⌥⌘F on macOS) in the code window: a non-modal Find/Replace window with Find Next, Find Previous, Replace and Replace All; searches wrap around the file; the selected text is the default text to find; with a form designer active, its form's code is searched
- Find and Replace options: Match case, Find whole word only, and Use regular expressions (Python `re`: escape sequences such as `\n` and `\t`, matches across lines, `^`/`$` on every line, groups in the find text such as `(\w+) \1` and in the replace text such as `\1`, `\g<1>`, `\g<name>`)
- Replace All is one undo step and reports how many occurrences it replaced; matches in a form's designer region are found (unfolding it) but never replaced
- A form selected in the Project Explorer shows all its properties and controls in the Properties panel, editable, without opening its designer (also for a form's code window when the Project panel is closed)
- `TabIndex` is renumbered automatically, like VB: new and pasted controls go to the end of the tab order, deleting controls closes the gap, and giving a control a `TabIndex` moves it to that place while the others make room (one undo step)
- Fix: a form can no longer be renamed to the name of another form in the project

---

**Version:** 0.3.5
**Date:** 2026-09-29

## Programming model (the `vp6` library)

- Ctrl+C in the terminal that started a VP6 program (`./Project.vp6p`, `python Form1.py`, `vp6-run`) closes its forms like their close buttons would: an open `MsgBox` or modal form closes first, each `Form_Unload` runs and can cancel (a repeated Ctrl+C while it asks is ignored), and the program ends when the last form is gone
- Ctrl+C in a console program (e.g. at `input()`) ends it quietly with exit code 130 instead of a `KeyboardInterrupt` traceback

## IDE

- The IDE's Ctrl+C handling now shares its implementation with programs (`vp6.app.InterruptHandler`)

---

**Version:** 0.3.4
**Date:** 2026-09-29

## IDE

- Outline window, hidden by default (View > Outline Window): the structure of the file selected in the Project panel, or of the active code or designer window when the Project panel is closed. It lists constants and variables at file scope, classes with their members (methods, attributes, nested classes), functions, and `*global code*` for top-level code; the designer-generated code isn't expanded
- Outline items have icons for their type: constant, variable, class, function, method, attribute, top-level code
- Outline sort buttons: file order, name or type; clicking the active one switches between ascending and descending
- Opened from the menu, the Outline window is placed under the Properties panel
- Clicking an Outline item opens the code window at that line (unfolding the designer region if needed)
- The Outline follows edits as you type, and keeps the last outline while the code has a syntax error

---

**Version:** 0.3.3
**Date:** 2026-09-29

## IDE

- Panels at the bottom edge (the bottom dock area) are always tabs: one tab per panel with its title, one panel body shown. This holds when panels are dragged there, placed side by side, shown, hidden, or restored from a saved layout. The left and right edges keep their panels stacked.

---

**Version:** 0.3.2
**Date:** 2026-09-29

## IDE

- Output window, hidden by default (View > Output Window, tabbed with the Immediate window): shows everything the IDE process writes to stdout and stderr, including libraries such as Qt, captured at the file-descriptor level; output still appears in the terminal too, and output from startup is included
- Output window context menu: Select All, Copy and Clear
- The Immediate and Output windows keep following new output only while scrolled to the end, so earlier output can be read while more arrives
- `VP6_NO_OUTPUT_CAPTURE` environment variable turns the capture off

---

**Version:** 0.3.1
**Date:** 2026-09-29

## IDE

- Ctrl+C in the terminal that started VP6 quits it like File > Exit / Quit VP6: unsaved changes are offered for saving (Cancel keeps VP6 open), and an open dialog such as New Project is closed first
- `VP6_SETTINGS_DIR` environment variable: keep the IDE's settings in an INI file in that folder

---

**Version:** 0.3.0
**Date:** 2026-09-29

## IDE

- Modules have a (Name) property in the Properties panel; renaming a module renames its file, its project entry and the `import`s of it in the other project files
- Forms whose designer isn't open show their (Name) in the Properties panel and can be renamed there
- With the Project panel open, the Properties panel shows what's selected in it (the project, a form, a module) and nothing when a folder or nothing is selected
- With the Project panel closed, the Properties panel shows the form or module of the active designer or code window
- Renaming a form (in the designer or the Properties panel) also renames references to it in the other project files, e.g. Module1's `from Form1 import Form1` and `run(Form1)`

## Fixes

- A renamed Form1 no longer breaks new Standard EXE projects, whose Module1 imports and runs Form1

---

**Version:** 0.2.1
**Date:** 2026-09-29

## Documentation and tooling

- `tools/apidocs.py` generates the property, event and constant tables in `docs/api.md` from the code (`python tools/apidocs.py`; `--check` reports stale docs), so the API reference can't drift
- Documentation test (`tests/test_docs.py`): fails when a source file, test file or public API name isn't documented, the generated tables are out of date, or a link in the Markdown files is broken

## IDE

- Every property now has a description, shown in the Properties window's description pane and in the API reference

---

**Version:** 0.2.0
**Date:** 2026-09-29

## Controls

- `ZIndex` property on every control visible at run time (all but Timer): the higher value is drawn on top where controls overlap in the same container; equal values keep creation order
- `ZIndex` can be changed while the program runs, with immediate effect
- `ZOrder(0)` / `ZOrder(1)` bring to front / send to back by setting `ZIndex`

## IDE

- `ZIndex` is editable in the Properties window and saved in the form file
- Format > Order > Bring to Front / Send to Back set `ZIndex`
- Clicking in the designer selects the control that is visibly on top

## Kitchen Sink

- Z-order demo: two overlapping labels, a Swap Z-order button, and click-to-front with `ZOrder(0)`

---

**Version:** 0.1.0
**Date:** 2026-09-29

## Programming model (the `vp6` library)

- VB6-style GUI programming in Python: `from vp6 import *`
- Usable without the IDE; every form runs on its own with `python Form1.py`
- Forms are `Form` subclasses; controls are created in `InitializeComponent` (generated by the designer) or in code at run time
- Assigning a control to a form attribute names it (`self.Command1 = ...`)
- Event handlers are methods named `Object_Event` (`Command1_Click`, `Form_Load`); they're looked up when the event fires, so they can be attached at run time
- Handlers may declare fewer parameters than VB passes
- VB `ByRef` arguments emulated with return values:
  - `KeyPress` returning `0` swallows the key; another code replaces it
  - `Form_KeyDown`/`KeyUp` with `KeyPreview` returning `0` cancel the key
  - `Form_Unload` returning `True` cancels closing
- VB-style run-time error box (End / Continue) with the traceback sent to stderr
- Misspelled properties raise `AttributeError` (VB error 438) instead of silently creating attributes
- Pixel units; a form's `Width`/`Height` are its client area
- `Sub Main` programs: a `Main()` function in a module as the startup object
- Console programs using `print()` / `input()`

## Forms

- Properties:
  - window: `Caption`, `Width`, `Height`, `Left`, `Top`, `StartUpPosition`, `BorderStyle` (6 styles, including tool windows), `WindowState`, `ControlBox`, `MinButton`, `MaxButton`;
  - behavior and appearance: `KeyPreview`, `BackColor`, `ForeColor`, font properties, `Enabled`, `Tag`, `ColorScheme`
- Run-time members: `Me`, `Name`, `Controls`, `ScaleWidth`, `ScaleHeight`, `Visible`
- Methods: `Show`, `Show(vpModal, OwnerForm)`, `Hide`, `Load`, `Unload`, `Move`, `Refresh`, `SetFocus`, `Form.Run()`
- Events: `Initialize`, `Load`, `Unload`, `Activate`, `Deactivate`, `Resize`, `Click`, `DblClick`, `MouseDown`, `MouseMove`, `MouseUp`, `KeyDown`, `KeyPress`, `KeyUp`
- Default button (Enter) and Cancel button (Esc)
- Tab order from `TabIndex`
- Modal forms
- The `Forms` collection, and `Load` / `Unload` / `run` functions

## Controls

- 12 intrinsic controls:
  - **PictureBox:** container; `Picture`, `Stretch`, `AutoSize`, `BorderStyle`, `Cls`
  - **Label:** `Alignment`, `AutoSize`, `WordWrap`, `BorderStyle`, `&` mnemonics
  - **TextBox:** `MultiLine`, `ScrollBars`, `PasswordChar`, `MaxLength`, `Locked`, `Alignment`, `SelStart` / `SelLength` / `SelText`
  - **Frame:** container; option buttons in it form their own group
  - **CommandButton:** `Default`, `Cancel`, `Value = True` clicks it
  - **CheckBox:** `Value` unchecked, checked or grayed
  - **OptionButton:** mutually exclusive per container
  - **ComboBox:** dropdown combo or dropdown list, `List`, `Sorted`, `ListIndex`, `AddItem`, `RemoveItem`, `Clear`
  - **ListBox:** `List`, `Sorted`, `MultiSelect`, `ListIndex`, `Text`, `Selected()`, `AddItem`, `RemoveItem`, `Clear`, `ListCount`
  - **HScrollBar / VScrollBar:** `Min`, `Max`, `Value`, `SmallChange`, `LargeChange`, `Change` and `Scroll` events
  - **Timer:** `Interval`, `Enabled`, `Timer` event; invisible at run time
- Common properties: `Left`, `Top`, `Width`, `Height`, `Enabled`, `Visible`, `TabIndex`, `ToolTipText`, `Tag`, `BackColor`, `ForeColor`, `FontName`, `FontSize`, `FontBold`, `FontItalic`, `FontUnderline`
- Common methods: `SetFocus`, `Move`, `Refresh`, `ZOrder`
- Events: `Click`, `DblClick`, `Change`, `Scroll`, `Timer`, `GotFocus`, `LostFocus`, `MouseDown`, `MouseMove`, `MouseUp` (with button, shift and coordinates), `KeyDown`, `KeyUp` (VB key codes), `KeyPress`
- Nested containers (controls in Frames and PictureBoxes)

## Functions, objects and constants

- Dialogs:
  - `MsgBox` with VB button sets, icons, default buttons and results;
  - `InputBox`;
  - both follow the color scheme of the form they appear over.
- Program control: `DoEvents`, `End`, `Beep`
- Global objects: `App` (`Title`, `Path`, `EXEName`), `Screen` (`Width`, `Height`, `ActiveForm`), `Clipboard` (`GetText`, `SetText`, `Clear`), `Debug.Print`
- Colors: VB-style BGR integers, `RGB()`, `QBColor()`, color constants, `"#RRGGBB"` strings accepted
- VB constants with a `vp` prefix: MsgBox, key codes, mouse, shift, alignment, border styles, window states, start-up positions, strings

## Light and dark color schemes

- Per-form `ColorScheme`: Project Default, System, Light, Dark, IDE
- Per-project color scheme inherited by forms (System, Light, Dark, Follow the IDE)
- System forms follow the OS appearance live
- Light and Dark forms are forced with Fusion and a full palette, including their controls and message boxes
- The scheme can be changed while the program runs
- The IDE's current appearance is passed to programs started from it

## Projects and files

- **Form files** are plain Python: a designer-owned region inside the class, read with `ast` (never executed) and regenerated on changes; user code outside it is untouched
- **Project files (`.vp6p`)** are executable Python launcher scripts:
  - a shell/Python hash-bang; the interpreter can be chosen with `VP6_PYTHON`;
  - `chmod +x` on save;
  - a clear message when VP6 is missing;
  - project data in an IDE-maintained `PROJECT` region; user code kept.
- **Running outside the IDE:** `./Project.vp6p`, `python3 Project.vp6p`, the `vp6-run` command, `python -m vp6.runner`
- **New project templates:**
  - Standard EXE (Sub Main shows Form1);
  - Console Application (Sub Main with `print`/`input`);
  - Kitchen Sink (a demo of every control and feature).
- Every new project gets `Form1` and `Module1` (with `Main()` and an `if __name__` block)
- Project properties: name, type, startup object, color scheme

## IDE

### Main window

- VB6-like MDI layout:
  - Toolbox, Project Explorer, Properties window and Immediate window as dock panels;
  - MDI or tabbed documents;
  - window cascade and tile.
- New Project dialog with New / Existing / Recent tabs; recent projects menu
- Standard toolbar with a light/dark switch; View > Toolbars and View > Reset Window Layout
- The title bar shows `[design]` / `[run]`
- Window layout and settings remembered between sessions
- Add Form, Add Module, Add File, Remove File, Project Properties
- Prompt to save changes when closing

### Form designer

- Real runtime controls in design mode: what you see is what runs
- Drawing controls from the Toolbox; double-click a tool to add a control in the middle
- Selection, multi-selection, rubber band, Ctrl+drag selection inside containers
- Moving and resizing with 8-pixel grid snapping (Alt to skip), 8 resize handles, form resize handles
- Keyboard: arrows move (Ctrl for 1 px), Shift+arrows resize, Esc selects the parent, Delete removes
- Cut, copy and paste (with renaming), delete (with children), undo and redo
- Format menu: align (lefts, centers, rights, tops, middles, bottoms, grid), make same size, center in form, bring to front, send to back
- Right-click context menu
- Double-click a control to write its default event handler
- Renaming a control also renames its handlers and `self.X` references in the code
- Window frame painted to match the OS (macOS, Windows 11, GNOME) or classic VB6, reflecting `BorderStyle`, `ControlBox`, `MinButton` and `MaxButton`
- Optional grid dots
- The form shows its own color scheme, independent of the IDE
- The workspace fills the window when resized, maximized or restored

### Code window

- Object and Procedure dropdowns that jump to or create event handlers with VB's parameters
- Python syntax highlighting
- Line numbers and current-line highlight
- Auto-indent, Tab/Shift+Tab indent, smart backspace, Ctrl+/ comment toggle
- Completion for `self.` and `self.Control.` members, VP6 names, keywords and words in the file
- The designer region is folded and protected from edits
- Undo in the code window can also undo designer changes

### Properties window

- Object selector, alphabetical property grid, description pane
- Editors by type: text, number, true/false, lists of values, colors (Default / Choose… / Palette), item lists, fonts, files
- Editing several selected controls at once
- Selecting the project in the Project Explorer shows and edits the project's properties

### Project Explorer

- Forms and modules tree with the startup object in bold
- View Code / View Object, a context menu, set start-up form
- Follows the active window

### Running programs

- F5 or ⌘/Ctrl+Enter to start, End to stop, Shift+F5 to restart
- Programs run in a separate process; everything is saved first
- The Immediate window shows output and `Debug.Print`, with errors in red
- Input line for console programs
- Double-click a traceback line to jump to the code
- Clear command in the Immediate window's context menu

### Themes and appearance

- The whole IDE follows the OS light/dark appearance, or is forced light or dark by the chosen theme
- Built-in Light (VB6-like) and Dark editor themes
- Every editor color and syntax style is customizable (color, bold, italic), with a live preview
- Custom themes; built-in themes can be reset
- Choice of theme for light and for dark OS appearance
- Code font and size
- Icons drawn in code with light and dark variants

## Quality and documentation

- Headless test suite (pytest, 136 tests) covering the runtime, file formats, designer, IDE, themes and the Kitchen Sink
- Tests are isolated from the user's real IDE settings
- The Kitchen Sink coverage tests fail when a new control or API name isn't demonstrated
- Documentation in `docs/`: architecture, source reference, API reference, development guide
- Samples: Calculator (GUI) and GuessNumber (console)
