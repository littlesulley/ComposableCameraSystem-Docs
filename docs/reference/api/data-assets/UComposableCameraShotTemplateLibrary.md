# UComposableCameraShotTemplateLibrary { #ucomposablecamerashottemplatelibrary }

Named starting points for new Shot drafts in the Shot Editor and Sequencer. Selecting an entry copies its Shot data into the draft so you can edit the framing independently.

| Type | Name | Description |
| --- | --- | --- |
| `TArray<FComposableCameraShotTemplate>` | `Shots` | Named entries pointing at existing `UComposableCameraShotAsset` assets. |

Each entry has a display `Name` and a `Shot` asset reference. Unreal's asset validation reports incomplete entries.
