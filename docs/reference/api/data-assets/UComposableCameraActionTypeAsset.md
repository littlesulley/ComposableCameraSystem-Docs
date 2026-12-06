# UComposableCameraActionTypeAsset { #ucomposablecameraactiontypeasset }

An authored, asset-backed camera Action template. Each activation duplicates `ActionTemplate`, applies only caller-supplied parameter values, and registers the resulting Action with the Player Camera Manager. The asset remains the source of defaults and lifecycle configuration.

| Type | Name | Description |
| --- | --- | --- |
| `UComposableCameraActionBase*` | `ActionTemplate` | Instanced Action template duplicated for each activation. |

## Blueprint authoring

The **Add Camera Action** K2 node exposes compatible editable Blueprint-visible properties declared below `UComposableCameraActionBase` as optional pins. Linked pins override the new copy; unlinked pins preserve the values authored in this asset. Base lifecycle fields stay asset-owned.

## Validation

Asset validation reports an invalid or missing Action template before the asset is used at runtime.
