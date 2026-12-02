---
name: spoken-client-report
description: Build an audit, monthly review or results deck that the account owner reads aloud to a client on a call. Each slide gets a plain heading, two or three spoken sentences, one full-width visual with a caption, and one "What we'll do". Every finding carries its data reason and passes five gates. Use for "make the audit deck", "monthly report for the client", "results slides for the call", "turn this analysis into a client presentation".
---

# Spoken client report

A deck the client hears before they read. The person presenting reads each slide out loud on a call, so every line must be speakable, and every claim must survive the client asking "how do you know?".

## When to use

- A first audit of a new client's ad account and store.
- A monthly or fortnightly results review.
- Any findings deck that will be presented live rather than emailed cold.

Pair it with the [`plain-english-copy-gate`](https://github.com/vishant-art/plain-english-copy-gate) skill for the line-by-line language check, and with the [`meta-ad-round`](https://github.com/vishant-art/meta-ad-round) or [`shopify-sales-and-stock`](https://github.com/vishant-art/shopify-sales-and-stock) skills for the numbers. For a WhatsApp follow-up after the call, use [`client-whatsapp-drafts`](https://github.com/vishant-art/client-whatsapp-drafts).

## Inputs you need

- The analysis: numbers pulled from the ad account and the store for named date ranges.
- The client's break-even point (sales per ₹1 of ad spend at which they make no profit), if they have shared it. Many have not; then do not talk about profit at all.
- Who presents and who listens (founder, marketing head, in-house buyer), and how long the call is.
- The live version of the deck if one already exists (see "Edits made by others" below).

## The slide template

Every content slide has the same five parts, in this order:

1. **Heading.** A plain sentence that says what the slide shows, with a number or a named thing. "Example: 63% of the spend went to men; women made 10 of the 13 purchases."
2. **Two or three spoken sentences** that explain the point the way the presenter would say it across the table.
3. **One full-width visual** (chart, table or annotated screenshot) with a one-line caption saying what to look at.
4. **Bullets, only if needed**, each written as a bold point followed by one explaining sentence.
5. **What we'll do.** One concrete action with a time.

Why: decks built as dense stat strings ("2.45 vs 1.87, Oct-Feb") or isolated fragments ("Budget flat, gifting sells more") cannot be read aloud. Presenters end up improvising, and improvised numbers are where mistakes happen.

## Method

### 1. Collect findings, then cut them with five gates

Write every finding as one sentence. Then each finding must pass all five gates, or it is dropped or moved to the appendix:

| Gate | Question | Fails when |
|---|---|---|
| Specific | Does it name the campaign, ad, product or page, with a number? | "Creative fatigue is hurting performance" |
| Causal | Does it say why, with the data that shows why? | "Sales fell in March" with no reason |
| Doable | Is there an action the client or you can take within 48 hours? | "Consider improving brand awareness" |
| Not obvious | Would the client fail to see it in five minutes in Ads Manager? | "Your top campaign spent the most" |
| Worth paying for | Would the client pay for this insight on its own? | Anything that is just a restated dashboard |

Why: an audit that restates the dashboard tells the client they could have done it themselves. The findings no dashboard shows (ads still running on sold-out products, discount codes leaked to coupon sites, objections in ad comments, demand during stockouts) are the reason the deck exists.

### 2. Give every finding its data reason

Next to each finding, write the one metric that supports it: cost per 1,000 impressions trend, how fast top ads fall back to average, click-through rate, frequency, stock level, comment count.

Then check the other metrics do not contradict it. If click-through rate is rising while you claim "the ads are tired", drop the claim or reword it.

Why: clients push back on vague lines like "not enough new winning videos". A finding with its number next to it ends the argument; a finding contradicted by a metric on the next slide ends your credibility.

### 3. Make every breakdown add up

Any split (by age, gender, placement, product, region) must sum to 100%. Add a "Not shown" or "Other" row for the rest.

Why: a breakdown with gaps makes a careful client assume something is being hidden, and they are often right that something is missing.

### 4. Never claim profit from return on ad spend

Return on ad spend is revenue divided by spend. It says nothing about profit.

- Write "₹4.20 in sales for every ₹1 spent", not "₹4.20 back" and not "the ads are profitable".
- Say that profit depends on the client's margins.
- Budget rules use the client's own break-even, not the account average.

Why: "your ads are making money" was once caught by a client as unsupported. They were right: nobody had their margins.

### 5. Numbers: round in speech, exact in charts

- Sentences use round numbers: "about one in six", "almost a hundred orders", "about ₹2.4 lakh".
- Charts, tables and cards carry the exact figures and the date range.
- No "vs", no slashes, no "Oct-Feb" ranges, no jargon abbreviations in spoken text. Write "October to February" and "compared with".

`scripts/deck_text_check.py` flags these in a text export of the slides (see below).

### 6. Order the deck

1. One slide: what we looked at (accounts, store, date range) and the three findings that matter most, in plain sentences.
2. One slide per finding, most money first.
3. What we'll do, as a dated list.
4. Appendix: standard metrics, method, what we could not check.

Put what you could not verify on its own slide or in the appendix. Do not bury it in hedged sentences on the finding slides.

### 7. Read it aloud before you send it

Read every slide out loud at call speed. Mark any line where you stumble, run out of breath, or would naturally rephrase. Rewrite those lines the way you said them. Then run [`plain-english-copy-gate`](https://github.com/vishant-art/plain-english-copy-gate) on the full text.

### 8. Edits made by others are final

If the client, the account owner or anyone else edits the live deck (removes a box, a pointer, a slide), build the next version on top of the live file. Do not re-add what they removed. Do not list it as a to-do. Do not suggest restoring it.

Why: removed content is a decision. Putting it back, even helpfully, tells the person their edit was not read. Always re-read the live version before republishing and apply only the change you were asked for.

## Using the text check

Export the slide text (headings, body, captions, bullets) to a `.txt` or `.md` file, one slide per block, then run:

```
python3 scripts/deck_text_check.py slides.txt
```

It flags: "vs", slashes between words, short month ranges ("Oct-Feb"), "ROAS" and other abbreviations in spoken lines, profit words near return figures ("profitable", "making money", "back" after a multiple), decimals in sentences, and percentage breakdowns on one line that do not add to 100. It exits with code 1 if anything is flagged. It is a helper; the read-aloud in step 7 is still required. Try it on `examples/sample_slides.txt`.

## Common traps

- A heading that could sit in any client's deck ("Creative is the biggest lever"). Put the number and the name in it.
- Using the ad platform's purchase count as the sales figure when the store shows a different number. State which source each number comes from.
- Recommending a pause on ads the client already switched off. Check current status before every "pause" recommendation.
- One 90-day total hiding a trend. Show month by month.
- A chart with no caption, so the presenter has to explain what the axes mean on the call.
- Re-adding a slide the owner deleted last week.

## Worked example

All numbers are examples.

Heading: "₹85,000 of the ₹2.4 lakh spent in March went to awareness and page-like ads, which made no sales."

Spoken sentences: "In March about a third of the budget went to ads that were set to get views and page likes. Those ads brought no purchases in the store. The ads set to get purchases made ₹6.1 lakh in sales from the other ₹1.55 lakh."

Visual: a stacked bar of March spend by campaign goal, with store sales beside each bar. Caption: "Spend by campaign goal, 1-31 March, with store sales for the same days."

What we'll do: "Move the ₹85,000 to the two purchase campaigns from 1 April, and check store sales after 7 days."

Data reason (in speaker notes): awareness campaigns had 0 purchases in store orders tagged to those ads and no rise in direct-traffic sales on their active days.

## What good output looks like

- Every heading has a number or a named thing and can be read aloud as a sentence.
- Every finding passed the five gates and shows its data reason.
- Every breakdown sums to 100%.
- No profit claim without the client's margins.
- What was not checked has its own place.
- The text check is clean, and the presenter has read the whole deck aloud once.
