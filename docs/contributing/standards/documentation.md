# Documentation standards

These rules cover the documentation a person reads to use what this repository makes: the pages
under `docs/` and the quickstart in the README. `CONSTITUTION.md` makes them binding. Docstrings,
component annotations and comments are covered by
[`code-documentation.md`](code-documentation.md), and how the pages are written, sentence by
sentence, by [`writing-style.md`](writing-style.md). The sections above **Project additions** are
shared unchanged with our other repositories. They set the defaults. A repository changes a
default, or adds to it, in **Project additions** only.

The layout follows the documentation developers most often name as the best they have used, such
as Django's, FastAPI's and Vue's. Most of the reading happens in guides that explain a subject and
show how to use it, with code throughout. A tutorial gets a newcomer started, a few how-to guides
cover specialised tasks, and the reference lists every option with an example.

## 1. What these rules cover

They cover documentation written for the people who use the repository's work:

- for a package, the developer who installs it in their own project,
- for an application, the person who uses the site.

Material written for the people who maintain the repository is covered by section 11 only:

- the changelog,
- decision records in `docs/adr/`,
- the roadmap,
- specifications in `specs/`,
- contributor guides and standards pages in `docs/contributing/`,
- files that configure tools.

A user page may link to any of these. A guide, for example, can point to the decision record
behind a design.

## 2. The page types

| Type | The reader | Holds |
|---|---|---|
| Tutorial | Is new, and learning by doing | One path from nothing to a working result |
| Guide | Is learning a subject, or coming back to it while working | One subject from end to end: what it is, why it works that way, how to use it and what to watch for |
| How-to guide | Has a specialised job to do | One task the guides don't cover |
| Reference | Is working, and needs a fact | Every option of one thing, each with an example |
| Explanation | Is weighing up the design | A subject no guide owns, such as the reasoning shared by every reader |

**Guides are the main body.** A subject a reader works with gets a guide, and its reasoning goes
in the guide, next to the code it explains, rather than on a page of its own. Explanation pages
are kept for what no guide owns: the explanation every reader shares, and the case for adopting
the project.

**Each thing is taught once.** The tutorial teaches the first steps, the guide for a subject holds
everything else about it, and the reference lists the options. A how-to guide never repeats the
tutorial or a guide. It links to them. A second page that teaches the same thing is a defect.

## 3. Where pages live

```text
docs/
├── index.md
├── tutorial/
├── guides/
├── how-to/
├── reference/
├── explanation/
├── example/
├── contributing/
└── adr/
```

- **`index.md`** says in one paragraph what the package is for, then lists the pages under one
  heading for each type, in the order Tutorial, Guides, How to, Reference, Explanation, each
  with a sentence saying what that part holds. Its contents use one toctree for each type,
  captioned with the type, in the same order, so the sidebar shows each caption over its pages.
  The maintainers' material from section 1 follows under headings of its own.
- **A directory is created when its first page arrives.** None is set up in advance, and none is
  left empty.
- **No topic folders.** Each type's pages sit directly in its directory, in reading order in the
  toctree. A section with too many guides to scan is a sign that some of them are one subject.
- **A file is named after its title**, in lowercase words joined by hyphens:
  `guides/settings.md`, `how-to/back-up-the-database.md`, `reference/settings.md`.
- **`example/`** holds the running example the pages build, as section 9 describes.
- **The changelog is linked, never copied.** The index links to `CHANGELOG.md` in the repository,
  and the site never includes it. Its links are written for the repository, and a copy drifts.

**A small package needs no `docs/` directory.** When setting the package up takes no more than
two short examples, the quickstart in the README is its tutorial and the README is its
documentation. A package that needs more than that has a `docs/` directory laid out as above,
and the README's quickstart links to the tutorial there.

**An application's user guide is organised by the application's own sections**, not by type,
because a person looks for help under the name of the screen they are on. Where the guide lives
and how its contents are ordered is set out in **Project additions**.

### Documentation for more than one reader

A repository whose readers do different jobs, such as the developers who build on it, the staff
who run a site built with it and the people who use that site, splits `docs/` by reader first.
Each reader's section is a complete set of documentation of its own, laid out as above, that
happens to sit inside the wider site. It declares its readers in **Project additions** with a
table headed **Readers**:

```markdown
### Readers

| Reader | Lives in | Does | Organised by |
|---|---|---|---|
| Developer | `developers/` | Builds a project with the package from Python | type |
| Site user | `users/` | Uses the pages the package adds to a site | type |
```

- **Readers are told apart by what they do, not by what they are allowed to do.** A role gets a
  section of its own only when its tasks differ. A role that only sees one more button gets a
  sentence in the guide for that task, such as "Only managers see **Merge**".
- **A reader's section leaves out a type it has no pages for.**
- **Explanation that every reader needs is written once**, in `docs/explanation/`.
- **The top `index.md`** says in one paragraph what the repository is for, then gives one entry
  for each reader, in the order of the table, saying who it is for and linking to that reader's
  section.
- **A page belongs to the reader who writes what it shows.** Reference for what one reader
  writes lives in that reader's section, and other sections link to it.

## 4. Tutorials

A tutorial takes someone new from nothing to a working result, by building the running example.

- **Numbered parts.** A tutorial is a `tutorial/` directory with an `index.md` and one page for
  each part. Each part's title starts with its number, so the order shows in the sidebar:
  "1. Install the package".
- **Each part's opening paragraph says what it builds**, and the part ends with something the
  reader can see: a page that loads, a command's output, a test that passes.
- **One path.** No options, no alternatives and no "you could also". Choices belong in guides.
- **The code is complete** and comes from the running example, so each block can be copied as it
  stands, with its imports. A name the reader must change is called out the first time it
  appears.
- **It teaches each step once.** Where a step has more to it, a sentence links to the guide that
  holds the rest.
- **Screenshots belong here,** and only here, so the reader can check they got it right.

A tutorial is followed from start to finish, in a new project, before a release that changes
anything it relies on.

## 5. Guides

A guide covers one subject the reader works with, from end to end.

- **Title**: the subject, as a noun: "Models", "Settings", "Deployment".
- **It builds the running example.** Each guide adds to the same example the tutorial built, so
  what a reader learns on one page carries over to the next. A guide that builds on another says
  so in its first lines, with a link.
- **Code early and often.** The first code comes within about a hundred words, then about every
  hundred to a hundred and fifty. A section that is all prose is a sign it belongs in an
  explanation, or that its example is missing.
- **It explains as it goes.** Why the design is the way it is, and where its limits are, sit
  beside the code they concern. A decision with a record in `docs/adr/` links to it.
- **Caveats stand out.** What will surprise a reader goes in a note or warning with a title that
  says what it is about, as [`writing-style.md`](writing-style.md) describes.
- **It is one subject.** A guide that runs well past two thousand words is usually two subjects.

## 6. How-to guides

A how-to guide takes someone who already knows the subject through one specialised task that no
guide covers: restoring from a backup, running behind a proxy, moving files to another store.

- **Title**: the task, starting with its verb, without "How to": "Back up the database",
  "Restore the database from a backup".
- **Opening**: the opening says what the task achieves and when someone would do it, and what it
  builds on, with a link to the guide. The lead states the point of the page, as
  [`writing-style.md`](writing-style.md) describes.
- **Steps**: numbered, one action to a step. A guide with variants of the task, such as changing
  a schedule and running a backup at once, gives each variant a heading and its own steps.
- **It uses the running example**, so the reader recognises the files it changes.
- **The result**: a closing section headed `## The result` says what the reader sees once the
  task is done, and anything that changed elsewhere.

**Troubleshooting is a set of how-to guides.** Each entry is titled "Fix …" followed by the
symptom the reader sees, gives the cause in one sentence, then the fix.

## 7. Reference

A reference page lists every option of one thing a reader writes or calls: a model, a field type,
the settings, the management commands, a configuration class, a template tag or component.

- **It is built like the thing it describes**: one page for each model, module or screen, its
  entries in the order the code defines them or in alphabetical order.
- **Every entry gives the same facts in the same order**: the name, its type or signature, its
  default, what it does and what it accepts.
- **An entry is a heading and bold-labelled bullets.** The heading names the entry. The bullets
  give the facts in this order, leaving out one that does not apply, and the entry ends with its
  example:

  ```markdown
  ### {py:meth}`~catalogue.services.Shelf.add`

  - **Signature**: `add(book, *, position=None)`
  - **Default**: `position` is `None`.
  - **What it does**: Puts the book on the shelf, last unless a position is given.
  - **Accepts**: A `Book`.
  - **Returns**: The new `Placement`.
  - **Raises**: `ShelfFull` when the shelf already holds its maximum.
  ```

  The heading carries the `{py:class}`, `{py:meth}`, `{py:func}` or `{py:attr}` role when the entry
  has a generated API page, and plain code when it has none. That role is the entry's only link to
  the generated API, so no "See …" sentence follows it.
- **The labels fit the kind of entry.** A setting has **Type**, **Default**, **What it does** and
  **Accepts**. A model field type adds **Stores** and **Form field** after **Accepts**. A class
  or method has **Signature**, and adds **Returns** and **Raises** where they apply. A template
  tag gives its form, simple tag or filter, in **Signature**.
- **The fields a model declares stay in one table** for the model, with the columns Field, Type,
  Default and What it holds, because they are many small entries. One example follows the table
  for the whole group.
- **Every entry has an example**, short enough to copy. A page with many small entries, such as
  the settings, may give one example for each group of entries.
- **A reference page has no size limit.** A page that lists every setting or every component stays
  one page, because a reader searches it, and the headings and the sidebar take the reader to an
  entry. Guides keep to their length. A reference page never splits to shorten itself.
- **Caveats are titled notes**, as in a guide.
- **It is complete.** Every public setting, field, command and option has an entry. One that is
  missing is a defect.
- **It teaches nothing.** No steps and no argument. Where the reader needs to know how to use
  something, a sentence links to the guide.

**The Python API is generated from docstrings** wherever the repository builds its
documentation, and [`code-documentation.md`](code-documentation.md) makes those docstrings
complete. A docstring is never restated by hand. A reference page links a class or function to
its generated entry with a `{py:class}`, `{py:meth}` or `{py:func}` role, and writes out only what
no single docstring holds, such as error codes gathered from several methods. A repository
without a documentation build writes reference pages only for what a user sets or calls from
outside Python.

**An application's reference is a screen guide**: one page for each screen, titled with the
screen's own heading. It says what the screen is for and how to reach it, then has one section
for each part of the screen, saying what the part shows and what it shows when empty. It closes
with what the reader can do from the screen, each action a link to its guide.

## 8. Explanation

An explanation page covers a subject no guide owns, such as reasoning every reader shares.

- **Title**: the subject, not a question.
- **Body**: one idea to a section. Why the design is the way it is, what it was weighed against,
  and where its limits are.
- **Decisions link to their record** in `docs/adr/`.

An explanation never takes the reader through a task and never lists options. When an
explanation turns out to be about something a reader writes, it moves into that subject's guide.

## 9. The running example

A section whose readers write code has one example that every page builds: a small, realistic
project in `example/`. A repository whose demo project already serves as that example may name
it as the running example in **Project additions** instead.

- **Pages include it rather than copy it.** Code a reader would write is taken from the example's
  files with `literalinclude`, using `:start-at:` and `:end-before:` ranges that begin at the
  imports, or the whole file. `:pyobject:` is not used, because it drops the imports. Where no
  contiguous range shows the imports a block needs, split the example file or move the class so
  one does. Short fragments that are not part of the project, such as a shell command, may be
  written inline.
- **Reference pages take their examples from it too.** The example for an entry is a file or a
  module of the example, in a `reference/` package with one module for each reference page, and
  a reference page never pastes Python. A command's output, a shell command and a fragment of
  configuration for something other than Python may stay inline.
- **It is tested.** A test in the repository's suite loads the example with the current code,
  checks that it does what the pages say, and checks every value a page quotes from it. A change
  that breaks an example fails the suite, not a reader.
- **"Tested" means at least two things.** Every value a page quotes from the example, such as a
  command's output, a column of a listing, a setting's value or a name in a table, has a test that
  fails when the value changes. And every file a page includes is loaded by a test, so a file that
  stops importing fails the suite. The tests have one module for each part of the section: its
  guides, its how-to guides and its reference.
- **It grows with the pages.** A page that needs more of the example adds it there. A change that
  would make an earlier page's prose wrong updates that page too.
- **Its folder holds a README** saying what it is and that the pages include it.

## 10. Every page

- **It reads on its own.** A reader arrives from search or from a link, so the opening says what
  the page is about and what it builds on.
- **It speaks to the reader as "you".**
- **It links rather than repeats.** An option is described once, on its reference page, and a
  subject once, in its guide. The README links to the documentation for anything past its
  quickstart.
- **It describes the current release.** What changed, and when, is in the changelog. A page has
  no "new in" notes and no record of how it used to work.
- **Every claim is checked against the code.** A claim the code doesn't support is left out.
- **A moved page moves.** Removing or renaming a page leaves no redirect behind. Every link to it
  inside the documentation is pointed at its new home in the same change.

## 11. Contributing

`docs/contributing/` holds the maintainers' material. Its `index.md` opens with the code of
conduct and where to report a problem with someone's conduct. Its pages, in order:

1. **Set up a development environment**: what to install, cloning the repository, installing its
   dependencies and hooks, and running its demo or example project where it has one.
2. **Run the tests and checks**: the test suite, the linters and hooks, and building the
   documentation, each exactly as CI runs it.
3. **The standards**, under `standards/`.
4. **Decision records**, the roadmap, and anything else for maintainers, such as translating.

The commands on the first two pages come from the repository's own tooling, and each is run
before it is written down.

## 12. Enforcement

- Where the repository builds its documentation, the build treats warnings as errors, so a page
  left out of the contents, a broken cross-reference or a missing include fails it.
- The running example's test runs with the rest of the suite.
- A page outside the layout in section 3, or outside a declared reader's section, is flagged.
- A writing-rules check reads every page a user reads, leaving out `contributing/`, `adr/`, the
  running example and the generated API reference, and fails, naming the file and line, on:
  - a sentence whose only job is to point at a link, and a link in a page's lead,
  - a lead that says what the page covers, such as "This page …",
  - an admonition without a title, a bare note, warning or danger, and more than three notes on
    a page,
  - a heading of more than five words, and a heading followed directly by a subheading,
  - "easily", "simply", "just", "merely", "straightforward" or "easy", and a semicolon, outside
    code,
  - a `literalinclude` with `:pyobject:`, and a Python block written on a page of a section that
    has a running example,
  - a tutorial part whose title doesn't start with its number, and a how-to guide without a
    `## The result` section, troubleshooting entries aside.
- A line the check reports wrongly ends with `<!-- writing-rules: allow -->`, which a reviewer
  accepts as part of the change.
- Everything else is checked in review, including that a subject is taught once, that a block's
  imports are in the range included, that a sentence doesn't name the module a block imports
  from, and that a how-to guide has one action to a step.

## Project additions

<!-- Rules that apply to this repository only, such as a Readers table, where an application's
user guide lives, or how its pages run commands. Leave empty when there are none. -->

---

**Version**: 3.0.0
