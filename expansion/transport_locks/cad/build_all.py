"""Rebuild every part: STEP (for OnShape) and STL (for slicing) in ../3d_models/."""
import corner_lock
import wheel_well

ok = all(m.build() for m in (corner_lock, wheel_well))
print("ALL FIT CHECKS PASSED" if ok else "SOME FIT CHECKS FAILED")
raise SystemExit(0 if ok else 1)
