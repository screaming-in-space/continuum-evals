# continuum-evals

Which local model suits which of Continuum's roles, measured on one RTX 5090 with the prompt and settings kept beside
every number.

[Continuum](https://github.com/screaming-in-space/continuum-engine) is a context platform: memory for every AI tool, model
and agent. It gives models specific jobs, such as pulling facts out of a document, grading those facts, writing a program and
answering a person. This repository holds the evaluations that choose the model for each job: the plans, the raw answers,
the grades and a card per model. The code that does the measuring lives in the engine.

## Read the results

| To see | Open |
|---|---|
| One model: its scores, speed, settings, strengths and weaknesses | `models/<model>/card.md` |
| Every model and role together, as data | [`models/matrix.json`](models/matrix.json) |
| Every result in [Every Eval Ever](https://github.com/evaleval/every_eval_ever) format | [`results/eee/`](results/eee/) |
| The exact requests, answers and grades behind a score | `artifacts/<role>/<model>/<run>/<test>/` |

Each role is scored out of 100, on quality only. Speed and memory are printed beside the score and never change it.

| On a card | It means |
|---|---|
| **Holds it** | The model that has the role today, which the others are compared with |
| **Take it** | Better than the holder by more than the margin of error |
| **Could take it** | Too close to the holder to call, or there's no holder to compare with |
| **Not for this** | Behind the holder by more than the margin of error, or it failed one of the role's hard limits |
| `*` after a score | Provisional: part of the role isn't measured yet |

[How a score is made](https://github.com/screaming-in-space/continuum-engine/blob/main/context/models/ROLE_EVALUATION.md)
has every weight, floor and limit.

**These aren't results:**
- a card that opens with ``Suite `roles/0` ``: a trial from before the current suite, `roles/1`;
- a run folder holding `STOPPED.md` or `PLAN-ONLY.md`, which says why;
- a test named `smoke`: a quick check that the tools work.

## What is measured

**Quality,** in the roles that can be measured today:

| Role | The job | Graded by |
|---|---|---|
| `extract-prose` | Pull facts from a document | A judge model |
| `extract-code` | Pull facts from source code | A judge model, and naming checks in code |
| `judge-prose-facts` | Grade facts taken from a document | Agreement with blind reference grades |
| `chat` | Answer a person | Automatic checks, then a judge model |
| `write-code` | Write a program, with one try at repairing it | Hidden test cases: 8 tasks in 4 languages |

**Two public tests stand beside the roles,** scored by their authors' rules and never part of a role's score:

| Test | What it asks | Scored by |
|---|---|---|
| IFEval | 541 prompts with instructions to follow exactly | Its own checker: every instruction in a prompt, or it's wrong |
| GPQA Diamond | 198 graduate-level science questions, four choices each | The letter chosen |

Five more roles are defined and not measured yet: `resolve`, `judge-code-facts`, `judge-chat`, `judge-recall` and `judge-code`.
A judging role is also left out for a model whose reference grades hold too few failures to test it. Each plan says what it left
out and why.

**Speed,** from every answer in every role as it streams: the time to the first and last token, tokens a second, how long the
model thinks and how long its response takes. Chat runs with thinking off and on where the model has the switch.

**Durability:** the time a durable workflow adds around a call, against the same call made directly.

## What makes a number count

- **Each model gets settings of its own.** Samplers come from published guidance for that model, and it gets the context and
  thinking room it needs. The questions, references and rubric are the same for every model.
- **No model grades its own family.**
- **Tails, not medians.** Times are given at p95 with the count, and at p99 only from 200 answers or more.
- **Everything sent is recorded:** the prompt and its hash, every sampler, the thinking control, the load settings, the model
  file's SHA-256, the inference engine's build and the commit of the tool.
- **What can't be measured is reported as not measured.** Nothing is swapped for another test.

## Run an evaluation

It runs on Windows 11 with an NVIDIA GPU. You need:
- [LM Studio](https://lmstudio.ai) open, with the models already downloaded;
- `continuum-engine` cloned beside this folder, and the .NET SDK its `global.json` names;
- Node.js and Docker, for `write-code`;
- Continuum's Temporal container running, for durability.

Build the tool once, from this folder. A run refuses a tool that wasn't built from a commit, so build from a clean engine:

```powershell
dotnet build ../continuum-engine/src/Apps/Continuum.Terminal/Continuum.Terminal.csproj --disable-build-servers -o .tools/continuum
```

**With Claude Code:** open a session here and type `/model-eval`. It lists the installed models, asks which to run, shows the
plan for approval, then runs, grades and reports.

**By hand,** from this folder, where `continuum` is `.tools/continuum/continuum.exe`:

| Step | Command | What it does |
|---|---|---|
| 1 | `continuum model-eval list` | Lists the installed models |
| 2 | `continuum model-eval describe <model> --load` | Learns how it thinks and how long an answer takes |
| 3 | `continuum model-eval plan <model>` | Writes the plan and names the run. Loads nothing |
| 4 | `continuum model-eval run <run>` | Loads the model and collects its answers |
| 5 | `continuum model-eval grade <run>` | Loads each judge in turn, then writes the cards and results |
| 6 | `python -I checks/lmstudio.py <run>` | Reads LM Studio's log for warnings, and records the thinking level each result really ran at |
| 7 | `continuum models up --profile system` | Puts back the models Continuum normally uses |

A run takes the whole GPU. If it stops, give the same command again and it does what's left.

## Where things are

| Folder | What it holds |
|---|---|
| `models/<model>/` | The model's description, measurements and card |
| `runs/<run>/` | One run's plan, its progress (`ledger.json`), its logs and LM Studio's warnings (`lmstudio-log.json`) |
| `models/<model>/standard/`, [`results/standard.md`](results/standard.md) | Scores on the public tests, IFEval and GPQA Diamond, and the table of them |
| `standard/` | What runs the public tests. The questions are downloaded, never kept here |
| `checks/` | The check of LM Studio's log, and the thinking level each model runs at |
| `suites/instruments-1-long-thinking.json` | The engine's `instruments-1.json` with room for 32,768 thinking tokens instead of 8,192, for a model the usual cap cuts off, and the recommended settings of models added here: Inkling 2 Mini, NemoChonk and Cascade-3. Given to `describe` and `plan` with `--instruments` |
| `artifacts/<role>/<model>/<run>/<test>/` | The raw answers and grades. A run is named for its date and its number that day, such as `20261231-1` |
| `artifacts/model-quality/`, `artifacts/facts/`, `artifacts/benchmarks/`, `runs/20261231-1/code/` | Run `20261231-1` alone, the Nano's first, made before that layout and kept in the older folders |
| `results/eee/` | Every result in Every Eval Ever format |
| [`CLAUDE.md`](CLAUDE.md) | The rules an agent works under here |
| [`.claude/skills/model-eval/`](.claude/skills/model-eval/SKILL.md) | The full procedure, step by step |

**Not in git:**
- `.tools/`, the built tool;
- `artifacts/model-hashes.json`, this machine's cache of model file hashes. Each model's own hash is in its `model.json`;
- `runs/<run>/cases/`, the hidden test cases for `write-code`: 84 MB a run, and identical every time. To write them again:

  ```powershell
  node ../continuum-engine/context/experiments/code-generation/harness/cases.mjs runs/<run>/cases
  ```

- `runs/<run>/work/`, where those programs are compiled and run.
