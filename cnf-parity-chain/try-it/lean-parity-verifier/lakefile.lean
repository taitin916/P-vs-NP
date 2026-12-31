import Lake
open Lake DSL

package «parity-verifier» where
  version := v!"0.1.0"

lean_lib «ParityVerifier» where
  roots := #[`ParityVerifier]

@[default_target]
lean_exe «paritycheck» where
  root := `Main
