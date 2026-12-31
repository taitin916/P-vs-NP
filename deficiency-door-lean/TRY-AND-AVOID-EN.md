# Try and avoid

## Try

- Run `lean --run DeficiencyDoor.lean` and read the report it
  prints: decision, verified witness, register entries, operations
  against ceiling, deficiency pair, extraction dial, SAT door.
- Change the witness instance in `main` — your own weights and
  target — and rerun. A target no subset reaches returns `none`;
  that `none` is proved exact, not a timeout.
- Declare your own equation first: a `Declaration` with your goal,
  inclination, permitted deficiency, context, and confirmation,
  then `runDoor` under it. Compare reports under two declarations
  for the same instance; the scope is part of the result.
- Extract a door: pick `n` and a target solution count, read
  `extractW n s`, and check the ceiling `n * W` before running
  anything at that register value.
- Break it on purpose: feed `verify` a corrupted witness, or a
  witness from another instance. Exact verification rejects it;
  that rejection is the return road working.
- Read the theorems in order: register soundness, completeness,
  keys pairwise, length bound, operations ceiling, door both
  directions, SAT search bound. Each names what it proves.

## Avoid

- Avoid the undeclared question presented as the whole coverage:
  running `doorSolve` without a declaration and reading the answer
  as scope-free.
- Avoid choosing permitted deficiency after seeing the result.
- Avoid archiving envelopes: store fingerprints of the making,
  and re-verify exactly on return; recognition alone is not
  confirmation.
- Avoid reading the exact count `S` as the predicted count: `S`
  here enumerates; the door law predicts. Keep measured and
  predicted at the same size, labelled.
- Avoid hiding a loss: if your instance returns `none`, or your
  operations approach the ceiling, report that beside the result,
  with the censored fraction at the same size.
