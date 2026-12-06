# Sequencer Camera Instances

A **Camera Instance** belongs to one Sequencer object binding. Configure it on the Instance track, use sections to choose when it runs, and key its inputs on sibling Parameter tracks.

Start a draft with **+ Track → New Camera Shot** in Sequencer or from the Shot Editor authoring panel. The draft uses the selected sequence context. Set its placement, aim, lens, and targets, then key the inputs you want to animate.

## Reusing shot templates

A **Composable Camera Shot Template Library** lists named Shot Assets. Choose one to copy its framing into a draft. For example, start each conversation with the same over-the-shoulder setup, then adjust the draft for that scene. Those edits stay local to the draft.

Use a Shot Asset reference when the sequence needs to keep a reference to the shared asset. Target bindings and section overrides are local to the sequence.

See [CCS Camera in Sequencer](../tutorials/level-sequence-authoring.md) for the authoring flow and [Shot-Based Keyframing](../tutorials/shot-based-keyframing.md) for Shot setup and target binding.
