# Camera Auto-Director

Use a **Camera Auto-Director** to choose a gameplay camera from the player's state. For example, let a running character switch to a wider view, let an input tag take priority over running, and return to the follow camera when both conditions clear. The component evaluates the rules and activates the winning camera. The [context's Director](concepts/evaluation-tree.md#the-director) handles the blend.

## Set up three rules

1. [Configure the player camera manager](../getting-started/enabling-plugin.md). Prepare follow, sprint and close-up [Camera Type Assets](authoring-camera-types.md). Expose an Actor input named `PivotActor` on each camera that needs the player as its pivot.
2. In the Content Browser choose **Composable Camera System → Camera Auto-Director**. Leave **Context Policy** at **Base / Named Gameplay Context** and **Target Context Name** empty.
3. Add the following entries to **Rules**. Pick **Camera Type Asset** for each and assign your assets. Register the example gameplay tag in your project or substitute one of your own.
4. Add a **Composable Camera Auto Director Component** to the local PlayerController or its Pawn. Set **Auto Director Asset** to the rule asset and leave **Auto Evaluate** enabled.

| Rule name | Priority | Match | Camera | Timing |
|---|---:|---|---|---|
| CloseUp | 20 | Tag Query requires `Camera.State.CloseUp` | Close-up | Enable **Ignore Min Duration Preemption** |
| Sprint | 10 | **Subject Speed Range**, horizontal speed ≥ 500 cm/s | Sprint | **Activation Delay** 0.15 s, **Min Active Duration** 0.3 s |
| Explore | 0 | Empty query and no condition | Follow | Defaults |

In Blueprint, call **Set Camera State Tag Active** on the component when the close-up input starts and ends. In PIE, stand still, run for more than 0.15 s, then hold the input. Expect **Explore → Sprint → CloseUp**. Release the input while stationary to return to **Explore**.

## How a rule wins

The component combines tags from the subject and controller implementing `IGameplayTagAssetInterface` with its own **Loose Tags**. Blueprint can add, remove or clear those local tags without the Gameplay Ability System. Removing a local tag leaves any copy supplied by the subject or controller intact.

An enabled rule needs a resolvable camera, a matching tag query and a passing condition if one is set. An empty query accepts any tags. **Subject Airborne / Falling** tests movement state. **Compound Condition** combines tests with AND or OR. To supply your own test, derive from `UComposableCameraAutoDirectorConditionBase` and implement **Evaluate Condition**.

The highest priority wins. The earlier array entry wins a tie. **Activation Delay** requires an uninterrupted run as the best candidate. **Min Active Duration** keeps the current rule latched for a minimum time. An incoming rule can bypass that minimum while still observing its own delay.

## Bind the subject and choose a preset

The subject defaults to the owning Pawn or the controller's possessed Pawn. Use **Set Explicit Subject Actor** to follow another actor. **Auto Bind Subject Actor** fills the Actor parameter or exposed variable named by **Subject Actor Parameter Name** (default `PivotActor`). A valid actor supplied by an override takes precedence.

Choose **Camera Type Asset** for inline **Exposed Parameters**, or **Parameter DataTable Row** to reuse [a typed preset](blueprint-api.md#activate-from-datatable). The row supplies the camera, overrides and activation settings. The rule's **Transition Override** takes precedence over the row's transition. The context comes from the Auto-Director policy.

## Choose what happens when no rule matches

| Context policy | While a cutscene is on top | When all rules stop matching |
|---|---|---|
| **Base / Named Gameplay Context** | Updates an existing underlying gameplay context without moving it above the cutscene. **Explicit Target Context Name** on the component overrides the asset setting. | Keeps the last camera. Add an unconditional low-priority rule to return to a default view. |
| **Managed Temporary Context** | Creates its own temporary context below an external modal context and reuses it for switches. | Pops its own context after the minimum hold. Set **Pop Transition Override** to control the return blend. Omit unconditional rules if you want the context to close. |

## Check the result

Use **Get Last Aggregated Tags**, **Get Active Rule Name** and **Get Active Rule Index** to inspect the last evaluation. Give rules distinct names so **On Active Rule Changed** can distinguish them. In a non-Shipping build, `CCS.Dump.Stack` shows the active and pending rules. **Force Reevaluate Now** runs a pass with zero elapsed time, so it cannot advance a delay by itself.

See the [component API](../reference/api/uobjects-other/UComposableCameraAutoDirectorComponent.md), [rule fields](../reference/api/structs/FComposableCameraAutoDirectorRule.md) and [transition routing](transitions-and-blending.md#authoring-the-transition-table).
