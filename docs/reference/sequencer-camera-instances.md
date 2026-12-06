# Sequencer Camera Instances

A **Camera Instance** is a sequence-bound, configurable CCS camera associated with one Sequencer object binding. Its Instance track owns setup and activation; one or more sections mark the intervals in which that same instance is active. Parameter tracks next to it carry the keyed inputs, rather than creating additional camera instances.

Create a draft from **+ Track -> New Camera Shot** in Sequencer or from the Shot Editor authoring panel. The editor creates a transient draft bound to the selected sequence context; complete the placement, aim, lens, targets, and parameter keys, then save it as a reusable Shot Asset when appropriate.

## Reusing shot templates

`Composable Camera Shot Template Library` assets provide named choices that reference existing Shot Assets. Selecting a template during draft creation copies the Shot data by value. This lets a team standardize establishing shots or coverage patterns without making a new sequence edit the source asset.

Use a template when its initial framing is a starting point. Use a Shot Asset reference when the sequence should deliberately share the same asset. Target bindings and section-local overrides remain sequence-specific in either case.

See [CCS Camera in Sequencer](../tutorials/level-sequence-authoring.md) for the authoring flow and [Shot-Based Keyframing](../tutorials/shot-based-keyframing.md) for Shot setup and target binding.
