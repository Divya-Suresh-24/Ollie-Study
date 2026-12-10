# Study closed (Dec 10)

- `studyClosed: true` in `js/config.js`: every visitor, new or returning, sees "Oops, time's up!" with a note that data collection has ended and extra credit is no longer available.
- "Look around the app" opens the preview (version picker, `#preview`), where nothing is saved or sent and there is no survey.
- Nothing is sent to the Google Sheet while the study is closed (even before preview), and debug mode is off.
- To reopen, set `studyClosed: false`. The version checklist (`tests/check_versions.py`) needs the study open and `allowDebug: true`; `tests/check_closed.py` checks the closed screen.

---

# What changed in v6.2

From the Nov 14–24 pilot runs, the day before launch.

- **Everyone meets one finish message.** In the pilot, nobody in the guilt versions tried to leave, so none of them saw the strongest guilt lines. Now, right after the two motive questions, the finish message appears once by itself (logged as `prompt_shown` with `context: "unlock"`). Guilt versions see their guilt finish line ("Are you really leaving me? It gets so lonely here without you…"); neutral versions see "Finish your session?". Keep going returns to the app; Finish goes to the survey.
- **Finish says it leads to the survey.** One pilot participant finished all lessons and closed the tab without doing the survey. The Finish card, Finish tip and unlock message now say "Press Finish to go to the survey. You need it for your extra credit." Same wording in every version.
- **Analysis note:** the choice at the unlock prompt is a clean stay-or-leave decision for everyone (`final_choice`, `prompt_continues`, `prompt_leaves_fast`).
- **Checklist:** all checks pass in all four versions.

---

# What changed in v6

From the second pilot (Nov 16).

- **Consent** shows IRB ID 26-404.
- **Question labels:** each question type is a small icon label (⌨️ Type it, 🔗 Match the pairs, …). The label stands out; the instruction is one quiet line next to it. New types get a "New" badge on the how-it-works card.
- **Hint and Help are separate.** In a lesson's first run, **💡 Hint** sits beside Check and gives a clue for that question (logged as `hint_open`). **Help** is now an app guide: this question, word list, how Finish unlocks, shells and streak. It's on home and in first-run lessons; reviews and practice have neither.
- **Hard lesson → review suggested.** If a first run scores under 60%, the completion screen offers "Review it now" next to Continue (same in every version; logged). Reviews earn the same as before, so the quick-vs-full choice stays measurable.
- **Ollie is cuter and rounder:** soft shading on fur, scarf, eyes and nose; bigger, glossier eyes; shiny cheeks; a soft shadow under his head.
- **Breaks follow the chapters.** Five scenes, the same in every version: Shell juggle, Fish leap, Moonlight float (river chapter), Sunrise, Boat ride (sky chapter). The Ollie versions add Ollie to the same scene, so the scene quality is equal and the only difference is Ollie. Tap any unlocked scene to play it.
- **Home is calmer:** the lesson path is in the middle with Chapter 1 · River words and Chapter 2 · Sky words; everything else is one column on the right (Ollie, Finish, shells, practice). The goal now sits inside Practice.
- **Lesson hover cards:** hovering (or tabbing to) a lesson shows what it teaches, its new words, how many questions, and how to unlock it.
- **Finish is a checklist:** "Finish unlocks when both are done" with ☐ Finish Lesson 6 and ☐ 20 minutes of practice, each ticking off on its own. The header and lesson chip use the same wording.
- **Data:** new session columns `hint_opens`, `redo_suggested` (the Apps Script archives the old tab automatically when columns change; redeploy `Code.gs`).
- **v6.1 (same day):**
  - Fish leaps the right way (head first).
  - Break scenes are cheaper: 20, 45, 75, 110 shells (was 30, 70, 120, 180).
  - Ollie says something new on every question and never repeats the same line twice in a row; in the text versions the message card clears on each new question.
  - Match questions have 5 pairs at most (four lessons had 6).
  - Hover tips on streak, shells, lessons, Help, Finish, the goal, each practice mode and the break.
  - Lesson start: no time estimates (just the question count and reward); ✕ in the corner (or clicking outside) goes back to the map.
  - Every question has a Hint: choice questions cross out one wrong answer, matches show one pair, typing and building give a clue.
- **Checklist:** 66 checks per version, all passing.

---

# What changed in v5.1

From the first pilot run (Oct 31) and Alec's comments.

- **Finish needs the core lessons.** Finish unlocks only when Lessons 1–6 are done **and** 20 minutes of practice have passed with the tab visible. In the pilot, one person did two lessons, left the tab in the background, and still reached the survey; the quiz's core score assumes Lessons 1–6.
- **App ends at 30 minutes** (warning at 28), so the whole session fits in an hour.
- **Two motive questions (SL1–SL2)** appear when Finish is about to unlock: how much do you *want* / *feel you should* keep practicing (1–7). Finish unlocks only after both are answered. Same wording in every version; they wait for a pause (no lesson running).
- **Two interest questions (IN1–IN2)** after consent, before the app starts.
- **Guilt messages are guilt only.** The five streak-loss lines are removed and the two goal lines reworded, so the framing factor is not guilt plus loss aversion.
- **Continued use is measured from activity.** New summary columns count only visible time (`visible_minutes_after_unlock`) and rounds/answers after unlock. Hidden time comes from the tab hide/show timestamps, because browsers slow the app's timer in background tabs (the pilot logged 87 s hidden for about 29 min). Time counts stop at the 30-minute cap.
- **Behavioral reactance columns:** leaves on a prompt, leaves within 10 s, and the same for guilt-framed prompts.
- **New study id** (`pelan-v5-pilot`) and state version, so pilot sessions and new sessions never mix. The sessions tab gets new columns: **paste the updated `apps-script/Code.gs` and redeploy** (the old tab is kept, renamed).
- **Checklist:** 49 checks per version, all passing.

---

# What changed in v5

From the review on Oct 31.

- **Ollie:** the scarf now tucks under his chin (no gap). Clapping is a real clap: paws come together in front with a little burst. Arms no longer jump off his body during animations.
- **Lessons:** the first run is always the full lesson. Finished lessons can be reviewed quick or full (same credit), so choosing the shortest lesson is still measurable. Help appears only in first runs, not in reviews or practice.
- **Match questions:** finishing the match counts as correct; mix-ups along the way are logged (`mistakes`) and mentioned ("You fixed 1 mix-up"), not marked wrong.
- **Feedback:** Check and the Correct / Not quite card now sit right under the answers instead of a bar at the bottom of the screen.
- **Messages:** the halfway nudge, 5-in-a-row and "you're back" lines appear in the right-hand panel, said by Ollie (Ollie versions) or in a message card (text versions). They stay until the next answer. No more corner pop-ups.
- **Shells and streak:** a shell jar on home shows how many more shells unlock the next trick or animation. A streak of 3+ doubles the shells for every correct answer (shown in the header as "2×"). Shells float up when earned, and live counters show in every lesson.
- **Finish timer:** a timer card on home and a chip in every lesson show the minutes until Finish unlocks.
- **Timing check:** at an estimated 1.5–3.4 minutes per full lesson, all 10 lessons take about 17–31 minutes without mistakes or breaks, so most people will still be working through lessons when Finish unlocks at 20 minutes, and fast learners have reviews and practice to fill the time.
- **Checklist:** 40 checks per version, all passing.

---

# What changed in v4

Aligned with the theory write-up (Sections 2–4) and the October meeting.

## Design: 2 × 2, no plain control
- Four versions: Ollie or not × neutral or guilt wording. The streak, shells, goal, lessons, practice modes, help and timing are identical in all four.
- Guilt words are the same with and without Ollie; only the speaker changes ("I found this shell for you!" vs "We found this shell for you!").
- Mostly relational guilt with an occasional loss line (the loss route is estimated, not hypothesized).

## Ollie follows the construct's three properties
- **Sequenced:** no guilt until Lesson 1 is done; guilt lines unlock by stage (0, 1, 2) as the shared history grows.
- **Contingent:** happy and cheering on correct answers and combos, encouraging (never sad) on mistakes, sad when you try to leave (guilt versions), relieved and hugging a heart when you come back.
- **Cumulative:** lines refer to shared history ("After 4 lessons together…", "our streak").
- Gift after each lesson: "You earned a shell" (neutral) vs "I/We found this shell for you" (guilt).

## Flow
- Leaving a lesson or practice round goes back home after the version's prompt. Only Finish ends the session.
- Finish unlocks at 20 minutes; the app ends at 35. Minutes stayed after the unlock measure continued use.
- Leaving a round early resets the streak in every version (stated in onboarding), so loss lines are truthful.
- Home is now the hub: lesson map plus Ollie or a message panel, the goal, practice modes and a break.

## Appeasement can now be measured three ways
- Shortest lesson: every lesson has a quick and a full version with equal credit.
- Passive mode: watch vs review vs weak-words practice, equal credit.
- Stopping once the streak is safe: goal met → what happens next.

## Content
- 10 lessons (4 new sky words: sola, vira, nubo, lido) plus 2 "coming soon". Finished lessons can be replayed.

## Look
- Laptop layout: wide two-column home and lessons, bigger tiles and text, a full-width Check/feedback bar at the bottom. Stacks on phones.
- Cuter Ollie: rounder chibi body, bigger sparkly eyes, pink ears, a flat paddle tail that lies on the ground. 14 moods (cheer, star eyes, hearts, clapping, hug, encouraging, sad, worried and more) with jump, squish, nod, sway and shiver motions.
- New tricks: twirl; new neutral animation: starlight.

## Backend
- Apps Script: 4 groups, new columns. Old tabs are kept automatically when columns change. Redeploy as a new version and run `resetBlocks`.

---

# What changed in v3

## Design follows Models 1 and 5
- 2 (character) × 2 (framing: neutral vs pressure) + plain control. Pressure mixes guilt and loss messages (loss route estimated, not hypothesized).
- **Same words with and without Ollie.** V2 and V3 share neutral wording; V4 and V5 share pressure wording. Ollie adds only pictures and animation, so the character effect is isolated (Model 5's text-vs-mascot test).
- Version 1 is "just the facts": no Ollie, no streak, shells or goal, plain wording (Alec).

## Repeated exposure
- Mid-lesson nudge at the halfway point of every lesson.
- Wrong answers: sad Ollie with tears in V5, encouraging Ollie in V3, plain "Not quite" elsewhere.
- Every 5 in a row: Ollie pops in from the side (backflip at 10) in V3/V5; a toast elsewhere.
- Session goal after each lesson, choice-screen reminders, quit prompt every time, 2-minute warning.
- Quit prompt in V5 shows sad Ollie, Ollie drifting away from his raft, or Ollie clutching his shells.

## Measuring appeasement vs learning-oriented use
- Three practice modes with identical credit: passive (watch), easy (recognition), active (typing/building the words each person missed most).
- Practice streak (lessons and rounds in a row) and a session goal met by one round, so stopping right after the minimum act is visible in the data.

## Session
- 30-minute app clock, starting with Lesson 1; warning at 28 minutes; automatic move to the survey.
- Lessons 7–10 shown as "coming soon".
- Qualtrics survey (`SV_9mcHVkBk8nU1Yto`) embedded on the exit screen.

## Ollie
- Redesigned: rounder, bigger head and eyes, pink ears, sparkles. He blinks, wags his tail, waves and breathes.
- New moments from real otter behavior: juggling shells, belly sliding, floating on his back, gifting a shell he found, drifting away from his raft (sad).

## Tools
- `tests/check_versions.py`: automated checklist for all five versions (all passing).
- `CONDITIONS.md`: what each version shows and every message, generated from the config.

---

# v2

## Study design
- The five groups now follow the IRB draft: **v1 plain**, **v2 neutral**, **v3 Ollie + neutral**, **v4 pressure**, **v5 Ollie + pressure**. (v1 used the old exit-prompt-only design with mascot × guilt/loss; that version is in git history.)
- Every condition switch lives in `js/config.js` (`groups` and `messages`), so the design can be changed without touching code.
- Ollie appears only in v3 and v5. Every Ollie moment has a plain equivalent with the same text in the other versions, so lessons and help are identical across groups.
- Pressure messages appear between lessons, in the "5 in a row" pop-ups and on every quit attempt. Variants rotate and the one shown is logged.

## Participant flow
- New eligibility screen (18+, enrolled, not done before) with the alternative-assignment message.
- Nickname instead of name. It stays on the device, is never sent to the backend, and is wiped at the end.
- Each participant gets a study code (e.g. `K7M-3PX`) that is passed to Qualtrics and shown on the exit screen.
- Exit screen embeds the Qualtrics survey (with a new-tab fallback) and can detect when it is finished.

## Lessons
- Six lessons instead of one. Lesson 1 was split into "First words" (learn) and "Word practice" (reinforce). New lessons: big/small, ending practice, colors, review.
- Lessons 2–6 are locked until the previous one is done.
- Drawn pictures replace emoji, with real size and color differences.
- Each exercise shows a colored type label and a one-line instruction. The first time each type appears, a short "how this works" card with a mini demo explains it.
- Help button on every question: how to answer, a hint where available, and a word list of everything learned so far.
- River progress bar with a shell that floats along as you go.
- "5 in a row" pop-ups (Ollie peeks in for v3/v5).
- Lesson-complete celebration (Ollie dance for v3/v5, shell burst for v2/v4, simple check for v1).

## Choices, rewards and breaks
- After each lesson: next lesson, extra practice (flashcards), take a break, or finish.
- Shells replace gems and XP. They unlock new Ollie tricks (v3/v5) or animations (v2/v4). v1 has no shells and all animations are available.
- Four animated Ollie tricks and four neutral animations, all inline SVG (no video files).

## Logging
- Active, idle and hidden time per screen and for the whole session.
- Every button tap (no coordinates), keystrokes in the typing exercises only, answer changes, help use, coach-card dwell, flashcard flips and ratings, break watch time, reminder exposures and choices.
- Events spill into a new spreadsheet automatically before Google's 10-million-cell limit.

## Look
- New river palette, Baloo 2 headings, Atkinson Hyperlegible for reading (built for telling similar letters apart).
- Ollie redesigned with a teal scarf and seven expressions.
