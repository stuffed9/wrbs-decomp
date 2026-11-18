# TODO post-decomp

We will only focus on this after we get 100% (or near) fully matched decompilation.

## Code clean-up

- **Name the rider bones.** The pose code indexes `PoseSlot.bones` with bare numbers (`slot->bones[8]`), hundreds of times across wrAnim.c, wrAnimData.c, wrRiderPose.c and wrRiderStuntPose.c.
  A `RiderBone` enum (like melee's `Fighter_Part` for `fp->parts[]`) would compile to the same bytes and be easier to read.
  The names would be ours; first find out which bone is which, for example by drawing each bone's `pos` with its index in `wrbs-re` while the rider stands still.
  Known so far: 0 to 5 are the legs (BuildPoseFromAnimWithArmIK) and 8 to 10 are the neck (BuildRegularPose).
  - Other places in the code with seemingly-hardcoded indices can be handled the same
