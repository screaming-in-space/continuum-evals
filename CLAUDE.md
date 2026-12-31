# CLAUDE.md

## What this workspace is

Model evaluation for Continuum: which local model suits which of Continuum's roles, measured, with the prompt and the
settings beside every number. It holds the runs, their results and the reviews. It holds no engine code.

- **The engine is a sibling,** `../continuum-engine`: the judges, the scorer and the `continuum` Terminal this workspace
  drives. Never edit it from here. What the apparatus lacks goes to an engine session, with the evidence.
- **Everything runs through `/model-eval`** and the `continuum model-eval` verbs it names. A number that didn't come from
  a recorded run isn't a result. A step the skill can't do yet is reported as not built, never done by hand beside it.
- **Old numbers aren't evidence.** Every model, the ones in production included, is measured again under the current
  suite, prompts and engine before it is compared with anything.

## Start

`/model-eval`. With no arguments it lists the models installed in LM Studio and asks which to evaluate.

## Rules

**The machine**
- The card is shared, and it is the user's gaming card. Before any load: read `nvidia-smi`, then take the `gpu` lease
  (`continuum lease take gpu --purpose "..." --minutes <n>`). Release it the moment the work ends, and free the card at
  once when asked.
- Load, unload and warm up only through `continuum models`. One large model on the card at a time. A judge never loads
  beside the model it grades.
- LM Studio and Docker stay as the user left them: never start, stop or restart either unasked.
- Every new load is checked before a long run: memory before and after, a warmup's tokens per second, one answer read.
- No model downloads. No paid API call without the user's yes for that call or batch.
- Never `git commit` or push.

**The measurement**
- A model never judges its own family's output.
- A run records what was sent: the prompt's text and version, every sampler, the thinking control and its budget, the
  load settings, the model file's hash, the engine's build read from the running process, and the commit of the Terminal
  that ran it.
- A model is judged on `adapted`: its maker's samplers, its own thinking control, and room for the role's longest item by its
  own tokenizer. The items, the references, the rubric and the engine are the same for all. Running out of context is the
  setup's fault: nothing is scored until it has more room. A prompt under trial runs as an arm beside production's, never in place of it.
- A judge's verdicts are used only on the axes where its agreement with blind reference grades has been measured.
- What can't be measured is reported as not measured. Never substitute a different test.
- Quote a tail, never a median: p95 and p99 with the count, and p99 only from 200 or more. Every rate comes with its
  counts.

**Reporting**
- Results are files first: each is written in Every Eval Ever format with its prompt and settings, then summarised.
- The first sentence carries information. Plain words, short tables, no praise.

## Where things are

| What | Where |
|---|---|
| The run protocol for a local model, and every role's settings | `../continuum-engine/context/models/LOCAL_LLM.md` and `MODEL_RUNTIME.md`: read both before a session's first load |
| What a role's score out of 100 is made of | `../continuum-engine/context/models/ROLE_EVALUATION.md` |
| The suite's weights, floors and gates | `../continuum-engine/context/models/suites/roles-1.json` |
| The Terminal this workspace runs | `.tools/continuum/`, a build of the engine pinned here (`/model-eval`, *The tool*) |
| A run's plan, ledger and logs | `runs/<run>/` |
| The raw files a test writes: answers, grades, timings | `artifacts/<role>/<model>/<run>/<test>/` |
| A model's manifest, settings, measurements and card | `models/<model>/` |
| Results in Every Eval Ever format | `results/eee/` |
