import LHL.WP.Example
import LHL.WP.WPSoundAndComplete

-- Reuse the upstream fill proof; expose its semantic consequence explicitly.
-- This theorem is about LHL execution, not C/Python source or termination.
open LHL LHL.WP

theorem pilot_safe : Holds Example.spec Example.program :=
  (programProvable_iff_holds Example.spec Example.program).mp Example.fill_ok

#print axioms pilot_safe
