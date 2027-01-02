# Writing style

These rules say how the documentation is written, sentence by sentence. Where pages live and what
each type of page holds is in [Documentation standards](documentation.md). The rules under
**Every page** apply to all the documentation. The sections after it add rules for the
documentation of the people who write code with the project, for the people who use a site, and
for the people who run one. The sections above **Project additions** are shared unchanged with our
other repositories. A repository changes a default, or adds to it, in **Project additions** only.

## Every page

### Lead text

The lead is the text under a page's title, before its first heading. It is one or two sentences
long. It states the page's main point, the thing a reader should take away if they read nothing
else, and it is written to draw them in. A lead never contains a link, never says what the page
covers or what it leaves out, and never tells the reader where else to look. Anything longer
belongs in the opening paragraph. What a tutorial part builds, what a how-to task does and what a
reference page lists go in the opening paragraph, and the lead states the point of the page
instead.

### Opening paragraph

Most pages follow the lead with an opening paragraph, before the first heading, that introduces
the reader to the page: why its subject matters and the problem it answers. A page goes straight
from its lead to a heading only when its sections are parallel parts with nothing to introduce
them, such as a set of separate services. Where the first section already does the work of an
opening paragraph, drop its heading rather than writing a new paragraph above it.

### Headings

- A heading has four words or fewer, and five at most. Short headings read better and leave the
  explaining to the paragraph beneath them: "Configuration first", not "Built from
  configuration so that one person can run a site".
- A heading can be a question, with its question mark: "Who is it for?".
- A subheading is only used for a subtopic that runs to several paragraphs. Never put one
  heading over each paragraph.
- A heading is never followed directly by a subheading. Every section opens with at least one
  paragraph of its own.

### Links

- Link only where a reader is likely to want to follow, and never force a link in.
- Put a link inside a sentence that says something in its own right. Never write a sentence
  whose only job is to point elsewhere, such as "Data model describes it in full", "See
  Publishing" or "as Publishing explains". Readers can see the other pages in the menu, so a
  page has no list of related pages at its end.
- The link text fits the sentence it sits in. It doesn't have to be the title of the page it
  points to, and a sentence built around a page title reads awkwardly. Write "The package is
  built on [long-established open-source tools](../explanation/technology.md)", not
  "[Technology and maintenance](../explanation/technology.md) covers this in more detail".

### Claims

- Every statement about what the project does is checked against the code.
- Never claim more than the code guarantees. An identifier the code is free to change, for
  example, is never described as permanent.
- Anything that isn't built yet is written as a full sentence in the future tense, followed by
  the label `*[planned]*` before the full stop: "An export will write the catalogue as RIS
  *[planned]*." The label is always written the same way, so that every planned item can be
  found with one search and updated when it ships. Don't also say "planned" in the sentence, and
  never put the label in front of a sentence fragment.

### Notes and warnings

- A note or warning is a `{admonition}` with a title that says what it is about, such as "The
  base models can't be saved", never a bare "Note". Use `:class: warning` for something that
  breaks or loses data, and `:class: note` for something that surprises.
- Use them sparingly, for what a reader would otherwise get wrong. Two or three on a long page
  is plenty. Everything else belongs in the text.

### Words and layout

- Plain, direct words. No semicolons, and no jargon the reader would have to look up.
- Never call a task easy. Leave out "easily", "simply", "just", "merely" and "straightforward".
  A reader who finds it hard is made to feel slow.
- Write every sentence fresh. Never copy text from older projects or older versions of these
  pages.

## Developer documentation

The documentation for the people who write code with the project reads like a good manual: a
colleague showing you how the thing works, with the code in front of you.

- **Show, then explain.** A section opens with what the reader will write, or a sentence that
  leads straight into it, and explains the code beneath it. Readers come for the example and stay
  for the reasons.
- **Every example is the running example.** Code comes from the example project and uses its
  names, never `MyModel` or `foo`. A reader should be able to find any block's file in the
  example.
- **Say what a page builds on**, in its first lines and in a sentence that links to it: "This guide
  builds on the models guide, and adds a second shelf to its library…".
- **Every code block declares its imports**, so a reader can copy it as it stands. Prose never
  names the module a block imports from.
- **Quote what the reader will see.** Where code produces output, such as a value on a page or a
  command's reply, show it in a block of its own, and make sure the example's test checks it.
- **Template examples use the components the project and its dependencies already provide**,
  never hand-written markup, so a reader's pages stay consistent with everything else built on
  them.
- **Guide titles are nouns, how-to titles are tasks.** "Fields" and "Deployment" for guides.
  "Restore the database from a backup" for a how-to guide, starting with its verb and without
  "How to", because the sidebar groups them under the caption "How to". A link to a page uses the
  same words as its title, or words that fit the sentence.
- **A reference entry never restates a docstring.** It gives the facts a reader needs to choose
  and use the option, an example, and a link to the generated API entry for the rest. The link
  is a `{py:class}`, `{py:meth}` or `{py:func}` role on the entry's name or signature, such as
  `### {py:meth}`Shelf.add``, and never a sentence of its own.
- **A reference page may go straight from its lead to its first heading** when its sections are
  parallel entries with nothing to introduce them.
- **A run of short paragraphs can each open with a bold phrase** that names its point, such as
  the reasons for a design or the cases a rule covers. They read as a list with room for
  context, so each can be one or two sentences.

## User documentation

The documentation for the people who use a site is written for someone with a job to do. They
aren't interested in how the site is built or what is on each screen. They want to get their work
done and to understand what happens to it.

- **Talk to the user about their work.** Every sentence, from the lead on, is about what you want
  to do, what you do and what you will see. Write "Once you've signed in, Home shows your projects
  and anything waiting for you", never "The first page of the site shows a visitor what it
  holds". A sentence whose subject is the site, a screen or a feature is usually written for a
  developer. Turn it round so its subject is the reader.
- **Every page answers a question a user actually asks.** Before writing a page, name that
  question: "How do I let a colleague edit my project?", "Why can't I delete this?". A page that
  only lists what a screen contains, or describes each part of a page in turn, answers no one's
  question and is not written. What a user needs to know about a screen goes into the guide or
  tutorial at the moment they need it.
- **Tutorials come first.** Each takes a newcomer through one real job from start to finish.
- **Guides are named after what the user works on**, such as "Projects" or "Contributors", and
  teach every task in it with the reasons a user needs.
- **Reference holds only facts a user looks up**, such as the roles, the access levels or the
  columns an import file takes. Never an inventory of screens.
- **Steps are numbered**, one action to a step, and name each button, tab and field in bold, in the
  site's own words: "Select **Add contributor**".
- **After a step, say where the reader lands**: "You're taken to the project's page, with the
  message **Project created**", never "The page opens with…".
- **Quote the site's words exactly, in bold.** Buttons, fields, headings, messages and notices
  are copied from the English text in the code and set in bold, never in quotation marks, so the
  reader can match them on screen. A message with a placeholder is given filled in. Keep the
  site's spelling even where the prose spells a word differently.
- **Bold only what the reader selects or reads on screen in that step.** Role names, access levels
  used as ideas, and vocabulary values in running text stay plain.
- **Write a refusal as what you can't do**: "You can't delete a project while…", never "The site
  refuses…".
- **Say what the reader can rely on, not what produced it**: "Its **ID** never changes", not "is
  given by the site and never changes".
- **When another guide holds the steps, link the action**: "You delete a project the same way as
  any other record", with the link on "delete a project", never "The steps are in the guide to…".
- **A summary never claims more than the page it sums up.** An index entry or the end of a
  tutorial promises only what the page delivers.
- **Say who sees an action when not everyone does**, in one sentence beside it: "Only the
  project's managers see **Delete**".
- **Code appears only on API pages.** Those blocks are short scripts written inline, each with
  its imports, and every address, field and status code in them is checked against the code.

## Administrator documentation

The documentation for the people who run a site is read by someone with the administration
interface open in another window and a job to do: give a colleague a role, merge two accounts,
find out why the site will not start. It reads like a colleague who has run the site before,
telling you where to click and what will happen.

- **Speak to the administrator, from the first sentence to the last.** Every sentence is about
  what you want to do, what you do and what you will see, in "you" and "your site": "You give
  each person who helps run your site a role", never "A role gives a person one job". A sentence
  whose subject is the site, a screen or a feature is usually written for a developer. Turn it
  round so its subject is the reader. A sentence about someone else, such as a visitor, stays
  about them.
- **Every page answers a question an administrator actually asks.** Before writing a page, name
  that question: "How do I close signup?", "Why can't this manager merge that account?". A page
  that only walks through a screen's columns, filters and fields answers no one's question and is
  not written. What you need to know about a screen goes into the guide at the moment you need
  it.
- **Reference holds only facts an administrator looks up**, such as the permissions of each role,
  what an audit log entry means or what a configuration check reports. Never an inventory of
  screens.
- **Name what is on the screen, exactly.** A section, screen, field, button, filter, column or
  action is written in bold, in the words and the case the screen uses. A way through the screens
  is written as a sentence, "Open **Accounts**, then **Users**", never with arrows.
- **Call it the administration interface.** Not "the admin", "the Django admin" or "the back
  end". The site's own pages are "the site's pages", and a page of the site is named by its
  heading.
- **Say who can do it.** A guide says near its start which role, or the superuser, does what it
  describes, and a section that needs a different role says so in its first lines.
- **Quote what the site says.** A message, a page heading or a refusal is quoted in double
  quotes, word for word, with the running example's names filled in.
- **Use the running example.** Examples take their people, organisations and addresses from the
  running example. A form filled in for an example is shown as a `text` block of field names and
  values.
- **A setting belongs to the developers.** An administrator page names a setting, says that
  whoever deploys the site changes it, and links to its entry in the developers' settings
  reference. It never describes a setting's type, default and values itself. A command is given
  as the developers' pages give it.
- **A page described in the user guide is not described again.** When the user guide already
  covers a page of the site, the administrator's guide links to it and covers what to decide and
  what each choice does.
- **Troubleshooting entries are headed by the symptom, briefly.** The heading is the symptom in
  four or five words, quoting the start of the message or the check's id when there is one. The
  cause in one sentence follows, then the fix.

A review of administrator pages checks each page against these rules, and against **Every page**
above, one by one.

## Project additions

<!-- Rules that apply to this repository only, such as the running example's names, an About
section, or how cards are laid out. Leave empty when there are none. -->

---

**Version**: 1.0.0
