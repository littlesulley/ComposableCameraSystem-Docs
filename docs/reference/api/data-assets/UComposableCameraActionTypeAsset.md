# UComposableCameraActionTypeAsset { #ucomposablecameraactiontypeasset }

Stores the default settings and lifecycle of a camera Action. On activation, the Player Camera Manager registers a fresh copy of the template with the caller's overrides applied.

| Type | Name | Description |
| --- | --- | --- |
| `TObjectPtr<UComposableCameraActionBase>` | `ActionTemplate` | Instanced template. |

## Blueprint authoring

**Add Camera Action** gives compatible editable, Blueprint-visible subclass properties optional pins. Connect a pin to override that value on the copy. The asset supplies unconnected values and base lifecycle fields.

## Validation

Unreal's asset validation reports missing or invalid templates.
