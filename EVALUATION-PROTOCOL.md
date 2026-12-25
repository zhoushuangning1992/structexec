# StructExec v1.0.0 Evaluation Protocol

The frozen release contains 24 tasks, one public input per task, and one
optional private case bank held by the evaluator.

For each task, a model submits one Python 3.12 program. The evaluator runs it
on the public input and returns the program's own execution record. The model
may keep the first program or submit one revision. The first and final
programs are then run on the same five private cases. No reference answers or
private feedback are returned to the model.

Each task score is `25 * first_pass_rate + 45 * final_pass_rate + 30 * final_all_pass`,
where the rates are fractions over the five private cases. Tasks are averaged
with equal weight. Every run records the task, case, source hash, input hash,
execution status, wall time, stdout, stderr, and score fields.

Run the public demonstration with:

```sh
python3 harness.py run \
  --task F-L3 \
  --case F-L3 \
  --source example/solve_F_L3.py \
  --output /tmp/structexec-f-l3
```

Freeze the release manifest with:

```sh
python3 harness.py freeze
```

The public release does not contain private cases. A private case directory
contains `input.json`, `reference.json`, and may contain a task-specific
`grader.py` when generic recursive comparison is insufficient.
