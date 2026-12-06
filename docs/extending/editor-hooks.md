# Editor Hooks

Reflection supplies the standard pins and Details fields, including properties on instanced subobjects. Add editor code for controls or interactions those defaults can't express.

## When you actually need editor code

| Symptom | Solution |
|---|---|
| A node's parameter needs a richer editor than the default (a 2D curve picker, a visual range slider, a custom class picker with asset filtering) | `IPropertyTypeCustomization` for the USTRUCT, or `IDetailCustomization` for the owning class |
| A pin needs a custom inline editor widget (default value picker, constrained asset filter) | Subclass `SGraphPin` (or `SGraphPinObject` / `SGraphPinString` for typed pins) and register a factory |
| A graph node needs a per-asset slate widget in its body (a live preview, an inline button, a status indicator) | Override `SGraphNode::UpdateGraphNode` in a custom slate subclass, registered via `FGraphPanelNodeFactory` |
| A type asset needs editor-only actions (validate, reimport, migrate schema) | `UAssetDefinition` or `FAssetTypeActions_Base` with a context-menu entry |
| A Blueprint function library needs K2 node customization (dynamic pin counts, tooltip changes) | `UK2Node` subclass in the `UncookedOnly` module |

## Runtime ↔ editor separation — the module discipline

- `ComposableCameraSystem` — runtime. No editor-only includes. Ships in packaged builds.
- `ComposableCameraSystemEditor` — editor. Slate, detail customizations, asset tools, toolkits, graph nodes. Loaded as `Editor` in `.uplugin`.
- `ComposableCameraSystemUncookedOnly` — K2 nodes, editor-only helpers that must exist in PIE but not in shipping.

Put Slate, Details, and asset customizations in `ComposableCameraSystemEditor`, even when they edit a runtime class. Keep runtime dependencies editor-free. For runtime callbacks or status needed only in the editor, use `#if WITH_EDITOR` and follow the runtime module's `EditorHooks/` pattern.

## Detail customization — the common case

**`IPropertyTypeCustomization`** — per-`USTRUCT` customization. Register in the editor module's `StartupModule`:

```cpp
FPropertyEditorModule& PropertyModule =
    FModuleManager::LoadModuleChecked<FPropertyEditorModule>("PropertyEditor");

PropertyModule.RegisterCustomPropertyTypeLayout(
    FComposableCameraRayFeeler::StaticStruct()->GetFName(),
    FOnGetPropertyTypeCustomizationInstance::CreateStatic(
        &FComposableCameraRayFeelerCustomization::MakeInstance));
```

Unregister in `ShutdownModule`. The customization implements `CustomizeHeader` (the collapsed single-row view) and `CustomizeChildren` (the expanded view).

**`IDetailCustomization`** — per-`UCLASS` customization. Use when you need to add/remove/reorder whole rows, not just tweak one property.

!!! warning "FStructureDetailsView skips root-level `IPropertyTypeCustomization`"
    The Data Table row editor uses `FStructureDetailsView`, which **does not** invoke `IPropertyTypeCustomization` at the root struct level. If your customization needs to work inside a DataTable row, wrap the struct in a sub-struct field and customize that sub-struct — or use `IDetailCustomization` on the containing UCLASS instead.

!!! warning "`IsEnabled(true)` narrows, `EditCondition(...)` overrides"
    `IDetailPropertyRow::IsEnabled(true)` only *narrows* existing edit conditions — it can't force-enable a row that inherits a disabling `meta = EditCondition`. To fully override, use `Row->EditCondition(TAttribute<bool>(true), FOnBooleanValueChanged());`

## Custom pin widgets — `SGraphPin` subclasses

Subclass `SGraphPin` or the relevant typed widget to customize a pin's inline control. Register a factory to choose that widget for matching pins.

```cpp
class FMyPinFactory : public FGraphPanelPinFactory
{
public:
    virtual TSharedPtr<SGraphPin> CreatePin(UEdGraphPin* Pin) const override
    {
        if (Pin->PinType.PinCategory == UEdGraphSchema_ComposableCamera::PC_MyType)
        {
            return SNew(SMyCustomPin, Pin);
        }
        return nullptr;
    }
};

// in StartupModule:
FEdGraphUtilities::RegisterVisualPinFactory(MakeShared<FMyPinFactory>());
```

!!! warning "`SGraphPinObject::OnShouldFilterAsset` is non-virtual"
    `SGraphPinObject` exposes `OnShouldFilterAsset` as a non-virtual bind-point, so overriding it in a subclass does not take effect. To install a custom asset filter on an object pin, override `GenerateAssetPicker` in your subclass and construct the picker with your filter hooked in — do not try to override `OnShouldFilterAsset`.

!!! warning "Default value widgets can't be rebuilt in place"
    `SGraphPin`'s default-value widget is constructed once during the pin's slate tree. If you need to swap the widget live (e.g. in response to a schema change on the connected pin), wrap it in a stable outer `SBox` container and call `SetContent` to swap — don't try to rebuild the `SGraphPin` subtree.

## Graph node customization

The schema builds pin widgets from `FComposableCameraNodePinDeclaration`. Customize the graph node when you need something on the node itself.

- You need a preview widget in the node body (a mini 3D preview, a waveform, a color swatch).
- You need per-node actions in the header (a "reset to defaults" button, a pin-refresh button).
- You need a node-level status indicator (error state, warning, validation pass).

Create an `SGraphNode` subclass, then register its `FGraphPanelNodeFactory` in `StartupModule`.

## K2 node customization (UncookedOnly module)

Start with `UFUNCTION(BlueprintCallable)` for ordinary Blueprint functions. For dynamic pins or tooltips, use a `UK2Node` subclass in the `UncookedOnly` module. It participates in Blueprint compilation and is available in PIE.

## Asset actions

Custom right-click menu entries on a type asset, custom thumbnail rendering, custom factory behavior — all live in the editor module under `AssetTools/` and `Factories/`. Register in `StartupModule` via `IAssetTools::Get().RegisterAssetTypeActions(...)`. Unregister in `ShutdownModule`.

UE 5.6 offers both `FAssetTypeActions_Base` (older API) and `UAssetDefinition` (newer). For new work, prefer `UAssetDefinition` — it survives engine upgrades better.

## Undo/redo discipline

Any `UObject` you mutate in response to editor input must be `Modify()`-ed **before** the mutation, or Ctrl+Z will silently leave the object in its post-change state:

```cpp
Node->Modify();
Node->Offset = NewOffset;
// NotifyPostChange is handled by the Details panel for UPROPERTY edits.
```

This applies to custom slate widgets that mutate runtime objects directly — the Details panel handles `Modify()` for you on `UPROPERTY` edits, but custom widgets are on their own.

## Module API visibility

Out-of-line methods on `USTRUCT`s that are called across module boundaries (e.g. a helper defined in the runtime module but called from the editor module) must carry the module's `_API` macro:

```cpp
USTRUCT()
struct FComposableCameraSomething
{
    GENERATED_BODY()

    // Inline method — no API tag needed.
    int32 GetCount() const { return Count; }

    // Out-of-line method called from the editor module — API tag required.
    COMPOSABLECAMERASYSTEM_API void Recompute();
};
```

Without the tag you get `LNK2019` at link time when the editor module tries to resolve the symbol. Inline methods in the header don't need it.

## Gameplay-tags, category strings, and palette ordering

The editor discovers node and transition classes through reflection. The camera graph reads `PaletteCategory` from each node's class defaults to group entries. See the [palette example](custom-nodes.md#editor-palette-category) for C++ and Blueprint setup.
