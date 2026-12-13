# The LLM look, and how to keep it out

The owner asked for version 4 of the demonstration to lose its "LLM look". An
interface built by a language model tends towards the most common choices in
its training data, so pages made this way come out alike. Anthropic calls this
distributional convergence. This note collects what the current guides name as
the tells, turns them into a checklist that an agent building a Backbar app can
run against its own pages, and records how version 3 fared and what version 4
changed.

## Sources

Read on 7 December 2026.

- Anthropic, [Improving frontend design through Skills](https://claude.com/blog/improving-frontend-design-through-skills)
  (12 November 2025), and the cookbook [Prompting for frontend aesthetics](https://platform.claude.com/cookbook/coding-prompting-for-frontend-aesthetics)
  (October 2025). Both say that, without direction, a model converges on Inter, purple gradients on
  white and timid motion, and that type, colour, motion and backgrounds each need a deliberate choice.
- Anthropic's `frontend-design` skill (version 1.1.1, installed here). It lists five clusters of
  default looks, including a warm cream ground with a serif display and a terracotta accent, and
  the "SaaS card kit". It also warns against all-capital labels, numbered markers on content that is
  not a sequence, and one word of a headline set in a different style.
- Kosta Canatselis, [Spot the slop: a UI designer's guide to fixing AI defaults](https://world.hey.com/kostac/spot-the-slop-a-ui-designer-s-guide-to-fixing-ai-defaults-4c448c9c)
  (23 July 2026). It adds uniform padding and card heights, missing empty and error states, and
  showing every tool at once.
- Alan West, [How to fix the "AI-generated" look in your frontend](https://dev.to/alanwest/how-to-fix-the-ai-generated-look-in-your-frontend-1ahh)
  (DEV, May, no year given). It names default Tailwind indigo, `rounded-2xl shadow-lg`
  cards and the centred hero with three feature cards, and suggests a lint rule to keep them out.

Several community "anti-slop" lists repeat the same points; they are opinion rather than
measurement, but they agree.

## The checklist

Each item is a question an agent answers about its own page. A yes is a tell;
the right-hand column says what to do instead.

| # | Tell | Do this instead |
|---|---|---|
| 1 | The page uses Inter, Roboto, Arial or the system font, or the one face models drift to next (Space Grotesk) | Choose a face for the subject from the vetted list, and use one family decisively or two that differ clearly |
| 2 | The palette is a purple-to-blue gradient, default indigo, or the cream ground with a terracotta accent | Take the colours from the subject's own world, named by role; one dominant colour and one sharp accent |
| 3 | A gradient wash or blur sits behind the page as decoration | A plain ground; any texture must carry information |
| 4 | Every group is the same rounded card with the same soft grey shadow | Vary the treatment by importance: the main list on a layer, secondary facts on the page, one sentence where a list would hold one item |
| 5 | Symbols sit in tinted circles or squares, one per row or per card | A symbol only where it identifies something, at the text's weight, with no tile; lead a row with its content (a date, a code, a picture) |
| 6 | The logo is a generic symbol in a rounded square | A mark from the subject, such as the club's burgee |
| 7 | Labels are tracked capitals; eyebrows sit above every heading | Sentence case; a label only where it tells the reader something |
| 8 | Small data is set in a monospaced face as decoration | Tabular figures; monospace only for codes a person must read character by character |
| 9 | Spacing, padding and radius are the same everywhere | A rhythm: related items close up, groups breathe, and the primary element is bigger, closer or heavier |
| 10 | Everything is centred or perfectly symmetrical | Flush left, with asymmetry where it helps reading (a leading date column, a value set large beside its label) |
| 11 | A subtitle under every title narrates how the page works | A lede that states the answer ("Three items are out, and one is overdue"), or nothing |
| 12 | A verdict or summary is a large icon in a tinted tile beside a heading | Words first: the verdict as the heading, its time and evidence beneath |
| 13 | A pill on every state, chip and button | See directions-4.md: states as a symbol and a word, tags as small tiles, controls with real corners |
| 14 | Placeholder or marketing copy ("Seamless", "Empower") | Real names, numbers and dates from the club |
| 15 | Middle dots joining metadata, arrows on links, "Word — fragment" labels | Sentences, or a grid of labelled facts |
| 16 | Motion everywhere, or every section fading in on load | Motion only where it answers something the reader did, as motion.md sets out |
| 17 | Empty, loading and error states are missing | Draw them: the empty bookings view, the skeleton, the error summary |

## Version 3, audited

The comparison page (`design-directions/v4.html`) marks each of these on the
rendered pages.

| Where | Tell | Checklist item | Version 4 |
|---|---|---|---|
| Sailcloth, every page | A warm cream ground (`#f6f3ee`) with a terracotta accent (`#d4471f`): the skill's first default look, almost to the hex | 2 | A cool sail-white ground, harbour navy for action and signal yellow for the current place |
| All three, the bar | A sailboat symbol in a rounded coloured square as the logo | 6 | The club's burgee, a swallow-tailed pennant in the pack's two colours |
| Chartroom | Indigo `#4f46e5`, which is Tailwind's indigo-600 | 2 | Chart magenta, the colour real charts use for lights and cautions |
| Harbour glass | A gradient wash of sea and sky behind the page | 3 | A plain cool ground; the glass shows only over content |
| Monitor, all three | The verdict as a shield in a tinted square beside the heading | 12 | The verdict is the heading; the check time sits above it with its symbol |
| Monitor and On loan, all three | A symbol in a tinted square leading every row | 5 | Loans lead with their due date; Monitor's rows lead with their words |
| Monitor, all three | "Passing" as a card holding one sentence | 4 | One plain sentence with a link to every check |
| All three | Facts, track and lists all on identical rounded layers | 4 | Only lists are layers; facts and the progress track sit on the page |
| Chartroom | Monospaced dates, sizes and figures | 8 | Plex Mono only for sail numbers and item codes |
| All three | Subtitles narrating the page ("Each bar fills as the return date nears") | 11 | A lede with the answer, and counts in bold |
| Glass, Sailcloth | Pill buttons, chips, tags, segments, toasts and tab indicators | 13 | Replaced; see directions-4.md |
| All three type pairings | Figtree, Public Sans and Plex Sans headings: competent, but the same few faces every generated page uses | 1 | Unbounded titles on Sailcloth, Source Serif 4 titles on Harbour glass; Chartroom and Datasheet keep one family (Plex Sans and Public Sans) and use it decisively |

Items 14 to 17 were already met: the club's names and dates are real to the
demonstration, there are no dots or arrows in the copy, motion follows
motion.md, and the empty, loading and error states exist.

## Keeping it out

The checklist belongs in the app template's review alongside the contrast
checks. Several items can be tested by the browser check that already runs on
every page: the font family in use (1), a background image on the body (3),
the share of rows whose first child is a symbol in a tinted box (5), any
`text-transform: uppercase` (7), a computed border radius of half the height
on a control, tag or toast (13), and a page whose text is mostly centred (10).
Whether to add those checks is a decision in directions-4.md.
