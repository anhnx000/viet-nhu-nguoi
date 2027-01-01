# Viết như người · Vietnamese Humanizer

Human voice for Vietnamese (chống giọng văn AI): let AI draft it and still sound like you. Ships the Vietnamese Humanizer Benchmark, now 255 cases. See [earlier results for Opus, Sonnet and Haiku 5.5](#vietnamese-humanizer-benchmark).

[![test](https://github.com/anhnx000/viet-nhu-nguoi-vietnamese-humanizer/actions/workflows/test.yml/badge.svg)](https://github.com/anhnx000/viet-nhu-nguoi-vietnamese-humanizer/actions/workflows/test.yml)
[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE)

[Tiếng Việt](README.md) · **English**

![Before: an AI-written Vietnamese email scores 84/100, with 17 flags in 110 words. After: a plain human rewrite scores 0/100, and gets more specific when you supply details.](assets/banner.png)

AI drafts slides, emails and reports quickly, and Vietnamese readers spot the result just as quickly. Every deck has "Tổng quan" (*Overview*) and "Thách thức" (*Challenges*), and the email opens with "Trong bối cảnh hiện nay" (*in today's context*) and closes with "Hy vọng thông tin trên hữu ích!" (*Hope this helps!*). Before it goes to a boss or a customer, someone rewrites it by hand.

Viết như người ("write like a person") is a skill, an add-on pack of instructions for Claude Code, Codex, Cursor and other AI assistants. Once installed, slide titles state the conclusion, emails use the right pronouns of address, sentences aren't padded, and your numbers are left alone. Free and open source under MIT; copies keep the credit line ([License](#license)).

The skill is written for Vietnamese. It builds on Wikipedia's [Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) and [blader/humanizer](https://github.com/blader/humanizer), and English text still gets the structural rules, but there is no English-specific section. The work went into Vietnamese because generic humanizers miss what makes Vietnamese AI text sound off: it reads like English that was translated word by word.

Contents: [Install](#install) · [Usage](#usage) · [Before and after](#before-and-after) · [Benchmark](#vietnamese-humanizer-benchmark) · [Signs of AI writing](#signs-of-ai-writing) · [Pattern lookup and checks](#pattern-lookup-scanner-and-fact-checker) · [License](#license)

## Use cases

- Report and proposal decks: every title is a conclusion, so a manager can skim the titles and know what to decide. Missing numbers are marked `[cần xác nhận]` (*to confirm*) for you to fill in.
- Emails to a boss or a customer: request first, the right pair of pronouns (anh/chị/em, quý khách), never a default "bạn".
- Documents translated from English: calqued sentences such as "được... bởi" (*was ... by*) and "Điều này cho phép" (*This allows*) are rewritten.
- Facebook, LinkedIn and blog posts: AI drafts, the voice stays yours, one story per post.
- Chat replies in your voice: forms of address, abbreviations and laugh style come from messages you sent to that same person. Within one group chat, a close friend gets the casual voice and a boss or an older colleague gets the polite one.
- A check before sending: the skill points at what sounds like AI, and you decide what to change.

## Install

You don't type any commands. You ask your AI assistant to install it, the way you would ask a colleague from IT.

1. Open an AI assistant that runs on your computer, for example the Claude Code desktop app, which you use with a mouse like any other program. Codex, Cursor, Gemini CLI and OpenCode work too. Claude or ChatGPT opened in a browser cannot install anything on your machine.
2. Paste this into the chat box:

   > Install the viet-nhu-nguoi skill for me from https://github.com/anhnx000/viet-nhu-nguoi-vietnamese-humanizer

3. Click approve when the assistant asks permission to download and install. It usually takes under a minute.
4. Start a new conversation and try it:

   > Viết như người: soạn giúp tôi email xin sếp lùi hạn nộp báo cáo 3 ngày, xưng em

(*"Write like a person: draft an email asking my boss for three more days on the report; I address myself as em."*) If the email comes back short, gets to the request at once and keeps "em" all the way through, the skill is working.

To check, update or remove it, ask the assistant the same way: "Do I have the viet-nhu-nguoi skill installed?", "Update the viet-nhu-nguoi skill", "Uninstall the viet-nhu-nguoi skill". If installing fails, take a screenshot and [open an issue](https://github.com/anhnx000/viet-nhu-nguoi-vietnamese-humanizer/issues).

<details>
<summary>Instructions for an AI assistant installing the skill</summary>

The user is not technical, so do all of it yourself and only ask for permission to run commands. Try these in order and stop at the first that works:

1. `npx` is available: run `npx skills add anhnx000/viet-nhu-nguoi-vietnamese-humanizer -g -y`.
2. `git` and `bash` are available (macOS, Linux, WSL): `git clone https://github.com/anhnx000/viet-nhu-nguoi-vietnamese-humanizer.git ~/viet-nhu-nguoi && bash ~/viet-nhu-nguoi/install.sh --copy`.
3. Windows without bash, or no git: download `https://github.com/anhnx000/viet-nhu-nguoi-vietnamese-humanizer/archive/refs/heads/main.zip`, unzip it, and copy the `skills/viet-nhu-nguoi` folder into the agent's user-level skills folder (Claude Code: `~/.claude/skills/viet-nhu-nguoi`, which on Windows is `%USERPROFILE%\.claude\skills\viet-nhu-nguoi`).

Afterwards, check that `SKILL.md` sits in the target folder, tell the user where it was installed, and suggest a new conversation if the skill does not show up. To update, repeat the method you used. For method 2, run `git -C ~/viet-nhu-nguoi pull` and then `bash ~/viet-nhu-nguoi/install.sh --copy --update`. For method 3, delete the old folder before copying the new one. To uninstall, delete the `viet-nhu-nguoi` folder from the skills folder.

</details>

<details>
<summary>Install by hand with plugin, git or npx</summary>

As a plugin, inside Claude Code:

```text
/plugin marketplace add anhnx000/viet-nhu-nguoi-vietnamese-humanizer
/plugin install viet-nhu-nguoi@viet-nhu-nguoi
```

Or clone and run the script. It symlinks the skill into `~/.claude/skills/`, so `git pull` updates it:

```bash
git clone https://github.com/anhnx000/viet-nhu-nguoi-vietnamese-humanizer.git
cd viet-nhu-nguoi-vietnamese-humanizer
bash install.sh                   # symlink
bash install.sh --copy            # or copy, if you want to review each update before installing
bash install.sh --copy --update   # replace an installed copy with the new version
```

If you cloned before 16 November 2026, `git pull` will fail because the history was squashed. Run `git fetch origin && git reset --hard origin/main` once; it discards local edits in that folder.

Other agents (Cursor, Codex, Gemini CLI, OpenCode and more) can use the [skills](https://github.com/vercel-labs/skills) CLI:

```bash
npx skills add anhnx000/viet-nhu-nguoi-vietnamese-humanizer      # current project only
npx skills add anhnx000/viet-nhu-nguoi-vietnamese-humanizer -g   # every project (user level)
```

The command asks which agents to install for. Pass `-a claude-code` (or `-a '*'`) and `-y` to skip the prompts. The skill is only Markdown files, so it runs on whatever model your editor uses.

</details>

## Usage

Talk to it the way you would brief a colleague. There is no syntax to remember.

For the same paragraph, ask “sửa để mình gửi” for a send-ready edit or “chỉ soi giúp” for comments with pattern numbers. The assistant opens the guide for that task.

| You type | What the skill does |
| --- | --- |
| "Làm slide báo cáo tiến độ dự án tuần này để sếp duyệt" (*make this week's progress deck for my boss to approve*) | Asks who is watching, what they must decide, and whether it is presented live or sent to read, then builds the deck |
| "Sửa file bao-cao-q3.pptx cho bớt giọng AI" (*make this deck sound less like AI*) | Reads the text and speaker notes on every slide, fixes titles, bullets and notes |
| "Viết email xin sếp lùi deadline 3 ngày, xưng em" (*email my boss for a three-day extension*) | Writes a short email, request first, with "em"/"anh" kept consistent throughout |
| "Viết tin Teams báo sếp tình trạng 6 ticket" (*Teams update to my boss on six tickets*) plus links | Puts what the boss must do on the first line, one ticket per line, short link names, a few words in bold |
| "Viết bài Facebook kể về dự án của mình, khoảng 300 chữ" (*a 300-word Facebook post about my project*) | Asks for one or two things that really happened, then tells one story, with no section headings |
| "Soi giúp đoạn này chỗ nào giọng AI" (*where does this sound like AI?*) | Lists each spot with the reason and a suggested fix, and rewrites nothing |
| "Rep giúp mình tin anh Khải trong nhóm này" (*reply to Khải in this group for me*) plus the chat log | Replies in the voice you use with Khải, even if you joke around with others in the same group |

For closer results, say who will read it and who you are to them: "to my department head, I'm em" produces a different email from "to a customer, we are chúng tôi". Paste a passage you wrote yourself and the skill picks up your sentence rhythm and favourite words. Give it the real numbers, names and dates, and it asks about whatever is missing. When a phrase feels off, say "mình không nói thế" (*I don't talk like that*) and it adjusts for the rest of the conversation.

When a message has links, a table or bold text, reply "chép" (*copy*). The skill puts it on the clipboard as rich text, ready to paste into Teams (tested on the web app), Outlook or Word (not tested yet). Pasting the raw Markdown into Teams leaves the `**` marks and breaks named links.

To reuse a voice across sessions, ask the assistant to save a Markdown note with the audience and an approved example. Give it the note and the new facts when you draft the next issue. To stop repeating how you address people, ask it to "lưu quy tắc xưng hô vào memory của project" (*save the address rules to project memory*): it writes a table to the assistant's memory, `CLAUDE.md` or `AGENTS.md`, one row per person with their role (senior, peer, junior, customer), the pronoun pair and whether to abbreviate.

Type `/viet-nhu-nguoi` to turn it on for the whole conversation, short replies included. It turns itself on when you ask for an email, message or post that goes out under your name. Text you wrote yourself only gets a light edit. Messages, comments and angry reviews keep their lowercase, abbreviations and bluntness; the skill only strips leftover chatbot lines. The exception is a message to a boss or anyone you address as em: Vietnamese chat shorthand ("ko", "đc", "a", "e") is spelled out. For an important deck, a second assistant that knows nothing about the context reads it and scores it on seven criteria, and you choose which comments to accept.

## Before and after

The scores come from the scanner bundled with the skill, on a 0-100 scale. The more template habits a text has, the higher the score. The texts and `.pptx` files are in [`examples/`](examples).

### Slides

![Slide titles. AI deck, 48/100: seven titles that are all labels. Skill deck, 0/100: each title states a conclusion.](assets/vi-du-slide.en.png)

<details>
<summary>Every title states a conclusion, so a boss skimming four titles knows what to approve.</summary>

The AI deck (48/100) has seven titles, all of them labels: "Digital transformation: a journey of value creation", "Overview", "Challenges", "3 pillars of the solution", "Benefits", "Conclusion", "Thank you".

The skill deck (0/100) has four titles, and reading them in a row gives the whole proposal:

1. Proposal: hire one more QA for Q1 2027
2. Both Q3 releases slipped because we lacked testers
3. One QA costs less than the penalty for each delay
4. Please approve by 30/11 so we can hire in time

The skill edits the `.pptx` file directly: titles, bullets and speaker notes. Both files are in [`examples/`](examples).

</details>

### Emails and reports

![An AI-written email scores 84/100. After the skill, 0/100. With details you supply, a third and more specific version, still 0/100.](assets/vi-du-email.en.png)

<details>
<summary>Clichés go and the meaning stays, from 84 points down to 0.</summary>

*AI draft, roughly: "In today's context, applying AI is not only a trend but also a key factor that elevates business performance. This is proven by many studies showing productivity can increase significantly. In addition, our team proceeded to carry out the deployment of a new system for the purpose of delivering a seamless experience. It makes project management easier, faster and more efficient. Hope this helps!"*

*After the skill: "Our team has moved to the new project management system, so tracking projects is now faster and less work, and customers find it easier to work with us." With details: "Since March we track projects in the new system. Customers check progress themselves instead of messaging us, and the team saves about half a day of reporting each week."*

The scanner flags 17 phrases in the AI draft, the parts marked red. The original has no numbers, so the version after the skill is short and adds none. Supply details and you get the third version. The texts are in [`examples/truoc.md`](examples/truoc.md), [`sau.md`](examples/sau.md) and [`sau-co-chi-tiet.md`](examples/sau-co-chi-tiet.md).

</details>

### A long post

![A long post. Original, 59/100, 1,740 words. Rewrite, 0/100, 373 words.](assets/vi-du-bai-dang.en.png)

<details>
<summary>Each sentence looks fine, yet the post reads as AI because a few sentence shapes repeat from start to finish.</summary>

*The three quoted lines in the image: "To be honest: progress isn't easy." "The hardest part isn't the code, it's choosing what to work on." "I don't need you to be good at kernels. I need you to be patient with logs."*

[The original](examples/bai-dang-truoc.md) has 1,740 words and almost none of the familiar AI vocabulary. The scanner counts ten "not X but Y" sentences, six sentences opening with a label such as "to be honest", and a colon in 19 of 88 sentences, and scores it 59/100. [The rewrite](examples/bai-dang-sau.md) is 373 words, keeps only the invitation to join the project, and adds no facts. The operating-system primer and the statistics are left for other posts.

</details>

### Scanner output

![scan.py run on the AI-written email: 84/100, 17 flags in 110 words, listed by group and line.](assets/vi-du-bo-kiem-tra.png)

<details>
<summary>Every flag comes with its line number. Works on .md, .txt and .pptx files.</summary>

The image shows the output of:

```bash
python3 -I skills/viet-nhu-nguoi/scripts/scan.py examples/truoc.md
```

Flags are grouped, each with its line number and the matched phrase. The score measures template habits, not the probability that AI wrote the text. One flag on its own means little; several groups at once are worth fixing. Options and the fact checker are described below.

</details>

## Vietnamese Humanizer Benchmark

The repo ships a benchmark for AI assistants writing Vietnamese. It checks two things: whether the output reads like a Vietnamese person wrote it, and whether the requester's names, numbers, dates and negations survive. It is rerun whenever the skill changes, and it also runs with the skill off, to show what the model does on its own.

- 255 common cases: 79 edits, 76 new drafts, 42 chat and comment replies in the sender's voice, 35 on the layout of work messages, emails and reports, 13 reviews, three on users complaining about the skill, one question about accusing an author of using AI, plus three summaries, a slide deck, a plain question and one case that must come back word for word.
- 34 held-out cases that are never used to tune the skill, to catch overfitting to the main set.
- 73 prompts that test whether the skill loads on its own when it should, including code, factual and math questions where it must stay out.
- Input files written for the benchmark, with made-up names and numbers. Every case has a reference answer, and that answer must pass all of the case's checks.

Each case runs through `claude -p` or `codex exec` in a temp folder that holds only the skill and the input files. The grader, `evals/check.py`, uses only the Python standard library and counts what can be counted: facts that must survive, invented numbers, leftover stock phrases, length, follow-up questions, blanks left for the user, overlap with the original, which instruction files the assistant opened, and the checker score. Whether the voice sounds natural is read by hand, or judged blind in pairs by another model.

Latest results with the skill on (releases 2.26-2.27, November 2026). The common cases are also used to tune the skill, so read them as a floor, not as a score on unseen prompts:

| Model | Runs per case | Result |
| --- | --- | --- |
| Claude Opus 5.5, common cases | 1 | 86/86 |
| Claude Opus 5.5, held-out cases | 3 | 38/42 runs (35/42 before the grader stopped counting numbers in notes to the user) |
| Claude Sonnet 5.5, common cases | 1 | 77/86 |
| Claude Haiku 5.5, common cases | 3 | 196/261 runs (75%) |

Haiku reads the instructions but often does not follow them; use Sonnet or larger for anything that matters. Release 2.13.0 also ran on Codex and with the skill off:

| Release 2.13.0, medium effort | Runs per case | 63 common cases | 13 held-out cases |
| --- | --- | --- | --- |
| Claude Opus 5.5, with skill | 1 | 60/63 | 10/13 |
| GPT-6.2-sol via Codex, with skill | 1 | 59/63 | 10/13 |
| Claude Sonnet 5, with skill | 3 | 160/189 (85%) | 24/39 (62%) |
| Claude Sonnet 5.5, with skill | 3 | 156/189 (83%) | 26/39 (67%) |
| Claude Sonnet 5.5, no skill | 1 | 36/63 | 2/13 |
| Claude Opus 5.5, no skill | 1 | 33/63 | 2/13 |

Loading: Claude loaded the skill in 68/68 runs where it should and in none of 63 where it shouldn't; Codex in 104/104 and 2/83. The Opus no-skill row reuses answers from the 2.11.0 run, regraded with the current grader; the prompts and input files have not changed since. The table covers the 2.13.0 case set; the three Teams chat cases added in 2.14.0 are reported in [evals/README.md](evals/README.md) (in Vietnamese).

To rerun it (needs Claude Code or the Codex CLI):

```bash
python3 -I evals/run.py evals/results/try --runs 3              # 255 cases, 3 runs each
python3 -I evals/run.py evals/results/try-base --khong-skill    # same cases, skill off
python3 -I evals/check.py evals/results/try                     # grade
```

`--model sonnet` switches the model, `--codex` runs on Codex, `--skill-dir` tests another copy of the skill. Failures, per-case answers and how to read the results are in [evals/README.md](evals/README.md) (Vietnamese).

The instructions are written in Vietnamese. An English translation of them was run on Sonnet 5 and Sonnet 5.5 and scored no better. The checker only counts surface patterns, and plain prose from current models mostly gets past it. Share of pieces scoring 10 or more, on articles not used to tune the rules:

| | 2.20.0 | 2.26.3 |
| --- | --- | --- |
| 1,688 human pieces (VnExpress, before 11/2022) | 6.4% | 6.0% |
| 30 by Opus 5.5 | 0% | 33% |
| 30 by Sonnet 5.5 | 3% | 13% |
| 30 by GPT-6.2 (reasoning effort none) | 0% | 23% |

Tech posts translated from English often score high because they are translationese. `evals/corpus.py` measures the checker on your own texts.

## Signs of AI writing

The skill keeps a growing catalog of AI-writing patterns, each with a before and after example ([full list](skills/viet-nhu-nguoi/references/patterns.md), in Vietnamese). The Vietnamese-only group includes these easy-to-spot patterns:

| Pattern | Example | Becomes |
| --- | --- | --- |
| Calqued passive | được phát triển bởi Google (*was developed by Google*) | Google phát triển (*Google developed*) |
| "This" / "It" openers | Điều này cho phép người dùng... (*This allows users to...*) | name the thing, or drop the subject |
| Nominalisation | Việc áp dụng AI giúp việc quản lý trở nên dễ dàng | Dùng AI thì quản lý dễ hơn |
| Empty verbs | tiến hành thực hiện việc rà soát (*proceed to carry out a review*) | rà soát (*review*) |
| Literal marketing calques | mở khóa tiềm năng (*unlock potential*), trải nghiệm liền mạch (*seamless experience*) | say what it actually does |
| Chains of "của" (*of*) | sự nâng cao của năng suất của nhân viên | nhân viên làm được nhiều hơn |
| Redundant pairs | hiện nay đang trong quá trình (*currently now in the process of*) | đang (*is*) |
| Pronouns of address | "bạn" all the way through a message to your boss; mixing "bạn" and "quý vị" | one pair that fits the relationship |
| English glosses in brackets | hiệu suất (performance) | hiệu suất |

Harder to spot is word-for-word translation: every word is Vietnamese, but the sentence still follows English. Such text opens sentences with "Bạn" (*you*), "Với..." (*With...*) or "Để..., bạn cần..." (*To..., you need...*), hangs "của bạn" (*your*) on nouns, and scatters "một" (*a*), "các" (plural), "đã", "sẽ" (tense markers) everywhere. The skill rewrites it from the idea instead of swapping phrases one by one.

Some patterns only show when counted across the whole text, even after each sentence is fine:

- the "not X but Y" shape, repeated
- sentences that open with a label ("nói gọn", *put briefly*; "nói cho thật:", *to be honest:*)
- every paragraph closing on a line that sounds like a proverb
- colons everywhere, or full stops that chop one thought into several short sentences
- a post split into sections with emoji that ends by asking for comments

Slides have their own group: titles that are only labels, titles that count points ("3 trụ cột", *3 pillars*), exactly three bullets on every slide, speaker notes that read like a memo. Guide: [slides.md](skills/viet-nhu-nguoi/references/slides.md) (in Vietnamese).

For chat replies, icons, laugh style and abbreviations come from up to the last 30 turns the skill can read, and the voice changes with each recipient. Particles such as "à", "nhé", "ạ" must keep what the speaker was doing: asking, requesting or promising. On Teams, messages to peers and juniors abbreviate about half of the words that have a common short form ("ko", "đc", "r", "a", "e"). Messages to a boss, an older colleague, a teacher or a customer spell Vietnamese words out, even if your earlier messages used shorthand. Work acronyms such as MR and API stay. Before writing, the skill rereads your last three messages so the new one does not repeat the same request, as when every message ends in "anh duyệt giúp em nha" (*please approve it for me*). The scanner flags drafts that pile three or four slang words into one message or mix Northern, Central and Southern markers ("giời ơi", "rứa", "nghen") in one sentence. Guides: [chat.md](skills/viet-nhu-nguoi/references/chat.md) and [spoken.md](skills/viet-nhu-nguoi/references/spoken.md) (in Vietnamese).

The remaining groups apply to English as well: false contrasts, one-line punchlines, lists forced to three items, em dashes, inflated significance, vague authorities, decorative bold and emoji, chatbot filler.

The skill leaves alone regional dialect, colloquial speech, Sino-Vietnamese terms used correctly, passives in technical docs, and small words whose removal changes the meaning ("vẫn" *still*, "chưa" *not yet*, "chỉ" *only*, "có thể" *may*).

<a id="scanner-and-fact-checker"></a>

## Pattern lookup, scanner and fact checker

From the repo root, run `python3 -I skills/viet-nhu-nguoi/scripts/patterns.py 46` for entry 46. Use `H` for the slide group, or omit the argument to list headings. The scripts use the Python standard library.

`scan.py` scores a `.md`, `.txt` or `.pptx` file and prints a 0-100 score with every match:

```bash
python3 -I skills/viet-nhu-nguoi/scripts/scan.py file.md
```

| Option | Effect |
| --- | --- |
| `--json` | machine-readable output |
| `--max 30` | exit 1 when the score is above 30, for CI or a pre-commit hook |
| `--meta` | skip quoted material (`>` lines, tables, text in double quotes), for documents that discuss the patterns themselves |
| `--titles` | print only the headings or slide titles, in order |
| `--chat` | the text is a chat reply: also flag bullets, bold, stock politeness, overlong messages |
| `--text` | dump every slide's text and notes from a `.pptx` |

The scanner cannot tell an invented story from a real one. For first-person text it prints one extra line listing personal details that carry a number ("tháng thứ tư", *the fourth month*; "5h15"; "3 công ty", *three companies*) and any quoted speech, so you can check them: these are exactly what a model adds when it writes a post on your behalf. That line does not count toward the score.

`check_facts.py` compares an original with its rewrite (two `.pptx` files work too). It fails if a number, date, time, link or code span was lost or added. Numbers are compared by value, so "1.250" and "1250", or "3 khách" and "ba khách" (*three customers*), count as the same. It warns about missing proper names, spelled-out numbers, weekdays, and dropped qualifiers such as "chưa" (*not yet*), "vẫn" (*still*), "chỉ" (*only*), "có thể" (*may*):

```bash
python3 -I skills/viet-nhu-nguoi/scripts/check_facts.py original.md rewrite.md
```

For a piece the AI wrote from scratch, compare it with your brief. Save the notes or the message you gave the AI to a file and add `--brief`. The script lists what is in the piece but not in your brief: numbers, dates, proper names and quoted speech. Those are the details the AI added, and they need checking before the piece goes out under your name:

```bash
python3 -I skills/viet-nhu-nguoi/scripts/check_facts.py --brief brief.txt draft.md
```

Use `-` for either file to read text from stdin. The checker treats `8h05` and `08:05` as the same time and warns if `5 triệu` (5 million) becomes `5 tỷ` (5 billion). Check who each amount belongs to by hand. Swapping two people's pay can leave both figures intact.

Output for one of the sample files:

```text
$ python3 -I skills/viet-nhu-nguoi/scripts/scan.py examples/truoc.md
Điểm 84/100 (dày đặc): 17 dấu hiệu trong 5 dòng, 110 chữ.
[từ vựng AI (vi)] 3      nâng tầm, trong bối cảnh hiện nay, bên cạnh đó
[động từ rỗng (vi)] 3    tiến hành thực hiện, thực hiện việc, nhằm mục đích
[văn dịch (vi)] 2        được chứng minh bởi, trải nghiệm liền mạch
[danh hóa (vi)] 2        một cách đáng..., trở nên dễ...
["Điều này"/"Nó" mở câu] 2
[đối lập giả] 1          không chỉ là xu hướng mà còn
[thổi phồng] 1           yếu tố then chốt
[uy tín mơ hồ] 1         nhiều nghiên cứu chỉ ra
[lời chatbot] 1          hy vọng những thông tin trên
[chữ đệm dịch dày] 1     145 chữ đệm trên 1.000 chữ
```

## Privacy and limits

The skill does not send your text anywhere except to the AI model your assistant already uses. It is Markdown files plus a few Python scripts with no network calls, no data collection and no account.

The score tells you how many template habits a text has. It cannot tell you whether AI wrote the text, since some people write in a uniform rhythm. Treat a high score as a list of places to reread.

The skill does not promise to get past AI detectors and does not use evasion tricks such as deliberate typos or hidden characters. Please don't use it to do a student's coursework or to impersonate anyone, and don't use the pattern list to conclude that someone used AI.

## Repository layout

```text
skills/viet-nhu-nguoi/
├── SKILL.md                 shared rules and task selection
├── references/
│   ├── draft.md, edit*.md, review.md       draft, revise or review
│   ├── patterns.md                        look up numbered examples
│   ├── layout.md                          layout for Teams messages, email, Word reports
│   ├── gop-y.md                           sending feedback when a result falls short
│   ├── kiem.md                            pick the right “kiểm” compound
│   ├── voice.md, spoken.md                voice samples, dialogue and transcripts
│   ├── vietnamese.md, long-form.md        translated prose and long pieces
│   ├── chat*.md                           replies, group chats and regional voice
│   ├── slides*.md                         draft, check or read-test a deck
│   └── sources.md                         sources and survey of 20 repositories
├── scripts/patterns.py      look up examples by number or group
├── scripts/scan.py          scanner with a 0-100 score
├── scripts/check_facts.py   compares numbers, dates, links, code between two versions
├── scripts/slides.py        reads slide text and notes from .pptx
├── scripts/copy_rich.py     copies a message to the clipboard as rich text
├── scripts/to_docx.py       exports a Word file, with a government-document style
├── LICENSE                  MIT license with a link to the original, copied from the repo root
└── LICENSE-humanizer        MIT license of blader/humanizer
assets/                      banner, link preview image (social.png), example images, a terminal shot of the scanner, the script that redraws them (make_images.py)
examples/                    before/after text and .pptx decks
evals/                       behaviour scenarios for the skill, see evals/README.md
tests/                       python3 -m unittest discover -s tests
```

## Contributing

If you find a Vietnamese AI phrasing the skill misses, or a natural sentence it spoils, open an issue with the sentence and the version you think is right. Pull requests that add a pattern need a before/after example and a test in `tests/test_scan.py`, including a case that must not be flagged.

## Credits

- Wikipedia: [Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) (WikiProject AI Cleanup).
- [blader/humanizer](https://github.com/blader/humanizer), MIT, Copyright (c) 2025 Siqi Chen. The pattern catalog structure is based on it.
- Open-source Vietnamese humanize skills (MIT), used for cross-checking the catalog, while the text here is written independently: [longhang2004/vietnamese-humanizer](https://github.com/longhang2004/vietnamese-humanizer), [andyluu98/vn-humanize](https://github.com/andyluu98/vn-humanize), [cuongducle/viet-humanize](https://github.com/cuongducle/viet-humanize), [pdh372/humanize-vietnamese](https://github.com/pdh372/humanize-vietnamese).
- The slide guidance borrows ideas, rewritten in our own words, from [carnot-tech/jinba-consulting-pptx-skill](https://github.com/carnot-tech/jinba-consulting-pptx-skill) (MIT), [zarazhangrui/frontend-slides](https://github.com/zarazhangrui/frontend-slides) (MIT) and the `doc-coauthoring` skill in [anthropics/skills](https://github.com/anthropics/skills) (Apache 2.0).
- [references/sources.md](skills/viet-nhu-nguoi/references/sources.md) (in Vietnamese) lists every source: articles, books and research on Vietnamese, research on detector reliability, style guides and other skills. It marks which ones the skill builds on directly.

## License

[MIT](LICENSE). You may use, modify, redistribute and sell it. Copies and modified versions only need to keep the LICENSE file, whose copyright line links to the original at https://github.com/anhnx000/viet-nhu-nguoi-vietnamese-humanizer. Text you write with the skill needs no credit.
