# UComposableCameraShotTemplateLibrary { #ucomposablecamerashottemplatelibrary }

A data asset containing named reusable Shot choices for authoring drafts in the Shot Editor and Sequencer.

| Type | Name | Description |
| --- | --- | --- |
| `TArray<FComposableCameraShotTemplate>` | `Shots` | Named entries pointing at existing `UComposableCameraShotAsset` assets. |

Selecting an entry copies the referenced Shot by value into the new draft. Template use therefore gives authors a clean local starting point and never mutates the library asset or its source Shot Asset.

Each `FComposableCameraShotTemplate` has a designer-facing `Name` and a `Shot` asset reference. Validation reports incomplete entries so a library can be fixed before it is offered to authors.
