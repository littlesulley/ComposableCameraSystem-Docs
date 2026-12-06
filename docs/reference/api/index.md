# API Reference

C++ types and functions from the plugin's runtime headers. For examples of when to use them, start with the [User Guide](../../user-guide/index.md).

## Core Runtime

Context stack, evaluation tree, and camera director.

- [`UComposableCameraContextStack`](core/UComposableCameraContextStack.md)
- [`UComposableCameraDirector`](core/UComposableCameraDirector.md)
- [`UComposableCameraEvaluationTree`](core/UComposableCameraEvaluationTree.md)

## Actors

`AActor`-derived classes shipped with the plugin.

- [`AComposableCameraCameraBase`](actors/AComposableCameraCameraBase.md)
- [`AComposableCameraGeneralThirdPersonCamera`](actors/AComposableCameraGeneralThirdPersonCamera.md)
- [`AComposableCameraMeshSurfaceStorageActor`](actors/AComposableCameraMeshSurfaceStorageActor.md)
- [`AComposableCameraImpulseBox`](actors/AComposableCameraImpulseBox.md)
- [`AComposableCameraImpulseSphere`](actors/AComposableCameraImpulseSphere.md)
- [`AComposableCameraLevelSequenceActor`](actors/AComposableCameraLevelSequenceActor.md)
- [`AComposableCameraLevelSequenceShotActor`](actors/AComposableCameraLevelSequenceShotActor.md)
- [`AComposableCameraPlayerCameraManager`](actors/AComposableCameraPlayerCameraManager.md)

## Camera Nodes

Nodes for composing a camera graph.

- [`UComposableCameraAutoRotateNode`](nodes/UComposableCameraAutoRotateNode.md)
- [`UComposableCameraBeginPlaySetRotationNode`](nodes/UComposableCameraBeginPlaySetRotationNode.md)
- [`UComposableCameraBlueprintCameraNode`](nodes/UComposableCameraBlueprintCameraNode.md)
- [`UComposableCameraCameraOffsetNode`](nodes/UComposableCameraCameraOffsetNode.md)
- [`UComposableCameraCollisionPushNode`](nodes/UComposableCameraCollisionPushNode.md)
- [`UComposableCameraCompositionFramingNode`](nodes/UComposableCameraCompositionFramingNode.md)
- [`UComposableCameraComputeDistanceToActorNode`](nodes/UComposableCameraComputeDistanceToActorNode.md)
- [`UComposableCameraComputePositionBetweenActorsNode`](nodes/UComposableCameraComputePositionBetweenActorsNode.md)
- [`UComposableCameraControlRotateNode`](nodes/UComposableCameraControlRotateNode.md)
- [`UComposableCameraDirectionalMoveNode`](nodes/UComposableCameraDirectionalMoveNode.md)
- [`UComposableCameraExposureNode`](nodes/UComposableCameraExposureNode.md)
- [`UComposableCameraFieldOfViewNode`](nodes/UComposableCameraFieldOfViewNode.md)
- [`UComposableCameraFilmbackNode`](nodes/UComposableCameraFilmbackNode.md)
- [`UComposableCameraFocusPullNode`](nodes/UComposableCameraFocusPullNode.md)
- [`UComposableCameraHitchcockZoomNode`](nodes/UComposableCameraHitchcockZoomNode.md)
- [`UComposableCameraImpulseResolutionNode`](nodes/UComposableCameraImpulseResolutionNode.md)
- [`UComposableCameraLensNode`](nodes/UComposableCameraLensNode.md)
- [`UComposableCameraLookAtNode`](nodes/UComposableCameraLookAtNode.md)
- [`UComposableCameraLockOnAimPointNode`](nodes/UComposableCameraLockOnAimPointNode.md)
- [`UComposableCameraMixingCameraNode`](nodes/UComposableCameraMixingCameraNode.md)
- [`UComposableCameraOcclusionFadeNode`](nodes/UComposableCameraOcclusionFadeNode.md)
- [`UComposableCameraOrthographicNode`](nodes/UComposableCameraOrthographicNode.md)
- [`UComposableCameraPivotDampingNode`](nodes/UComposableCameraPivotDampingNode.md)
- [`UComposableCameraPivotLookAheadNode`](nodes/UComposableCameraPivotLookAheadNode.md)
- [`UComposableCameraPivotOffsetNode`](nodes/UComposableCameraPivotOffsetNode.md)
- [`UComposableCameraPivotRotateNode`](nodes/UComposableCameraPivotRotateNode.md)
- [`UComposableCameraPostProcessNode`](nodes/UComposableCameraPostProcessNode.md)
- [`UComposableCameraReceivePivotActorNode`](nodes/UComposableCameraReceivePivotActorNode.md)
- [`UComposableCameraRelativeFixedPoseNode`](nodes/UComposableCameraRelativeFixedPoseNode.md)
- [`UComposableCameraScreenSpaceConstraintsNode`](nodes/UComposableCameraScreenSpaceConstraintsNode.md)
- [`UComposableCameraScreenSpacePivotNode`](nodes/UComposableCameraScreenSpacePivotNode.md)
- [`UComposableCameraSetRotationNode`](nodes/UComposableCameraSetRotationNode.md)
- [`UComposableCameraSpiralNode`](nodes/UComposableCameraSpiralNode.md)
- [`UComposableCameraTwoPointMoveNode`](nodes/UComposableCameraTwoPointMoveNode.md)
- [`UComposableCameraViewTargetProxyNode`](nodes/UComposableCameraViewTargetProxyNode.md)
- [`UComposableCameraVolumeConstraintNode`](nodes/UComposableCameraVolumeConstraintNode.md)
- [Math nodes](nodes/UComposableCameraScalarMathNode.md)

## Transitions

Pose-blending transitions (`UComposableCamera*Transition`).

- [`UComposableCameraCubicTransition`](transitions/UComposableCameraCubicTransition.md)
- [`UComposableCameraCylindricalTransition`](transitions/UComposableCameraCylindricalTransition.md)
- [`UComposableCameraCompositionPreservingTransition`](transitions/UComposableCameraCompositionPreservingTransition.md)
- [`UComposableCameraDynamicDeocclusionTransition`](transitions/UComposableCameraDynamicDeocclusionTransition.md)
- [`UComposableCameraEaseTransition`](transitions/UComposableCameraEaseTransition.md)
- [`UComposableCameraInertializedTransition`](transitions/UComposableCameraInertializedTransition.md)
- [`UComposableCameraLinearTransition`](transitions/UComposableCameraLinearTransition.md)
- [`UComposableCameraPathGuidedTransition`](transitions/UComposableCameraPathGuidedTransition.md)
- [`UComposableCameraSmoothTransition`](transitions/UComposableCameraSmoothTransition.md)
- [`UComposableCameraSplineTransition`](transitions/UComposableCameraSplineTransition.md)
- [`UComposableCameraTransitionBase`](transitions/UComposableCameraTransitionBase.md)
- [`UComposableCameraViewTargetTransition`](transitions/UComposableCameraViewTargetTransition.md)

## Modifiers

Player-camera-level modifier selection, node-property overrides, and in-place
value transitions.

- [`UComposableCameraModifierBase`](modifiers/UComposableCameraModifierBase.md)
- [`UComposableCameraModifierManager`](modifiers/UComposableCameraModifierManager.md)
- [`UComposableCameraModifierTransitionBase`](modifiers/UComposableCameraModifierTransitionBase.md)

## Interpolators

Spring, damper, and IIR interpolator primitives.

- [`UComposableCameraIIRInterpolator`](interpolators/UComposableCameraIIRInterpolator.md)
- [`UComposableCameraInterpolatorBase`](interpolators/UComposableCameraInterpolatorBase.md)
- [`UComposableCameraSimpleSpringInterpolator`](interpolators/UComposableCameraSimpleSpringInterpolator.md)
- [`UComposableCameraSpringDamperInterpolator`](interpolators/UComposableCameraSpringDamperInterpolator.md)

## Splines

Spline types used by spline-guided nodes and transitions.

- [`UComposableCameraBezierSpline`](splines/UComposableCameraBezierSpline.md)
- [`UComposableCameraBuiltInSpline`](splines/UComposableCameraBuiltInSpline.md)
- [`UComposableCameraCubicHermiteSpline`](splines/UComposableCameraCubicHermiteSpline.md)
- [`UComposableCameraNURBSpline`](splines/UComposableCameraNURBSpline.md)
- [`UComposableCameraSplineBase`](splines/UComposableCameraSplineBase.md)
- [`UComposableCameraSplineInterface`](splines/UComposableCameraSplineInterface.md)
- [`UComposableCameraSplineNode`](splines/UComposableCameraSplineNode.md)

## Actions

Scheduled camera actions (async / latent).

- [`UComposableCameraActionBase`](actions/UComposableCameraActionBase.md)
- [`UComposableCameraMoveToAction`](actions/UComposableCameraMoveToAction.md)
- [`UComposableCameraResetPitchAction`](actions/UComposableCameraResetPitchAction.md)
- [`UComposableCameraRotateToAction`](actions/UComposableCameraRotateToAction.md)

## Async Curve Evaluators

Async Blueprint-latent curve evaluators.

- [`UAsyncFloatCurveEvaluator`](async-actions/UAsyncFloatCurveEvaluator.md)
- [`UAsyncVectorCurveEvaluator`](async-actions/UAsyncVectorCurveEvaluator.md)

## Data Assets

Assets for authoring cameras, shots, actions, transitions, and modifiers.

- [`UComposableCameraActionTypeAsset`](data-assets/UComposableCameraActionTypeAsset.md)
- [`UComposableCameraMeshProfile`](data-assets/UComposableCameraMeshProfile.md)
- [`UComposableCameraNodeModifierDataAsset`](data-assets/UComposableCameraNodeModifierDataAsset.md)
- [`UComposableCameraPatchTypeAsset`](data-assets/UComposableCameraPatchTypeAsset.md)
- [`UComposableCameraProjectSettings`](data-assets/UComposableCameraProjectSettings.md)
- [`UComposableCameraShotTemplateLibrary`](data-assets/UComposableCameraShotTemplateLibrary.md)
- [`UComposableCameraTransitionDataAsset`](data-assets/UComposableCameraTransitionDataAsset.md)
- [`UComposableCameraTransitionTableDataAsset`](data-assets/UComposableCameraTransitionTableDataAsset.md)
- [`UComposableCameraTypeAsset`](data-assets/UComposableCameraTypeAsset.md)

## Blueprint API

Blueprint function library and Blueprint-authorable camera node base.

- [`UComposableCameraBlueprintLibrary`](blueprint/UComposableCameraBlueprintLibrary.md)

## Interfaces

`UINTERFACE` / `IInterface` contract types.

- [`IComposableCameraImpulseShapeInterface`](interfaces/IComposableCameraImpulseShapeInterface.md)
- [`IComposableCameraSplineInterface`](interfaces/IComposableCameraSplineInterface.md)

## Templates

Template helpers and typed interpolator wrappers.

- [`TCameraInterpolator`](templates/TCameraInterpolator.md)
- [`TIIRInterpolator`](templates/TIIRInterpolator.md)
- [`TIIRInterpolatorTraits`](templates/TIIRInterpolatorTraits.md)
- [`TSimpleSpringInterpolator`](templates/TSimpleSpringInterpolator.md)
- [`TSimpleSpringInterpolatorTraits`](templates/TSimpleSpringInterpolatorTraits.md)
- [`TSpringDamperInterpolator`](templates/TSpringDamperInterpolator.md)
- [`TSpringDamperInterpolatorTraits`](templates/TSpringDamperInterpolatorTraits.md)
- [`TStructOpsTypeTraits< FComposableCameraParameterBlock >`](templates/TStructOpsTypeTraits.md)
- [`TValueTypeWrapper`](templates/TValueTypeWrapper.md)

## Structs

USTRUCTs — init params, pose records, parameter blocks, etc.

- [`FComposableCameraActivateParams`](structs/FComposableCameraActivateParams.md)
- [`FComposableCameraAnchorSpec`](structs/FComposableCameraAnchorSpec.md)
- [`FComposableCameraAnchorTargetWeight`](structs/FComposableCameraAnchorTargetWeight.md)
- [`FComposableCameraBuildMessage`](structs/FComposableCameraBuildMessage.md)
- [`FComposableCameraContextEntry`](structs/FComposableCameraContextEntry.md)
- [`FComposableCameraContextSnapshot`](structs/FComposableCameraContextSnapshot.md)
- [`FComposableCameraContextStackSnapshot`](structs/FComposableCameraContextStackSnapshot.md)
- [`FComposableCameraActiveTraceFrame`](structs/FComposableCameraActiveTraceFrame.md)
- [`FComposableCameraDebugDrawSink`](structs/FComposableCameraDebugDrawSink.md)
- [`FComposableCameraDebugPanel`](structs/FComposableCameraDebugPanel.md)
- [`FComposableCameraDebugPrimitive`](structs/FComposableCameraDebugPrimitive.md)
- [`FComposableCameraDebugSnapshot`](structs/FComposableCameraDebugSnapshot.md)
- [`FComposableCameraEvaluationTraceFrame`](structs/FComposableCameraEvaluationTraceFrame.md)
- [`FComposableCameraEvaluationTreeInnerNodeWrapper`](structs/FComposableCameraEvaluationTreeInnerNodeWrapper.md)
- [`FComposableCameraEvaluationTreeLeafNodeWrapper`](structs/FComposableCameraEvaluationTreeLeafNodeWrapper.md)
- [`FComposableCameraEvaluationTreeNode`](structs/FComposableCameraEvaluationTreeNode.md)
- [`FComposableCameraEvaluationTreeReferenceLeafNodeWrapper`](structs/FComposableCameraEvaluationTreeReferenceLeafNodeWrapper.md)
- [`FComposableCameraExecEntry`](structs/FComposableCameraExecEntry.md)
- [`FComposableCameraExposedParameter`](structs/FComposableCameraExposedParameter.md)
- [`FComposableCameraExposedParameterValues`](structs/FComposableCameraExposedParameterValues.md)
- [`FComposableCameraHitResult`](structs/FComposableCameraHitResult.md)
- [`FComposableCameraMeshLayerDefinition`](structs/FComposableCameraMeshLayerDefinition.md)
- [`FComposableCameraMeshLayerQueryResult`](structs/FComposableCameraMeshLayerQueryResult.md)
- [`FComposableCameraMeshSurfaceAuthoringData`](structs/FComposableCameraMeshSurfaceAuthoringData.md)
- [`FComposableCameraMeshSurfaceRuntimeData`](structs/FComposableCameraMeshSurfaceRuntimeData.md)
- [`FComposableCameraInternalVariable`](structs/FComposableCameraInternalVariable.md)
- [`FComposableCameraLogCapture`](structs/FComposableCameraLogCapture.md)
- [`FComposableCameraLogEntry`](structs/FComposableCameraLogEntry.md)
- [`FComposableCameraLockOnAimPointState`](structs/FComposableCameraLockOnAimPointState.md)
- [`FComposableCameraMixingCameraNodeCameraDefinition`](structs/FComposableCameraMixingCameraNodeCameraDefinition.md)
- [`FComposableCameraModifierData`](structs/FComposableCameraModifierData.md)
- [`FComposableCameraModifierNodeState`](structs/FComposableCameraModifierNodeState.md)
- [`FComposableCameraModifierPinOverrideBinding`](structs/FComposableCameraModifierPinOverrideBinding.md)
- [`FComposableCameraModifierPropertyState`](structs/FComposableCameraModifierPropertyState.md)
- [`FComposableCameraModifierUpdateResult`](structs/FComposableCameraModifierUpdateResult.md)
- [`FComposableCameraNearestPointsOnRaysResult`](structs/FComposableCameraNearestPointsOnRaysResult.md)
- [`FComposableCameraNodeDebugEntry`](structs/FComposableCameraNodeDebugEntry.md)
- [`FComposableCameraNodeParameterDebugValue`](structs/FComposableCameraNodeParameterDebugValue.md)
- [`FComposableCameraNodePinBinding`](structs/FComposableCameraNodePinBinding.md)
- [`FComposableCameraNodePinBindingTable`](structs/FComposableCameraNodePinBindingTable.md)
- [`FComposableCameraNodePinDeclaration`](structs/FComposableCameraNodePinDeclaration.md)
- [`FComposableCameraNodeTemplatePinOverrides`](structs/FComposableCameraNodeTemplatePinOverrides.md)
- [`FComposableCameraOcclusionMaterialOverride`](structs/FComposableCameraOcclusionMaterialOverride.md)
- [`FComposableCameraParameterBlock`](structs/FComposableCameraParameterBlock.md)
- [`FComposableCameraParameterTableRow`](structs/FComposableCameraParameterTableRow.md)
- [`FComposableCameraParameterValue`](structs/FComposableCameraParameterValue.md)
- [`FComposableCameraPatchActivateParams`](structs/FComposableCameraPatchActivateParams.md)
- [`FComposableCameraPatchSnapshot`](structs/FComposableCameraPatchSnapshot.md)
- [`FComposableCameraPersistentActivateParams`](structs/FComposableCameraPersistentActivateParams.md)
- [`FComposableCameraPinConnection`](structs/FComposableCameraPinConnection.md)
- [`FComposableCameraPinKey`](structs/FComposableCameraPinKey.md)
- [`FComposableCameraPinOverride`](structs/FComposableCameraPinOverride.md)
- [`FComposableCameraPose`](structs/FComposableCameraPose.md)
- [`FComposableCameraPoseHistoryEntry`](structs/FComposableCameraPoseHistoryEntry.md)
- [`FComposableCameraRayDefinition`](structs/FComposableCameraRayDefinition.md)
- [`FComposableCameraRayFeeler`](structs/FComposableCameraRayFeeler.md)
- [`FComposableCameraRuntimeDataBlock`](structs/FComposableCameraRuntimeDataBlock.md)
- [`FComposableCameraScreenSpaceRotationParams`](structs/FComposableCameraScreenSpaceRotationParams.md)
- [`FComposableCameraScreenSpaceTranslationParams`](structs/FComposableCameraScreenSpaceTranslationParams.md)
- [`FComposableCameraSequencerPatchOverlay`](structs/FComposableCameraSequencerPatchOverlay.md)
- [`FComposableCameraSequencerShotEntry`](structs/FComposableCameraSequencerShotEntry.md)
- [`FComposableCameraShot`](structs/FComposableCameraShot.md)
- [`FComposableCameraShotTarget`](structs/FComposableCameraShotTarget.md)
- [`FComposableCameraShotTargetActorOverride`](structs/FComposableCameraShotTargetActorOverride.md)
- [`FComposableCameraShotZoneOverlay`](structs/FComposableCameraShotZoneOverlay.md)
- [`FComposableCameraSystemModule`](structs/FComposableCameraSystemModule.md)
- [`FComposableCameraTargetInfo`](structs/FComposableCameraTargetInfo.md)
- [`FComposableCameraTransitionInitParams`](structs/FComposableCameraTransitionInitParams.md)
- [`FComposableCameraTransitionTableEntry`](structs/FComposableCameraTransitionTableEntry.md)
- [`FComposableCameraTreeNodeSnapshot`](structs/FComposableCameraTreeNodeSnapshot.md)
- [`FComposableCameraTracePose`](structs/FComposableCameraTracePose.md)
- [`FComposableCameraTypeAssetReference`](structs/FComposableCameraTypeAssetReference.md)
- [`FComposableCameraVariableNodeRecord`](structs/FComposableCameraVariableNodeRecord.md)
- [`FComposableCameraVariablePinConnection`](structs/FComposableCameraVariablePinConnection.md)
- [`FComposableCameraViewportDebug`](structs/FComposableCameraViewportDebug.md)
- [`FGetActiveEditorViewport`](structs/FGetActiveEditorViewport.md)
- [`FGetEditorSequencerPlaybackDeltaTime`](structs/FGetEditorSequencerPlaybackDeltaTime.md)
- [`FIsSimulatingInEditor`](structs/FIsSimulatingInEditor.md)
- [`FModifierEntry`](structs/FModifierEntry.md)
- [`FOpenShotEditor`](structs/FOpenShotEditor.md)
- [`FResolvedVolume`](structs/FResolvedVolume.md)
- [`FShotAim`](structs/FShotAim.md)
- [`FShotFocus`](structs/FShotFocus.md)
- [`FShotLens`](structs/FShotLens.md)
- [`FShotPlacement`](structs/FShotPlacement.md)
- [`FShotPriorPose`](structs/FShotPriorPose.md)
- [`FShotScreenZonePadding`](structs/FShotScreenZonePadding.md)
- [`FShotScreenZones`](structs/FShotScreenZones.md)
- [`FShotSolveContext`](structs/FShotSolveContext.md)
- [`FShotSolveResult`](structs/FShotSolveResult.md)
- [`FSlotShape`](structs/FSlotShape.md)
- [`FTransitionDebugSnapshot`](structs/FTransitionDebugSnapshot.md)

## Other UObjects

UObject-derived types that don't fit a more specific category.

- [`UAsyncPlayCutsceneSequence`](uobjects-other/UAsyncPlayCutsceneSequence.md)
- [`UComposableCameraCameraNodeBase`](uobjects-other/UComposableCameraCameraNodeBase.md)
- [`UComposableCameraComputeNodeBase`](uobjects-other/UComposableCameraComputeNodeBase.md)
- [`UComposableCameraImpulseShapeInterface`](uobjects-other/UComposableCameraImpulseShapeInterface.md)
- [`UComposableCameraLevelSequenceComponent`](uobjects-other/UComposableCameraLevelSequenceComponent.md)
- [`UComposableCameraModifierRuntimeState`](uobjects-other/UComposableCameraModifierRuntimeState.md)
- [`UComposableCameraPatchHandle`](uobjects-other/UComposableCameraPatchHandle.md)
- [`UComposableCameraPatchInstance`](uobjects-other/UComposableCameraPatchInstance.md)
- [`UComposableCameraPatchManager`](uobjects-other/UComposableCameraPatchManager.md)
- [`UComposableCameraRotationConstraints`](uobjects-other/UComposableCameraRotationConstraints.md)
- [`UComposableCameraShotAsset`](uobjects-other/UComposableCameraShotAsset.md)
- [`UMovieSceneComposableCameraPatchSection`](uobjects-other/UMovieSceneComposableCameraPatchSection.md)
- [`UMovieSceneComposableCameraPatchTrack`](uobjects-other/UMovieSceneComposableCameraPatchTrack.md)
- [`UMovieSceneComposableCameraShotSection`](uobjects-other/UMovieSceneComposableCameraShotSection.md)
- [`UMovieSceneComposableCameraShotTrack`](uobjects-other/UMovieSceneComposableCameraShotTrack.md)

## Helpers

Non-reflected helper classes and inertializer primitives.

- [`ComposableCameraIndependentPositionalInertializer`](helpers/ComposableCameraIndependentPositionalInertializer.md)
- [`ComposableCameraInitializer`](helpers/ComposableCameraInitializer.md)
- [`ComposableCameraPolynomial`](helpers/ComposableCameraPolynomial.md)
- [`ComposableCameraPositionalInertializer`](helpers/ComposableCameraPositionalInertializer.md)
- [`ComposableCameraRotationalInertializer`](helpers/ComposableCameraRotationalInertializer.md)

## Enumerations

All `enum class` types.

- [`Enumerations`](enumerations/Enumerations.md)

## Free Functions

Top-level macros and non-member functions.

- [`Functions`](free-functions/Functions.md)
