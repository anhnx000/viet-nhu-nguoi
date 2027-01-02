# Release notes

English notes for each GitHub release. The release workflow publishes the section that matches the version in `SKILL.md`. The full development log, in Vietnamese, is in [CHANGELOG.md](CHANGELOG.md).

## 2.44.0

- **Reports, emails and proposals spell out money.** Shorthand from your notes such as “842tr” or “25k” becomes “842 triệu” and “25.000 đồng”. Chat messages and sale posts keep the short form.

On three cases, Sonnet 5.6 went from 9 of 16 runs to 16. Opus 5.6 already passed all 11 of its runs.

## 2.43.0

- **Apologies stick to what you said.** The skill no longer makes up a reason for the mistake or promises compensation for you. If either is missing, a note below the draft reminds you to add it.

On three cases with three runs each, Opus 5.6 went from 3 of 9 runs to 7, and Sonnet 5.6 from 6 to 9.

## 2.42.0

- **Letters to one person pick “anh” or “chị”** and use it throughout, with a short note telling you to switch it if needed. Before, drafts to a manager, director or landlord often said “anh/chị”.

On four cases with three runs each, Opus 5.6 went from 9 of 12 runs to 12, and Sonnet 5.6 from 4 to 12.

## 2.41.0

- **PR descriptions that delete or merge data always warn that a revert won't bring it back.**
- **Notices from agencies and schools keep the full official layout**: national title, number, subject line and recipients.

On four cases with three runs each, Opus 5.6 went from 9 of 12 runs to 12, and Sonnet 5.6 from 5 to 12. On a held-out case, Sonnet went from 0 of 3 to 3.

## 2.40.1

- **No more filler under the message.** 2.40.0 made the assistant add lines such as “copy the part above” for no reason. A note now appears only when there is something to fix, or to offer the formatted copy.
- **Notes address you as “bạn”** instead of guessing anh or chị.
- **“t3”, “t4” in rough notes** are read as months next to prices, wages and fees, and as weekdays next to weeks and times.

On five cases with three runs each, Opus 5.6 went from 13 of 15 runs to 15, and Sonnet 5.6 from 9 to 15.

## 2.40.0

- **Notes to you stay out of the message.** When the skill has to flag something, such as a date on the wrong weekday, the note goes after the text, below a `---` line. You can copy the message without sending the note by mistake.
- **Short sale posts get their numbers checked too**, so “25% off, 400k down to 320k” is flagged.
- The repository is now `viet-nhu-nguoi-humanizer`. The skill name is unchanged and old links redirect.

On five cases with three runs each, Opus 5.6 went from 11 of 15 runs to 15, and Sonnet 5.6 from 8 to 14. In the remaining Sonnet run, the abbreviation “t2” was read as Monday instead of February.

## 2.39.0

- **Less bold in work messages.** Only deadlines and the decision needed are bold. Task names, people and statuses stay plain.
- **Shorter messages with an attached report.** They name the decision needed and two or three worrying points, and leave the rest in the file.
- **Tasks are renumbered in the order they should be done**, even when the request numbers them differently.
- **Clipped task names** copied from a ticket, such as “kiểm số”, are written out in full.

On seven cases with three runs each, Sonnet 5.6 went from 12 of 21 runs to 18. Opus 5.6 stayed level, 19 and 18.

## 2.38.0

- **Casual messages sound casual.** Messages to friends, younger relatives and junior teammates now carry one typed emoticon (`:))`, `:v`, `:D`) or one interjection, when there is no voice sample to follow. Messages to managers and customers, reprimands, condolences and bad news stay plain. The pace comes from counting 421 dated forum comments from 2020-2021. On four new cases, Opus 5.6 and Sonnet went from 0 of 24 runs to 23.
- **Numbers are rechecked.** When a percentage, total, discount or day count in the source does not add up, the text keeps the original numbers and a short note outside it says what is off.
- **Word export.** `to_docx.py` turns Markdown into a `.docx` with real headings, a table of contents and numbered table captions. `--hanh-chinh` follows the page setup in Vietnam's Decree 30/2020. Checked in LibreOffice, not yet in Word.
- **Stock phrasing in voice samples** is dropped while the writer's pronouns and sentence length are kept. Echo lines that close a paragraph are removed.
- **New layout guidance** for replying to long email threads and for comparing options.
- `copy_rich.py` no longer loses cells in table rows longer than the header.

Messages that accompany a long report are still often too long, and Sonnet still overuses bold in task lists.

This release also includes the changes from 2.37.0 below.

## 2.37.0

Long messages that tag people are now easier to scan:

- **Tags stand apart.** In a message longer than four lines, the tagged name gets its own line and the text starts below it. With several people tagged, each gets a separate block. Short messages keep the tag in the sentence.
- **Status updates for several people** are grouped by person, with the name on its own line and the tasks as bullets.
- **Blank lines are kept when you paste.** `copy_rich.py` now writes them as empty paragraphs, because Teams shows no gap between plain ones. This has not been checked by hand in Teams, Outlook or Word yet.
- **`scan.py --chat`** flags long messages where a tag is stuck to the text. Names that start with an accented capital, such as “Đạt”, are now recognised as names.

On two new cases with one tagged person, Opus 5.6 at medium effort went from 0 of 6 runs to 6.

## 2.36.0

Three fixes learned from [blader/humanizer](https://github.com/blader/humanizer):

- **Voice samples that already sound like AI.** The skill keeps the sample's form of address, sentence length and warmth, drops its stock phrases, and says so in a note outside the text. Samples written by a person are still followed in full.
- **Numbers that disagree.** If the draft says 60 of 240 is 20%, the figure stays as written and a note points it out. The skill used to pick one and change it.
- **Number ranges.** 2020–2024, 20–25 °C and 8h–11h30 keep their dash, and the scanner no longer flags them.
- **Clipped “kiểm số”.** The scanner now flags it and suggests “kiểm tra số”, for any kind of number.

The “chép” (copy) reminder now appears only with the first draft of a session.

On nine voice and number cases with three runs each, Sonnet 5.6 went from 11 of 27 runs to 25. On four held-out cases it went from 0 of 12 to 8. Opus 5.6 passed all of them on this version. The benchmark now has 217 common and 18 held-out cases; one full run on Opus 5.6 at medium effort, before the last two cases were added, passed 210/215 common and 16/18 held-out. Sonnet can still miss the note about mismatched numbers.

## 2.35.0

Work messages, emails, short reports and any reply longer than four lines are now laid out to be read at a glance. What the reader must do comes first, each person or task gets its own line, links sit behind short names, and only one or two phrases, three at most, are in bold. A message that goes with an attached report keeps the decision and the worrying lines, and leaves the rest in the file. Short messages, stories and Zalo chats stay plain.

A new script, `copy_rich.py`, puts a message on the clipboard as rich text for Teams, Outlook and Word. Pasting raw Markdown into Teams leaves the `**` marks and breaks named links. The skill touches the clipboard only when you reply “chép” (copy). Known issue: it may repeat the “chép” reminder in later replies. Pasting has been tried only in Teams on the web. It has been run on Linux with `xclip`; the macOS, Windows, WSL and Wayland paths are covered by tests of the generated command only.

If you complain about a result, the assistant fixes the text first, then asks whether you want to file an issue here. Nothing is posted without your approval, since issues are public and carry your GitHub name.

The scanner's chat mode no longer flags long messages that are already split into lines. On 469 Vietnamese GitHub issues and pull requests written before November 2022, false “formatted like a document” hits fell from 310 to 41.

Twenty-three more cases bring the set to 167. On six cases written after the rules were final, with three runs each, Opus 5.6 went from 7 of 18 runs to 16, and Sonnet 5.6 from 6 to 12. One full run on Opus 5.6 at medium effort, made before the last three cases were added, passed 161/164 common and 12/14 held-out cases.

## 2.34.0

Clipped “kiểm” is now expanded to the compound that fits the context. Vietnamese has a whole family of them: “kiểm tra” (check), “kiểm soát” (keep under control), “kiểm kê” (take stock), “kiểm điểm” (review one's own faults), “kiểm sát” (as in the procuracy). The previous version already got most of them right, but it often wrote “kiểm tra” where “kiểm soát” was meant, so “kiểm chi phí” became “check the costs” instead of “keep the costs under control”.

A new reference table lists the compounds, when each is used and which words it goes with. The list comes from Wiktionary, and usage was counted in 48,225 news articles from before July 2022. The rule itself now says how to tell the common ones apart, so the assistant opens the table only for the rarer words. The scanner now suggests a word for each clipped “kiểm”, and offers several when the context allows more than one. It flagged one of those articles, which contains a typo. It has not been measured on chat messages written by people.

Seven more cases bring the set to 144. Two chat cases written after the rule was final went from 0 of 3 to 3 of 3. One run of this version on Opus 5.6 at medium effort passed 144/144 common and 12/14 held-out cases.

This is the first published release since 2.28.2. It also includes 2.29.0 to 2.33.0, described in [RELEASE_NOTES.md](https://github.com/anhnx000/viet-nhu-nguoi/blob/main/RELEASE_NOTES.md): the full frame for official documents, shorter social posts, machine-written posts edited in one pass, and apologies that keep the signer accountable.

## 2.33.0

“Kiểm tra” (to check) is now spelled out in drafts even when the request clips it to “kiểm”. Vietnamese speakers say “kiểm tra xong”, while assistants wrote “kiểm xong” in status messages to a boss. In 7,222 news articles written by people before July 2022, “kiểm tra” appears 1,118 times and the clipped form the new rule looks for never does.

Pattern 35 covers the clipped verb, so reviews can cite it. The scanner flags “kiểm xong”, “kiểm lại”, “chưa kiểm” and similar, and leaves compounds and trade phrases alone (“kiểm kê”, “kiểm thử”, “đăng kiểm”, “kiểm hàng”). It has not been measured on chat messages written by people.

Five more cases bring the set to 137. On Opus at medium effort, a Teams reply to a senior went from 3 of 9 runs to 9 of 9, and an email case written after the rule was final went from 0 of 3 to 3 of 3. All 46 related older cases still pass. The full benchmark has not been rerun for this version.

## 2.32.0

Official Vietnamese documents (notices, proposals, letters to state offices, reports, invitations) now come with the full frame that Decree 30/2020 asks for: issuing body, national title and motto, document number, place and date, subject line, signature block and recipients, with zero-padded dates. Unknown fields stay blank. On five cases locked away before testing, required elements went from 27/50 to 50/50. Zalo messages and Facebook posts about the same events stay plain.

The fact checker now flags an edit that drops “often”, “sometimes”, “some” or “seems”. The scanner no longer counts the bold and capital lines that the decree requires, and no longer reads “August 2021” as “8 years”.

Apologies now keep the signer accountable: a colleague or supplier who caused the problem is mentioned privately to the user, not blamed in the message. Condolence comments leave out the details of the post. US-style dates are put in Vietnamese order when translating. The name and role a user gives for themselves now appear in the message, usually in the signature. These four rules were tuned and tested on a secondary model, not on Claude.

Six more cases bring the set to 132. On that model, answers passed the countable checks in 340 of 378 runs with the skill and 165 of 378 without it, measured before these four rules. With them it passed 352 of 378 on the same cases. The full benchmark has not been rerun on Opus or Sonnet for this version.

## 2.31.0

Editing a machine-written post now removes its scaffolding on the first pass. Numbered sections, headings and labelled bullets in posts, blogs and introductions become connected paragraphs. Emails, reports, notices and guides are meant to keep their sections, though Opus still merged some in a notice and a report. On 14 posts locked away before testing, a blind model judge picked the new edits as more human in 41 of 56 comparisons. Meaning was kept about equally well (26 to 27), and the judge was no more eager to finish them (26 to 28).

Status updates, captions and announcements that already contain the facts are written straight away: 40 of 40 runs, up from 26. Requests with no story in them still get questions first. The trade-off is that 4 of 40 drafts added a small detail such as “so nervous”, against 1 of 40 before.

Shop pages no longer promise policies the owner never mentioned as often (1.8 to 0.6 per page). When a detector score is the only evidence, messages ask the person instead of accusing them.

Sixteen new cases bring the set to 124. One run of this version passed 123/124 common and 12/14 held-out cases on Opus 5.6, and 119/124 and 9/14 on Sonnet 5.6.

## 2.30.0

This release compares the skill's output with posts Vietnamese people wrote on Facebook in 2021, before ChatGPT.

Listings, lost-and-found posts, group questions and thank-you posts are now short, keep the user's own words, and use the stock phrases people expect (“chính chủ”, “xin hậu tạ”) without labels or bullets. Eighteen real posts were locked away before tuning. Judged one at a time, drafts written from the same facts were called AI in 8 and 6 of 36 cases (two gradings), against 17, 12 and 11 of 36 for the previous version (three gradings). The sample is small and gradings vary, so read this as a direction. Genuine posts were called AI in none of 18, and drafts without the skill in 16 of 18.

Placed next to the real post, the draft is still recognised almost every time (72/72 before and after). The judges point to clipped sentences, repeated words and shifting pronouns in the real posts. The skill does not imitate those.

Comments under someone else's post are now one sentence about one thing. Text meant for Facebook, Zalo or chat no longer carries Markdown marks or unrequested tips. Personal stories sent to a newspaper join related events instead of giving each fact its own sentence.

Nine new cases bring the set to 108. One run of this version on Opus 5.6 passed 107/108 common cases and 13/14 held-out cases. A run earlier the same day passed 104/108 and 12/14.

## 2.29.0

This release starts from complaints Vietnamese readers posted about AI-sounding text on VOZ, Tinh tế and Facebook, and adjusts one rule for Opus 5.6.

Requests for approval or a new deadline now open with the request and the new date or amount, with the reason after it. On three emails not used for tuning, three runs each, drafts that opened this way went from 5/9 to 9/9.

The scanner flags chatbot-style comforting replies (“bạn không một mình đâu”) and paired “Rất… Rất…” fragments. The comforting phrase appeared in 9 of 24 forum replies written by Opus 5.6 without the skill and in none of 24 with it. Neither rule fired on 50 news articles from before November 2022 or on 484 forum comments, most of them from 2020. Those texts contain few words of comfort, so the false-positive rate on genuine encouragement is unknown.

Vietnamese fiction writers on Facebook also complain about being accused of using AI over em dashes. Three new cases check that the skill treats dashes as weak evidence and keeps them when asked only to fix spelling. The previous rules already passed all nine runs.

Text whose only signals are long dashes and curly quotes now stays in the “clean” band, because word processors and phone keyboards insert those marks on their own.

Light edits of stories, articles and emails now include a word-by-word spelling check.

Ten new benchmark cases bring the set to 99. One run of this version on Opus 5.6 passed 97/99 common cases and 13/14 held-out cases. Earlier runs during development passed 93/95 and 89/95, so single-run totals vary.

## 2.28.2

The skill now calls for complete verbs even in editorial notes. The scanner flags clipped phrases such as “kiểm file” and suggests “kiểm tra”. Two new editing cases cover this wording and established terms such as “kiểm kê”. Use `evals/check.py --ids` to grade selected cases.

Two sample letters now stick to the supplied facts. The scanner and fact checker recognize Vietnamese prose with decomposed accents. Code and links retain their original Unicode spelling.

`check_facts.py` now catches changed minutes and minus signs, compares Vietnamese mobile numbers across formats, and warns about changed units and dropped negations. It also handles parentheses in links and accepts one text input from stdin with `-`.

## 2.28.1

Story structure measured, a small email test, and a correction on GPT's reasoning effort. No rule changes; tables in `evals/README.md`.

- Two GPT models marked five features on 100 letters, blind. Planted details and scene openings separate machine letters from human ones; hinge sentences, triplets and closing maxims do not, contrary to 2.26.0. Letters the skill writes from real facts sit at the human level on the first two.
- Email: 10 short messages from one consenting writer. Opus recognised 9 of 10 skill versions, Sonnet 6. Too small to conclude from.
- GPT ran at reasoning effort none in every measurement since 2.21.0. Judging redone at medium: 247/252 against 248/252, same conclusion.

## 2.28.0

Review mode gets one worked example line for smaller models.

- Five review cases Haiku often failed, three runs: Haiku 3/15 to 7/15, Sonnet 11/15 to 12/15; all ten review cases pass on Opus. These are tuning cases, not yet measured on new ones.

## 2.27.0

`check_facts.py` reads "25k", "25 nghìn" and "25.000" as one number, plus a correction on Haiku.

- "25k" used to parse as 25, so a faithful "25.000" was reported as added and a wrong "25 đồng" passed. Ranges and "nghìn tỷ" are left alone.
- Haiku 5.5, all 87 cases, three runs: 196/261 (75%), 54 cases passing every run. The "61 to 67" in 2.26.0 is within run-to-run variation.
- 2.26.1 blamed Haiku's failures on not opening `references/`. That was wrong: 12 of 19 failures had opened one. It reads the rules and does not follow them.

## 2.26.4

The remaining three changes remeasured on unused data; no rule changes.

- School-essay tells, 15 new essays per model and 127 unused human passages, against 2.22.0: Opus 13% to 33%, Sonnet 7% to 27%, GPT 40% to 53%, human 3.9% unchanged.
- Length-aware checks, 19 unused Wikipedia articles: 2 to 0 at 10 or more.
- The no-offer clause on Haiku, 32 unused requests against the same skill without it: 10 to 7 replies with an offer, one run each, within noise.

## 2.26.3

Corrections to figures published in 2.21.0-2.26.0, remeasured on untouched data. No rule changes.

- Prose tells: the human set had been used to tune the rules and the "held-out" machine set was consulted repeatedly. On 1,688 untouched human pieces, 6.0% score 10 or more (6.4% on 2.20.0) and 1.2% hit the group. On 90 new machine pieces: Opus 0% to 33%, Sonnet 3% to 13%, GPT 0% to 23% (the earlier GPT 8% to 50% was 1 of 12 to 6 of 12).
- The run-on clause: the drop in recognised letters did not replicate. On 20 new letters: GPT 7 to 8, Sonnet 0 to 4, Opus 20 to 16. Average sentence length did improve, 14.8 to 18.4 words.

## 2.26.2

Held-out run on the final version, and `check.py` no longer counts numbers in notes to the user.

- 14 held-out cases, 3 runs: 35/42. Both cases that failed every run were flagged for added numbers that were correct: a note after `---` pointing out a gap in dates, and a slide computing a percentage-point change.
- `max_added_numbers` now checks only the part before the first `---` line. Held-out regraded: 38/42, 12 of 14 cases passing all runs.

## 2.26.1

The "write from real facts" blind test, extended to opinion columns and reader op-eds; no rule changes.

- Columns: GPT recognised 5 of 12 skill-written pieces, Sonnet 2, Opus 12. Reader op-eds: GPT 12, Sonnet 10, Opus 12, flagged for "three reasons, first..." and sentences restating the one before; some source pieces were editorial round-ups, which made the first-person rewrite awkward.
- A draft rule against restating the title was tried and dropped (still 12/12). Enumerated reasons are as common in human columns, so no rule.
- Remaining Haiku failures come mostly from not opening `references/`; moving each rule into `SKILL.md` would grow the main file for rules Sonnet and Opus already follow. The skill targets Sonnet and up.

## 2.26.0

Letters read less chopped, ghost-written pieces end without offers to do more, and story structure was tested with blind judges.

- Telling the editor to drop staged openings and hinge sentences did not help: three blind judges still recognised all 12 edited machine-made letters.
- Writing from real facts does help: from the facts of 12 real VnExpress letters, GPT recognised 7 of 12 skill-written versions and Sonnet 4 of 12 (Opus 12). The main tell left was short, even sentences: real letters average 21.1 words per sentence, the skill 14.6.
- `draft.md` now asks letters to run on as people write them. Average sentence 14.6 to 17.8 words; GPT 7/12 to 5/12, Sonnet 4/12 to 1/12, Opus still 12/12 but less sure. New case `viet-tam-su-lien-mach` with a new `min_mean_sentence` check: 0/3 before, 4/6 after.
- `SKILL.md`: ghost-written pieces end at the last word, with no "if you want, I can..." offer. Haiku on six affected cases: 4/18 to 9/18. Full suite, one run: Haiku 61 to 67, Sonnet 78 to 77 (noise), Opus 86/86.
- A review-format hint for small models was tried and dropped (Haiku up, Sonnet down). The suite has 87 cases.

## 2.25.1

More measurements, no rule changes.

- 250 pre-2022 Viblo tech posts: 38% score 10 or more, mostly from translationese (many posts translate or follow English sources). Halving the translation-filler weight only moved this to 37% and changed a README example score, so it stays.
- 30 GPT-6.2 model essays, not used for tuning: 3.3% at 10 or more on 2.20.0, 46.7% now.
- A "planted detail recalled at the end" measure was too weak to use (human letters 50%, machine 69%, machine told to write like a person 43%).

## 2.25.0

Full suite on Sonnet and Haiku, and the voice-sample punctuation rule moves into `SKILL.md`.

- One run of all 86 cases on 2.24.0: Sonnet 5.5 passed 78, Haiku 5.5 passed 61. Four cases failed on both, among them `giong-mau-gach-ngang`, where the em dashes of the user's sample were dropped and `voice.md` was never opened.
- Smaller models rarely open `references/`, so `SKILL.md` now says to follow the sample's rhythm and punctuation, em dashes included. That case: Sonnet 1/3 to 3/3, Opus 3/3, Codex 2/2; Haiku stays 0/3. 17 voice and chat cases still pass on Opus.

## 2.24.0

Whole-document checks now scale with length, so long human pieces stop being flagged, and a new `evals/corpus.py` measures both sides.

- New human data: 89 featured and good articles from Vietnamese Wikipedia, revisions before June 2021, measured locally only. Machine side: Opus and Sonnet wrote plain-prose introductions to the same titles.
- 2.23.0 scored 34% of those human articles at 10 or more. They average 9,600 words, so three contrasts were enough for a repeated-contrast tic and two scattered prose tells were enough for the prose check.
- The tic now needs three or more of the same pattern and at least 1.5 per 1,000 words; the prose check needs two different tells up to 2,500 words and one more for every further 1,500. Human Wikipedia articles at 10 or more: 34% to 4.5%, with every other human and machine set unchanged.
- Two more prose tells, "điều làm nên" and a sentence-initial "dẫu vậy" (10-13% of machine introductions, 0-0.3% of human text). Held-out machine introductions at 10 or more: 5% to 10%.
- `evals/corpus.py` (standard library, no network): `diem` compares scanner versions on two folders of text, `nhom` shows which groups fire on human text as often as on machine text, `cum` finds phrases common in machine text and rare in human text.

## 2.23.0

The checker now catches machine-written school essays, and every scanner group was audited against human writing.

- New human data: 395 passages of pre-2022 model essays from VietJack (Wayback copies, outlines removed), measured locally only. Machine side: Opus and Sonnet wrote 30 common essay prompts; GPT stopped after 5 when the Codex workspace ran out of credits.
- 2.22.0 barely separated this genre (human model essays 4.8% scoring 10 or more, Opus 6.7%, Sonnet 16.7%): the models learned argumentative Vietnamese from those very essays.
- Four new prose tells: "khép lại", "giàu sức gợi", "lay động", "biết trân trọng" (12-26% of machine essays, 0-0.9% of human text). "hiểu rằng" was tried and dropped: it appears in 1.5-1.9% of human text.
- On 20 new essay prompts not used for tuning: Opus 15% to 30%, Sonnet 15% to 35%. Human model essays 4.8% to 5.3%, news pieces stay at 1.3%, forum comments at 1.4%.
- Audit of every scanner group on 1,580 human and 630 current-model pieces: dashes, chatbot phrases, curly quotes, slogans, tone labels and false contrasts are 2-34 times more common in machine text; translationese, nominalisation and over-long sentences are as common or more common in human text. Those stay, since the score measures formulaic writing, not the odds a model wrote it.
- Codex with the skill cleaned all 7 GPT-written letters of GPT tells (scores 8-13 down to 0-1).

## 2.22.0

More GPT prose caught, one rule that flagged human writing removed, and a new check on forum comments.

- New human data: Tinhte forum comments published before November 2022, keeping only posts from the thread itself. The first crawl mixed in sidebar posts repeated on every page (one appeared almost 300 times and may postdate 2022), so it was discarded and redone. Machine side: 120 comments by Opus, Sonnet, Haiku and GPT written to the same thread titles.
- `scan.py` adds six tells that almost only GPT uses ("hôm ấy", "đối chiếu", "tôi hiểu vì sao", "hình dung một", "một câu hỏi", "ghi vào": 10-23% of GPT pieces, 0-0.4% of human ones). Held-out GPT prose scoring 10 or more: 8% to 50%; Opus 33% to 40%, Sonnet 20% to 27%; human news pieces stay at 1%.
- "X chứ không Y" no longer counts as a false contrast on its own: it appears in 17% of human news pieces and only 2-7% of machine ones. It still counts toward a repeated-contrast tic when a piece has three or more contrasts. Catalogue item 1 drops it from the list of signs.
- On 818 human Tinhte comments, the share scoring 10 or more falls from 2.2% to 1.3%.
- Blind test on short comments: Opus picked 80 of 80, GPT 78 of 80, even when the machine was told to write like a person. Human comments carry typos, shorthand, lowercase starts and no final punctuation; machine ones are clean, cover every step and end by asking the poster a question. These are missing human traces rather than machine signs, so they are not scanner rules.
- Two regression cases (`sua-review-chu-khong`, `viet-binh-luan-dien-dan`) that 2.21.0 already passed. The suite has 86 cases.

## 2.21.0

The checker now catches plain prose from current models, not just formatting, and the skill strips the storytelling frame when it edits machine-written text.

- Data: Opus, Sonnet and Haiku 5.5 and GPT-6.2 wrote 80 everyday pieces without the skill, plus 180 plain-prose pieces written to the titles of real newspaper letters and columns. The human side is 686 reader letters, columns and opinion pieces from VnExpress published before November 2022, measured locally only. AI samples come from current models only.
- On 2.20.0, plain prose from Sonnet and GPT scored about 1, the same as human writing: most of the old score came from bold, emoji and dashes.
- New whole-document check in `scan.py`, "khuôn văn xuôi của mô hình", with 13 tells such as ages spelled out in words, "nhìn từ ngoài vào, ai cũng bảo", "viết những dòng này", "điều khiến tôi", a summary noun plus "ấy" opening a sentence, "cái giá", "thước đo". One tell does not count; two or more different tells add 8 points, 3 more for each extra, up to 14. On the tuning set, two or more tells appear in 25-50% of machine pieces and in 0 of 686 human ones.
- On sets not used for tuning, the share scoring 10 or more: Opus 13% to 33%, Sonnet 0% to 20%, GPT 0% to 8%, Opus text already edited by 2.20.0 0% to 21%; human writing stays at 1%.
- New catalogue item 68 (group N), and `references/edit.md` now removes the whole frame when editing machine-written prose. New case `sua-tam-su-khuon-ai`: 0/3 to 3/3; `viet-tam-su-du-chuyen` already passed and stays as a regression case. One run of the full suite on the new version: 84/84; held-out 11/14, the three misses unrelated to this release. The suite has 84 cases.
- Honest limit: three blind model judges still recognised all 12 freshly edited letters as machine-written, on either version, from story structure (planted details, balanced lists, hinge sentences). The skill does not aim to pass AI detectors.
- Judge selection on 252 blind excerpts with known answers: Opus 5.5 251 correct, Sonnet 5.5 250, GPT-6.2 248, Haiku 5.5 160.
- `evals/run.py --de <file>` runs a custom prompt set.

## 2.20.0

No Vietnamese chat shorthand in messages to a boss or anyone senior, and address rules saved to memory as a table by role.

- `references/chat.md` now has a recipient table: senior, peer, junior, partner or spouse, customer. The role comes from how the user addresses the person, never from the name. For seniors (the user calls themselves em, con or cháu: bosses, older colleagues, teachers, parents), Vietnamese words are spelled out ("không", "được", "rồi", "anh", "em") even when the user's own past messages use shorthand. Work acronyms such as MR, PR, API, QA, PO and ok stay. The old rule abbreviated about half the words on Teams for every recipient, bosses included.
- `references/edit.md`: when editing a message to a senior, shorthand such as "a", "e", "r", "đc", "ko" is spelled out and the rest is left alone. The old version returned such a message untouched as already natural.
- `references/voice.md`: address rules meant to last across sessions are saved as a table, one row per person, with a "Vai" (role) column that uses the same role names as the chat table, so later sessions look up the row. An existing row is updated in place. Before writing colleagues' names into a file committed to a shared repo, the assistant asks first. Claude Code and Codex already picked the right place (their memory, or `AGENTS.md`) on 2.19.0, so the skill does not say where to save.
- Four new cases and a new `write_keep` check in `evals/check.py` that grades the text the assistant wrote to a file. Two Teams cases now expect no shorthand to a senior. The suite has 82 cases.
- Opus, medium effort, 3 runs each: boss on Zalo with shorthand samples 0/3 to 3/3; editing a message to a boss 0/3 to 3/3 with "PO" kept; saving address rules 0/3 to 3/3; Teams reply to a senior 0/3 to 2/3 (the miss spelled words out but added a note under the message). Juniors on Teams still get shorthand (3/3). 22 chat, edit and voice cases still pass. The held-out Teams case, run after the version was final: 0/3 to 2/3; the miss spelled words out but added a note that the test day was itself a Friday.

## 2.19.0

A search for more signs of AI writing in Vietnamese: one new rule, seven regression cases.

- Opus and GPT each wrote 24 everyday pieces without the skill (school essays, wedding toasts, shop captions, restaurant reviews, leave requests, cover letters, short stories). All 48 were read, alongside new Vietnamese articles and research. Every candidate sign got a case that ran on the current skill first.
- Letters to one person now pick "anh" or "chị" and use it throughout, with one line outside the letter telling the user to switch if needed. English only has "you", so models scattered "anh/chị" through the letter, four times in a leave request to a boss. New case `viet-email-nghi-phep`: 0/3 before, 3/3 after; seven other drafting cases still pass.
- Seven other signs were already handled, so they stay as regression cases with no new rule: stock memories any team shares, stories that mix southern names with northern food and scenery, "anh/chị" left in a ready-made email, customer replies built on translated English templates, therapy-speak in apologies, greetings that mention a card or gift the sender doesn't have, and recruitment clichés. The suite now has 78 cases.

## 2.18.0

A new sign drawn from how Turnitin checks for AI writing.

- Turnitin publishes no list of signs: its FAQ (November 2026) says a trained model scores each sentence and is not hand-coded for perplexity or burstiness. It does not check Vietnamese, and its paraphraser and humanizer detection covers English only. Paraphrased text tends to swap familiar words for odd synonyms, a sign Wikipedia also lists. The skill copies none of Turnitin's scoring and adds no tricks for getting past it.
- New pattern 67 (group M): one thing called by several names, and common phrases swapped for rare synonyms. Edit only when the new word is clearer; keep deliberate variation such as a full name followed by a short name.
- Two new cases were written and run on 2.17.0 first. The edit case passed 3/3 before and after. In the review case the old release found the problem but said all three times that the catalog had no item for it; the new release cites pattern 67 every time (0/3 to 3/3 on that check). The suite now has 70 cases.
- `evals/check.py` now counts pattern references written as "#45".

## 2.17.0

More lessons from mattpocock/skills, kept only where they measurably helped.

- PR descriptions now state when a change cannot be undone by a revert, such as a migration that drops columns or rewrites stored data (from the `pr` skill). New case `mo-ta-pr-xoa-cot`: 0/3 before, 3/3 after; the existing PR case stays 3/3 with no added warning.
- Two other ideas were tested first and needed no rule: reviewing a draft against its brief separately from its voice (`code-review`), and one question per line in emails that ask for answers (`to-questionnaire`). Release 2.16.0 already passed both new cases 3/3, so they stay as regression cases. The suite now has 68 cases.
- `AGENTS.md` adopts the `writing-for-agents` habit: write the case first, add a rule only if the current skill fails it, and phrase rules as what to do.

## 2.16.0

Back to MIT, with the credit link in the copyright line.

- `LICENSE` is MIT again. Its copyright line reads `Copyright (c) 2026 anhnx000 - https://github.com/anhnx000/viet-nhu-nguoi`, and MIT requires every copy to keep it, so forks carry a link to the original without the `NOTICE` and change-marking duties of Apache 2.0.
- `NOTICE` is removed. `LICENSE` still ships inside `skills/viet-nhu-nguoi/`.
- Release 2.15.0 remains available under Apache 2.0.

## 2.15.0

License change: MIT to Apache License 2.0, with attribution required.

- The repo is now under the Apache License 2.0 with a `NOTICE` file. Redistributions and derivative works (forks, translations, modified copies, products that include the skill, its catalog, checker or eval suite) must keep `NOTICE`, which credits the original project at https://github.com/anhnx000/viet-nhu-nguoi, and state which files were changed.
- `LICENSE` and `NOTICE` are also shipped inside `skills/viet-nhu-nguoi/`, since some installs copy only that folder.
- Releases up to 2.14.0 remain available under MIT. The parts adapted from blader/humanizer keep their MIT license in `LICENSE-humanizer`.
- Dependabot is no longer configured.

## 2.14.0

Teams chat replies: abbreviations the way Vietnamese office workers type, and no repeated requests.

- Before writing a chat reply, the skill rereads the sender's last three messages, including ones it drafted itself, and does not reuse a request, thank-you, sign-off or status line from them, even with a word or two changed. The bug came from a real Teams thread where four drafted messages in a row ended in "anh duyệt giúp em nha" (*please approve it for me*).
- On Teams, about half of the words that have a common short form get abbreviated (ko, đc, r, a, e...), at random spots. Names, numbers, links, MR numbers and technical terms stay as they are; messages to customers, partners or the whole company are not abbreviated.
- New catalog item 66, and three new Teams chat cases (two main, one held-out). `evals/check.py` gains `must_word` for whole-word matches of one- or two-letter abbreviations.
- Opus, medium effort, 3 runs each: the repeated-request case went from 0/3 on 2.13.0 to 3/3; the customer case stayed at 3/3 with no abbreviations; the held-out case went from 0/3 to 3/3. The 14 existing chat cases still pass.

## 2.13.0

Evals on real Codex, and fixes for three mistakes only Codex made.

- `evals/run.py --codex` runs each case through `codex exec` without MCP servers, plugins or personal skills, and stops early if the Codex sandbox cannot run a shell command or the workspace is out of credits. Ubuntu 24.04 needs an AppArmor profile for bubblewrap; see `evals/README.md`.
- The description now says the skill is not for code, factual or arithmetic questions. With the old description Codex (gpt-6.2-sol, medium) loaded the skill for 18/30 runs of 10 new near-miss prompts; with the new one, 0/20 on the same prompts, while should-trigger prompts stayed at 44/44. Claude never false-triggered and triggered on 48/48.
- Posts in the user's own name with no story, lessons or opinions of their own now get two to four questions instead of an invented draft. Already-natural casual messages are returned verbatim even when the user asks to "make it more natural".
- Codex, one run: 55/63 to 59/63 main cases, 7/13 to 10/13 held-out cases. Claude: 60/63 main, 10/13 held-out; the 11 drafting cases passed 33/33 runs after the final wording.

## 2.12.0

Trigger tests, a wider skill description, and a Codex-style eval mode.

- The description now mentions translating into Vietnamese and reports. On 16 new prompts written after the change, the skill triggered on 30/30 runs that should trigger (24/30 with the old description, which missed every translation prompt) and on 0/18 near-miss runs. On the 41 original prompts: 60/60 and 0/45.
- `evals/run.py --trigger` sends ordinary prompts without naming the skill; `check.py --trigger` counts runs where the skill was loaded. The trigger set has 21 should-trigger, 15 near-miss and 5 either-way prompts, plus 16 held-out ones.
- `run.py --kieu-codex` loads the skill the way Codex does (`.agents/skills/`, no Skill tool, Codex CLI 0.171 skill instructions, `$viet-nhu-nguoi`). The model is still Claude, because the Codex workspace was out of credits. One run: 58/63 main cases, 10/13 held-out cases, 20/20 triggers and no false triggers.

## 2.11.0

An automated, repeatable eval suite, new tells from 2025-2026 Vietnamese press coverage, and the checker measured on a few thousand news articles.

- `evals/run.py` runs each case through `claude -p` in an isolated temp folder (also `--khong-skill` for a no-skill baseline). `check.py` grades which reference files were read as a separate indicator and reports pass rates with Wilson 95% intervals over several runs. Every case has a reference answer that must pass; empty answers and copied inputs must fail. 11 new held-out cases (13 total).
- New tells merged into existing items: links ending in `utm_source=chatgpt.com`, references that cannot be found, "if you want, I can go deeper" offers, and phrases such as "mang trong mình", "bước tiến", "tầm nhìn chiến lược". Each was checked against 1,800 human news articles from before July 2022 and 2,000 AI rewrites ("không chỉ… mà còn": 0.9 vs 25.3 per 10,000 words). "Đồng thời" and "Từ đó" turned out to be more common in human text and were left out.
- Checker results: human news unchanged (3.2% score 10 or more); AI rewrites from 43.2% to 45.0%. The checker still misses more than half of AI news-style text. Fixed a regex that hung for minutes on long lines of repeated markers.
- `check_facts.py` treats "31/12" and "31/12/2026" as the same date. Already-natural casual messages are no longer "lightly fixed" for capitals and abbreviations.
- Results (Opus, medium effort, 3 runs): 181/189 runs pass on the 63 main cases (96%, CI 92-98%) vs 32/63 cases without the skill; held-out 34/39 runs after loosening six over-strict checks (23/39 before), vs 2/13 cases without the skill.

## 2.10.0

Load writing, editing, review, chat and slide guidance on demand. Look up a numbered pattern or check an existing presentation directly from the entry point.

## 2.9.0

Design lessons from the 20 most-starred skills on GitHub, a third pass over blader/humanizer, and author voice across sessions.

- Reuse a saved voice note for the right audience; keep sentences outside the requested edit verbatim; separate transcription, light editing and meeting summaries.
- From humanizer: why AI text converges (the model picks what fits the most readers), word habits change per model while structure persists, and every kept sentence must add something. Informal text (messages, comments, angry reviews) keeps its lowercase, abbreviations and bluntness; only leftover chatbot lines are removed.
- New tells: staging with "phần" ("Phần khó là..."), fake alternatives set up to be dismissed, closing "Nhìn chung" lines, chatbot offers, outlet lists and follower counts. More before/after examples across the catalog.
- A "rationalizations" table in `SKILL.md`, after superpowers and gstack, built from mistakes seen in the eval run.
- New messages put the recipient's action in the first sentence (after i-have-adhd); `evals/check.py` gains a `lead_keep` rule for it. A test ties every repo in the top-20 study to a concrete rule or eval case.
- Codex metadata in `agents/openai.yaml`; three new behavior cases (63 total); stricter whole-word matching in `evals/check.py`.
- Results: 62/63 cases and 2/2 held-out cases pass the automatic checks (Opus, medium effort, one run each); the only miss is a 364-word answer to a 300-word school essay. Manual reading found one regression, a missing notice about injected instructions, now required and checked automatically (3/3 reruns pass). Known issue: in the detector-evasion case the note still quotes removed phrases in 2 of 3 runs.

## 2.8.0

Route requests by editing intent, look up patterns by topic, and verify saved edits. Add held-out behavior cases and remove the skill word cap.

## 2.7.13

"Thang điểm 0-100" instead of "chấm 0-100".

- "Chấm 0-100" is a clipped calque of "scores 0-100"; Vietnamese says "chấm theo thang điểm 0-100". The repo description, READMEs, `SKILL.md`, plugin metadata, scanner docstrings and README images now use the full phrase.
- `scan.py` flags "chấm", "chấm điểm", "cho điểm" or "điểm số" right before a 0-5, 0-10, 0-100, 1-5, 1-10 or 1-100 range as translationese. It skips "thang điểm 0-100", ranges followed by "điểm" or "sao", and "cho" without "điểm". Fixture scores are unchanged.

## 2.7.12

Plain Vietnamese for "scanner" and "AI detector".

- The repo now calls `scan.py` "bộ kiểm tra" instead of "máy quét", a word-for-word translation of "scanner" that Vietnamese developers rarely use. AI detectors are "phần mềm kiểm tra AI". README images were redrawn, and `vi-du-may-quet.png` is now `vi-du-bo-kiem-tra.png`.
- `scan.py` flags calqued tool names as translationese: "máy dò AI", "máy quét AI", "máy dò đạo văn", and "máy quét" or "máy dò" next to verbs only software does ("chạy máy quét", "máy quét bắt được"). Document scanners, barcode scanners and metal detectors are not flagged. Fixture scores are unchanged.
- Catalog item 61 and the terminology rule in `SKILL.md` give "AI detector" as a term to keep in English.
- The git history was squashed into one commit and releases 2.7.7 to 2.7.11 were removed. If you cloned before 16 November 2026, `git pull` will fail; run `git fetch origin && git reset --hard origin/main` once (this discards local edits in that folder).

## 2.7.11

Section titles, and invented names in all examples.

- Catalog item 21 now covers section titles that do not say what the section holds: questions or mock dialogue, two parallel halves ("Where your data goes, what the score means"), unrelated topics joined by commas, a label plus colon, and chatty labels such as "Good to know". `SKILL.md` folds this into one rule and stays under 6,000 words. The scanner does not flag these yet.
- People, places and companies in examples, evals and tests now use invented names. The `chat-giong-nghe-an` eval is renamed `chat-giong-nghe`.
- Both READMEs use plainer section titles.
- New eval `sua-tieu-de-readme` (46 in total): a README with five such titles, to check that the assistant renames them. One Opus run at medium effort passed the automatic check and left the body unchanged.

## 2.7.10

A second pass over the same six posts.

- `scan.py` adds bait questions ("Nghe vô lý?", "X là gì mà...?"), runs of three or more clipped sentences on one line, and praise-before-the-point lead-ins ("Điều điên rồ nhất là:").
- New whole-document check for slang wrapped in scare quotes. Label detection now also covers "Label: sentence" lines without a bullet, unless a label repeats as speaker names do in chat logs.
- The six posts moved from 10, 5, 52, 29, 36, 65 to 10, 6, 53, 36, 37, 74. Held-out fixtures: 15.5 to 15.8 for 16 AI drafts, 1.3 unchanged for 6 human texts.
- Catalog examples extended, still 65 patterns. `SKILL.md` rules are unchanged.

## 2.7.9

Based on six AI-written Vietnamese tech posts that the scanner scored too low.

- `scan.py` has two new groups: clickbait wording ("thả bom", "cú sốc", "phá đảo" and similar) and an analogy attached to every point ("Giống...:" three or more times).
- Two new whole-document checks: whole words in capitals used for emphasis inside normal sentences, and unbolded "Label: sentence" bullets.
- False-contrast detection now covers "không còn là X mà là Y", "không nằm ở X, mà nằm ở Y" and a sentence opening with "Không phải vì X.". A closing heading with a leading emoji is recognised.
- The six posts moved from 8, 1, 25, 26, 25, 39 to 10, 5, 52, 29, 36, 65. On held-out fixtures the mean barely changed: 15.4 to 15.5 for 16 AI drafts, 1.3 unchanged for 6 pre-2022 human texts, none of which triggers a new group.
- `SKILL.md` gains one rule for news and tool-announcement posts. The catalog still has 65 patterns.

## 2.7.8

The skill now targets Vietnamese only.

- Removed the English AI-vocabulary list and the English examples from `SKILL.md` and the pattern catalog. English text still gets the structural rules, but there is no longer an English-specific section. `scan.py` is unchanged.
- New writing: the closing sentence is checked on its own. A sentence that interprets the story on the user's behalf is dropped unless the user said it.
- Chat replies: capitalization, end-of-message periods, commas and abbreviations follow the user's own messages instead of being corrected to standard spelling.
- Voice samples: when the sample uses em dashes, the new text uses them at the same rate.
- Added one more calque example to the translationese section ("fail silently").
- Evaluation with Claude Opus at medium effort, one run per prompt: 12 Vietnamese scenarios from `evals/` pass the automated checks, and 4 new prompts written for this release scored 0, 0, 0 and 10 on `scan.py`.

## 2.7.7

- `scan.py`, `check_facts.py` and `evals/check.py` now read and print UTF-8 on every platform. On Windows consoles using cp1252 they used to crash with `UnicodeEncodeError` at the first accented character. A regression test covers this.
- CI runs the tests on Python 3.10, 3.12 and 3.14 on Ubuntu, plus macOS and Windows, and smoke-tests `install.sh` in a temporary HOME on Ubuntu and macOS.
- A version bump pushed to `main` now publishes a GitHub release with a zip of the skill folder attached.
- Dependabot checks the GitHub Actions versions monthly.
