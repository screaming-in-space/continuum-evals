---
name: model-eval
description: Evaluate local LM Studio models whole - quality in Continuum's roles, speed from every answer's own tokens (first, last, pace, thinking, response), thinking on and off where the model has the switch, and what Continuum's durability adds. With no arguments it lists the installed models, each with its quantisation and whether it is stock weights or a variant, and asks which to run. With models named it plans, runs, grades and reports them. Every result is an Every Eval Ever document carrying its prompt and settings, then a card and a review per model.
argument-hint: "[model-id ...] [--roles <role,...>] [--resume <run>] | --smoke [model-id]"
disable-model-invocation: true
---

# /model-eval: a model's whole evaluation

One run takes the chosen models through every role Continuum gives a model, times every answer as its tokens arrive, and
measures what Continuum's durability adds around a call. Settings are written beside each
result, and the run ends in a review of what each model should be used for. `CLAUDE.md` holds the rules that apply throughout; this file
is the order of work.

**Three rules of this skill:**
- **Only verbs.** Every step below names the command that does it. What a verb can't do is reported as a request to the
  engine (`../continuum-engine`). Never write a script to stand in for it. Two scripts are kept here on
  purpose: `checks/lmstudio.py` reads LM Studio's log, which the engine doesn't, and `standard/standard.py` runs the public tests.
- **Nothing is scored or timed for the record before the plan is approved.** Before that the card is touched once, in stage 1,
  for a minute or two a model, to learn what the plan needs: how it thinks and how long an answer takes.
- **A run is a folder,** `runs/<run>/`, named `<yyyyMMdd>-<n>`. Everything the run decides or produces is a file in it, so
  a stopped run resumes from its files and never from memory.

Commands are run from this workspace's root as `.tools/continuum/continuum.exe <args> --headless`, written below as
`continuum <args>`.

## The tool

`.tools/continuum/` is a build of the engine's Terminal pinned here, and `BUILD.txt` in it says which commit. The Terminal
installed on the machine is not used: it changes under a run, and it may be older than the engine.

1. Read `.tools/continuum/BUILD.txt` and `git -C ../continuum-engine log -1 --format=%h`. Say both.
2. If the build is missing, or the user asks for a newer one, build it, and only when no run is in flight and no engine
   session is building (ask the user if unsure):

   ```
   dotnet build ../continuum-engine/src/Apps/Continuum.Terminal/Continuum.Terminal.csproj --disable-build-servers -o .tools/continuum
   ```

   Then rewrite `BUILD.txt`: the engine's commit, whether its tree was clean, and the time.
3. A run records the build it used. Two runs on different builds are compared only after reading what changed between them.

## Quick test: `/model-eval --smoke [model-id]`

One small model, one role, automatic checks only, under a minute of model time. It proves this workspace can load a
model, send it a battery with the settings on the wire, score the answers, and write the result as a card and an Every
Eval Ever document. Run it before a first real run, and after the tool is rebuilt. **First run from this workspace
2026-12-29, 23:51: every step below passed.**

- **The model:** the one named, else the smallest installed language model that holds a role (today the Nano, 2.8 GB).
- **The role:** `chat`, on the `chat-v2` battery: 60 questions, 49 with an automatic check. No judge is loaded.

1. LM Studio must be open. If it isn't, stop and ask the user to open it: never start it.
2. `nvidia-smi --query-gpu=memory.used,memory.total --format=csv,noheader`, then
   `continuum lease take gpu --purpose "model-eval quick test: <id>" --minutes 15`.
3. `continuum models up --model <id>`, which must end in `OK ... (as requested)`. Read `nvidia-smi` again, then
   `continuum models warmup`.
4. Answer, with one candidate and one seed. The samplers are the maker's, from the model list's evidence line; where the
   file records none, the role's production settings in `MODEL_RUNTIME.md` (the Nano: `t=0.6;p=0.95;k=0`). Never
   temperature 0: the grid refuses it. **Leave `m=` out:** a min-p value is a second candidate with top-p 1, not a setting
   of the first, and doubles the run.

   ```
   continuum model-quality answer --battery chat-v2 --instances <id> --grid "t=<temp>;p=<top_p>;k=<top_k>;think=off"
     --seeds 42 --max-output 8192 --run artifacts/chat/<model>/<yyyyMMdd>/smoke --role chat
   ```

   It refuses to start when the commit, the engine, the weights and their hash, the context or the slots can't be read,
   and it ends by naming the Every Eval Ever document it wrote. The raw answers are in
   the folder `--run` names; `<model>` is the model's folder name in `models/`.
5. `continuum model-quality checks --run artifacts/chat/<model>/<yyyyMMdd>/smoke`: the checks passed, and time at p95 and p99 with the count.
6. Read the first line of the run's `answers.jsonl`: every sampler is in `requestBody`, `responseModel` is the id asked
   for, and `timing` says when its tokens came. The engine build is in `run.json`, under `provenance`: a streamed answer doesn't name it. If the first
   two are wrong, the test failed, whatever the checks say.
7. Score it, naming the candidate by the label the run printed:

   ```
   continuum model-eval collect chat <id> --configuration base --run artifacts/chat/<model>/<yyyyMMdd>/smoke --sampling <label>
   continuum model-eval card <id>
   ```

8. Put back what was loaded before step 3 (`continuum models up --profile <profile>`), warm it up, and
   `continuum lease release gpu`.

**Report:** the model and its file, the build of the tool, the engine build, checks passed of 49, p95 and p99 with the
count, what was on the wire, the card's row, and the paths of the card and the Every Eval Ever document. Then say what the
quick test does not give: no judged score, so only half the chat role's weight is measured and its score is provisional.

**For comparison,** the Nano without thinking: 36 of 49 on LM Studio's CUDA 13 engine 2.90.0 (2026-12-29), and 36 of 49 on
2.91.0 from this workspace, twice (2026-12-29 23:51 and 2026-12-30 00:27, the second on the tool built from `a68ac3c6`):
all 60 answers identical between the two, p95 2,544 to 2,588 ms of 60 answers, the card's row 73.5, provisional, 60.9 to
84.8. At the same seed, settings and engine the answers should not change: if they do, find out why before anything else.
A different engine build is a different measurement: say which this run was on.

## 0. Choose the models

Arguments: `$ARGUMENTS`. **With no model named:**

1. List what is installed. This reads LM Studio's folder and each file's header; LM Studio needn't be open.

   ```
   continuum model-eval list
   continuum model-eval list --json
   ```

   Show the first command's table and evidence lines as printed. Never retype or shorten them: the breakdown (publisher,
   quantisation and parts, size, stock weights or a variant or base not recorded, role today, last card) is what the user
   chooses by.
2. Ask which to evaluate, with AskUserQuestion, from the JSON:
   - one question per model family, `multiSelect: true`, two to four options each, at most four questions. A family of
     one joins the smallest other group;
   - an option's label is the model's derived id. Its description is the publisher, the quantisation, the size, the kind
     in the verb's words, the role it holds today and its last card's date;
   - embedding models are listed in the table and not offered: no role measures them yet. A virtual model is not offered
     apart from the model it wraps; it is how a request reaches that model's thinking control.
3. Ask the scope in the same call when it fits in four questions, else in a second:
   - **roles:** every role (the default), or only roles the model has no card for, or ones the user names;

   Prompts are production's: a draft can't be run beside them yet.
4. **The baseline is not a choice.** `plan` adds each role's incumbent unless its measurement is already under this suite version,
   these items, this judge and this engine build. Say which it added.

**With models named,** check each against the list and stop on a name that isn't installed. `--resume <run>` runs
`continuum model-eval run <run>`, then `grade <run>`: each does what its ledger says is left.

## The stages after choosing

Run from this workspace's root, every command finds its own folders: the suite in `../continuum-engine`, the cards in `models/`, the
runs in `runs/`, the reports in `results/eee/`. What each test wrote is in `artifacts/<role>/<model>/<run>/<test>/`.

| # | Stage | Command |
|---|---|---|
| 1 | Describe | `continuum model-eval describe <model> ... [--load]` |
| 2 | Plan | `continuum model-eval plan <model> ... [--name <run>] [--roles a,b,durability] [--durability-runs <n>] [--without-incumbents]` |
| 3 to 4 | Preflight and run | `continuum model-eval run <run>` |
| 5 to 7 | Grade, score, report | `continuum model-eval grade <run>` |
| 7, after every grade | Check LM Studio's log | `python -I checks/lmstudio.py <run>` |
| 7, after the grade | Standard tests | `.tools/standard/venv/Scripts/python -I standard/standard.py run <model> <run>` |
| 8 | Review | from the cards and `results/standard.md` |
| 9 | Restore | `continuum models up --profile system` |

**1. Describe.** A manifest a model, `models/<slug>/model.json`. A model new to this machine takes a minute to hash. Its table says how
the model thinks and how long one answer takes. Where either is missing, run it again for those models with `--load`: it loads each
one as an evaluation would, asks three short questions and times one whole answer to each of three prompts, then the `system` profile goes
back (stage 9). The user choosing the models is the yes for this. Look at `nvidia-smi` first: a card in use for a game waits, and
exit 3 says who holds the lease. Without it nothing can be planned with thinking on and off, and the plan has no times.

**2. Plan.** Loads nothing. It writes `runs/<run>/plan.json` and prints what would run: each model, role and configuration, the
items, the judge, the order of loads, what each part adds in time, what was left out and why. By default that is everything:
- **every role,** under what each model needs to do its work (`adapted`), and chat with thinking on as well as off. The questions,
  the references and the rubric are the same for all; the samplers, the thinking and the room are the model's own, worked out from
  what stage 1 measured, and each row says what it was given;
- **speed,** which needs no run of its own: every answer in every role is timed as it streams, chat's 60 questions with thinking off
  and on;
- **`durability`:** a short prompt and a long document, each asked 40 times directly and 40 times inside a durable workflow, its answer
  stopped at 256 tokens. The Nano alone is asked 200 times, for a p99: what durability adds doesn't change with the model. It has no
  score and stands beside them on the card.

A role's holder is added when it has no measurement to compare with; `--without-incumbents` leaves it out, for a run of the named models alone. A time comes from an earlier run of the same work, or, marked
"about", from the answers stage 1 timed; "never timed" means nobody knows, so don't guess one.

Models run in the order they're named. `--durability-runs 200` gives every model a durability p99: only when the user asks for it.

Show the plan as printed, then ask for approval with AskUserQuestion: run it, change it (fewer roles or models), or
stop. **Nothing is loaded before the
answer.** Warnings marked with a cross come first: a tool that isn't a commit's build refuses every run.

**3 to 4. Run.** Read `../continuum-engine/context/models/LOCAL_LLM.md` and `MODEL_RUNTIME.md` first, whole. Then start it in the
background: it can take hours. It takes the `gpu` lease itself, loads one model at a time, checks each before its work, and
writes `runs/<run>/ledger.json` after every step. Read the ledger to say how far it is; never estimate.
- **Exit 3:** someone else holds the card, and nothing failed. Say who, and run the same command again when it's free.
- **Durability needs Temporal,** which the stack's container gives even with the hosts down, and an LM Studio nobody else is asking.
- **"Ran out of context"** in `grade` is our setup and not the model: nothing was scored for it. Report it as a request to the engine
  for more room in that role, and never as a result.
- **To stop a run,** use Ctrl+C, which ends the step it's in. A process killed outright leaves its step asking the model for
  answers: see that no `continuum.exe` of the run is left before carrying on.
- **Exit 2:** some steps lost items or failed. The table says which and why. Grade what has results. `--retry` runs failed steps
  again; do that once the cause is known, never as a guess.
- **Stopped, or the machine restarted:** the same command does what is left.
- **The card is wanted back:** stop the command. The step it was in is done again next time.

**5 to 7. Grade.** The same, for the judges, each alone on the card. It then writes every measurement, rebuilds every card and the
matrix, and has written each report to `results/eee/`. Read the cards it names.

**7. Check LM Studio's log,** after every `grade` or `card`, which rewrite the cards without it. LM Studio changes or drops a setting
and says so only in its own log. The check reads the log for the run's own steps, writes `runs/<run>/lmstudio-log.json`, and puts the
thinking level each result really ran at beside what was asked, in `models/` and `results/eee/`.
- **Exit 1:** read each `PROBLEM` line before the review. A warning or error nobody has explained may mean the results aren't what they
  say. Find out what it did to the answers, and report it with them.
- **A new model** is added to `checks/thinking.json` first, from its own chat template: what it runs at when asked for thinking on, and off.

**7. Standard tests,** for every model, once its run is graded: IFEval whole (541 prompts) and GPQA Diamond (198 questions), scored by their
authors' rules. It takes the chat test's samplers for the model, thinking on with room for 32,768 tokens, so the model needs a chat
measurement first. It takes the `gpu` lease itself and gives it back.
- **A new machine, or a model's first time:** `standard.py fetch`, then `selftest`. Then `run <model> <run> --limit 5`, and read the five
  answers before the whole set.
- **Scores** go to `models/<model>/standard/` and the table `results/standard.md`. They're never part of a role's score.
- **GPQA's questions are never committed, quoted or published,** nor the answers to them: its authors ask it. `artifacts/gpqa-diamond/` is ignored.
- **Beside a maker's own score,** say what differed: the quantisation, the thinking room, one pass and not an average, and the prompt.

**9. Restore,** always, whether or not it finished: `continuum models up --profile system`, `continuum models warmup`, and
`continuum lease list` to see that `gpu` is free.

**What it can't measure yet.** `plan` says so each time, in words: four of the suite's ten roles have no collector (`resolve`,
`judge-chat`, `judge-recall`, `judge-code`), and a judge is left out where its blind reference holds too few failures to score one.
A prompt under review can't be run beside production's yet. Report these as not measured. Never substitute another test.

## What a run must leave behind

For every model, role, configuration and prompt arm:
- the prompt as sent, with its version and hash, and the schema's version;
- every sampler as resolved, the request as it went on the wire, the thinking control with its value and budget;
- the id asked for and the model that answered, the model file's hash, the load settings, the engine's build, the
  Terminal's commit;
- the item set's name and hash, every item counted: graded, skipped, lost, and why;
- the judge's model, rubric and settings, and its measured agreement with blind reference grades on each axis;
- the result as an Every Eval Ever document in `results/eee/`, and the measurement it was written from in
  `models/<model>/measurements/`;
- for every answer, when its first and last tokens came, its pace, and how long it thought and then answered, in the run's own files and
  on its row in the Every Eval Ever document;
- what LM Studio warned of during the run, in `runs/<run>/lmstudio-log.json`, with nothing unexplained;
- for durability, each prompt's record in `artifacts/durability/<model>/<run>/<configuration>/<prompt>/`, its Every Eval Ever
  document, and `models/<model>/durability/<configuration>.json`.

A result missing any of these is reported as incomplete, with what is missing.

## What the review says

For each model, in this order, from the card and nothing else:
1. one line: what it should be used for, or that nothing measured says to use it;
2. each role: the score out of 100 with its interval, the configuration, the verdict against the incumbent on the same
   items, and the cost beside it (p95 and p99 with counts, memory);
3. speed, from the card's own table, chat's rows first, thinking and not: the first token, the last token, tokens a second, how long it
   thinks and how long its response takes, at p95 or, where the card says so, the slowest of how many; then what durability adds at p95,
   with its runs. Never a median;
4. strengths and weaknesses, each with the count behind it. Doing as well with less is one: say what each model needed for the role
   (context, longest answer, thinking, memory, time an item at p95) beside the incumbent's. Where many answers used all their
   thinking room, say so: more might have changed them;
5. what was not measured, and why. **Draw no conclusion from a thinking level:** LM Studio gives most of these models on and off only, so
   no level was compared with another. Say on or off, and name the level it ran at only as a setting. A model that can't stop thinking has
   no score without it: compare it with the others' thinking rows, and say so;
6. the settings to load it with in LM Studio for the roles it suits.
