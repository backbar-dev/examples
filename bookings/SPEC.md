# Bookings

Everything needed to build this app is in this folder and in `shared/`. Any file in `docs/` is background for the owner and reviewers, and a builder does not need it.

The owner's text below is copied from the specification, v0.3, section 4, unchanged except that product names follow the owner's renaming of 2026-12-06. The source of record is the owner's v0.3 specification, `docs/backbar-reference-applications-v0.3.md`. Anything added that the owner did not write is marked `provisional:` and awaits the owner's word.

## Brief (01)

**Purpose:** reserve boats, rooms or shared resources without conflicts.

- Member: browse resources and daily/weekly availability; create/cancel own reservations; upcoming bookings; calendar download. Other members' bookings appear as occupied slots without private details.
- Admin: manage resources, opening hours, booking rules and closures; create/cancel any reservation; utilisation report.
- Entities: resources, reservations, availability rules, closures.

## Data scope

The scope of each kind of data, from the table in section 10:

| Data | Scope |
|---|---|
| Seed equipment, resources, club members and published content | Shared, read-only baseline |
| Visitor reservations | Shared coarse availability projection; details private to owner and authorised same-workspace admin |


## Details for the build

The owner decided the following:

- **Occupied slots (2026-12-06).** Other members' reservations, in this workspace and in others, appear as occupied slots showing the start and end times only. No name, persona, note or resource detail beyond the slot itself appears, in a page, a fragment, an API response or a calendar file.
- **Sessions (2026-12-07).** The club's dinghies and keelboat are booked by the half-day: the morning session runs from 08:00 to 12:30, and the afternoon session from 13:00 to 17:30. The clubroom and the training room are booked by the hour, between 08:00 and 22:00.
- **Limits (2026-12-07).** A member may hold at most two upcoming reservations of club boats, and book them at most 14 days ahead.
- **Time (2026-12-07).** The club keeps local time in `Australia/Melbourne`, a zone with daylight saving. The app stores times in UTC and shows them in local time, and its tests cover the day the clocks go forward and the day they go back.

These fill the remaining gaps, and await the owner's word:

- provisional: each resource has its own opening hours and rules. A closure applies to one resource or to the whole club, and the administrator chooses which when recording it.
- provisional: a boat booking lasts one session, and a room booking between one and four hours.
- provisional: the app shows the role badge in its account navigation, as the shared design contract sets out.

## The living demonstration (decided, 8 December 2026)

[shared/living-demo.md](../shared/living-demo.md) applies. For this app:

- **Notifications.** A confirmation email when a booking is made, and another when it is cancelled, to the member it is for.
- **Noticeboard.** `booking.made` and `booking.cancelled`, with the booked resource's key.
- **The challenge.** Jamie Chen cannot cancel Alex Morgan's booking; the refusal is clear, in plain words, and links to the app's access matrix page.
- **Calendar.** A single booking can be downloaded as an `.ics` file. A subscription feed is not built.

## Shared contracts

The shared design contract, the testing contract and the demonstration's identity and isolation rules apply to this app. They are in [shared/](../shared/).
