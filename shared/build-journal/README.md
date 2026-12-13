# The build journal

Every app in this collection is built by a fresh agent as a test of the
platform, and the journal records how each build went while it happens.
`journal.py` stamps every entry with the time in UTC and appends it to
`build-journal/events.jsonl` in the app's folder, which is committed with the
app. Run it with `python3` from the app's folder; it needs nothing else.

## The checklist

1. **Before anything else,** start the journal:

   ```sh
   python3 <examples>/shared/build-journal/journal.py start --app <app> --round <n> \
       --brief <examples>/<app> --template <template commit> --model <model id>
   ```

   The kit's version is read from `go.mod` when you run a command, so start
   the journal again only if you have not yet set the app up.
2. **Run every build, test and check through the journal:**
   `journal.py run -- make ci`. The journal records the exit status, the time
   taken and every failing test or check it can recognise. The first time each
   check fails is what the scorecard reports, so do not run checks outside it.
3. **When a check fails, say why** before you fix it:
   `journal.py why TestAccessMatrix "a shared partial read a field the view lacks" --blame app`.
   The blame is `app`, `test` (a mistake in your own test), `platform`
   (the template or the kit) or `brief`.
4. **Record each decision as you make it.** Every answer you give on the
   author's behalf is a soft call: `journal.py decision "text" --number 4`.
   Add `--hard` for the hard-to-undo decisions you mark `provisional: HARD:`.
5. **Record a stop** only when you cannot go on without a person:
   `journal.py stop "text"`.
6. **Record each mistake you catch yourself making,** and what caught it:
   `journal.py mistake "used a table alias" --caught-by TestAccessMatrix`.
7. **Record each place the template, the kit or the brief was unclear,
   wrong or missing,** when you meet it:
   `journal.py gap "text" --belongs platform`.
8. **Record what you leave out:** `journal.py notdone "text"`.
9. **At the end,** run `journal.py end`, then `journal.py compile`, and
   commit `build-journal/`. Compile writes `build-journal/record.json` and
   refuses a record that is incomplete or holds a private detail.

Write entries for a reader who was not there: one plain sentence each, with
fictional data only and no paths from your own computer.

## What the coordinator adds afterwards

Some facts are known only after the build, and the coordinator adds them
with the same tool, in the copy kept at `sessions/<app>/`:

- `journal.py retime <transcript>` compares the journal's times with the
  session transcript, which is the primary evidence. A difference of more
  than two minutes becomes a correction in the record.
- `journal.py improve <finding> "text" --belongs platform --pr <url>` links
  each platform fix the build led to.
- `journal.py link source --url <url>` (or `--withheld "<why>"`) records
  where the source, the tests, the access matrix, the handover declaration
  and the deploy evidence are.
- `journal.py cost <transcript>` counts the session's tokens from its
  transcript and prices them at the published list price for the model on
  the day the session ran, from `rates.json`, which records each price with
  its source and the day it was read. With `--record
  sessions/<app>/round-<n>.json` it writes into a back-filled record. When no
  transcript is available, `journal.py cost --unknown "<why>"` records the
  expenditure as unknown with the reason; a build with neither is compiled as
  unknown, never as zero. A session at another speed, on a model with no
  recorded rate, or across a change of price is also recorded as unknown with
  its reason, and its tokens are kept. The cost is the list-price equivalent,
  not an invoice, because a build may run under a plan billed differently.

`journal.py check <record.json>` validates any build record, and the
evidence records inside it are checked by `evidence/validate.py`.
