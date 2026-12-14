# API Reference

Auto-generated C++ reference for the ComposableCameraSystem plugin runtime module.

!!! info "Regeneration"
    This section is regenerated from the plugin headers via Doxygen + moxygen. The source of truth is the code; this page mirrors it.

## Core Runtime

Context stack, evaluation tree, director, modifier manager.

- [`UComposableCameraContextStack`](core/UComposableCameraContextStack.md)
- [`UComposableCameraDirector`](core/UComposableCameraDirector.md)
- [`UComposableCameraEvaluationTree`](core/UComposableCameraEvaluationTree.md)

## Actors

`AActor`-derived classes shipped with the plugin.

- [`AComposableCameraCameraBase`](actors/AComposableCameraCameraBase.md)
- [`AComposableCameraGeneralThirdPersonCamera`](actors/AComposableCameraGeneralThirdPersonCamera.md)
- [`AComposableCameraImpulseBox`](actors/AComposableCameraImpulseBox.md)
- [`AComposableCameraImpulseSphere`](actors/AComposableCameraImpulseSphere.md)
- [`AComposableCameraLevelSequenceActor`](actors/AComposableCameraLevelSequenceActor.md)
- [`AComposableCameraMeshSurfaceStorageActor`](actors/AComposableCameraMeshSurfaceStorageActor.md)
- [`AComposableCameraPlayerCameraManager`](actors/AComposableCameraPlayerCameraManager.md)

## Camera Nodes

Every `UComposableCamera*Node` — the building blocks of composed cameras.

- [`UComposableCameraAutoRotateNode`](nodes/UComposableCameraAutoRotateNode.md)
- [`UComposableCameraBeginPlaySetRotationNode`](nodes/UComposableCameraBeginPlaySetRotationNode.md)
- [`UComposableCameraBlueprintCameraNode`](nodes/UComposableCameraBlueprintCameraNode.md)
- [`UComposableCameraBooleanLogicNode`](nodes/UComposableCameraBooleanLogicNode.md)
- [`UComposableCameraBreakVectorNode`](nodes/UComposableCameraBreakVectorNode.md)
- [`UComposableCameraCameraOffsetNode`](nodes/UComposableCameraCameraOffsetNode.md)
- [`UComposableCameraClampNode`](nodes/UComposableCameraClampNode.md)
- [`UComposableCameraCollisionPushNode`](nodes/UComposableCameraCollisionPushNode.md)
- [`UComposableCameraCompareNode`](nodes/UComposableCameraCompareNode.md)
- [`UComposableCameraCompositionFramingNode`](nodes/UComposableCameraCompositionFramingNode.md)
- [`UComposableCameraComputeDistanceToActorNode`](nodes/UComposableCameraComputeDistanceToActorNode.md)
- [`UComposableCameraComputePositionBetweenActorsNode`](nodes/UComposableCameraComputePositionBetweenActorsNode.md)
- [`UComposableCameraConditionalSubGraphNode`](nodes/UComposableCameraConditionalSubGraphNode.md)
- [`UComposableCameraControlRotateNode`](nodes/UComposableCameraControlRotateNode.md)
- [`UComposableCameraCurveSampleNode`](nodes/UComposableCameraCurveSampleNode.md)
- [`UComposableCameraDirectionalKickNode`](nodes/UComposableCameraDirectionalKickNode.md)
- [`UComposableCameraDirectionalMoveNode`](nodes/UComposableCameraDirectionalMoveNode.md)
- [`UComposableCameraDoubleToFloatNode`](nodes/UComposableCameraDoubleToFloatNode.md)
- [`UComposableCameraExposureNode`](nodes/UComposableCameraExposureNode.md)
- [`UComposableCameraFieldOfViewNode`](nodes/UComposableCameraFieldOfViewNode.md)
- [`UComposableCameraFilmbackNode`](nodes/UComposableCameraFilmbackNode.md)
- [`UComposableCameraFloatToDoubleNode`](nodes/UComposableCameraFloatToDoubleNode.md)
- [`UComposableCameraFocusPullNode`](nodes/UComposableCameraFocusPullNode.md)
- [`UComposableCameraHitchcockZoomNode`](nodes/UComposableCameraHitchcockZoomNode.md)
- [`UComposableCameraImpulseResolutionNode`](nodes/UComposableCameraImpulseResolutionNode.md)
- [`UComposableCameraIsValidActorNode`](nodes/UComposableCameraIsValidActorNode.md)
- [`UComposableCameraLensNode`](nodes/UComposableCameraLensNode.md)
- [`UComposableCameraLerpNode`](nodes/UComposableCameraLerpNode.md)
- [`UComposableCameraLockOnAimPointNode`](nodes/UComposableCameraLockOnAimPointNode.md)
- [`UComposableCameraLookAtNode`](nodes/UComposableCameraLookAtNode.md)
- [`UComposableCameraMakeVectorNode`](nodes/UComposableCameraMakeVectorNode.md)
- [`UComposableCameraMixingCameraNode`](nodes/UComposableCameraMixingCameraNode.md)
- [`UComposableCameraOcclusionFadeNode`](nodes/UComposableCameraOcclusionFadeNode.md)
- [`UComposableCameraOrthographicNode`](nodes/UComposableCameraOrthographicNode.md)
- [`UComposableCameraPerlinNoiseNode`](nodes/UComposableCameraPerlinNoiseNode.md)
- [`UComposableCameraPivotDampingNode`](nodes/UComposableCameraPivotDampingNode.md)
- [`UComposableCameraPivotLookAheadNode`](nodes/UComposableCameraPivotLookAheadNode.md)
- [`UComposableCameraPivotOffsetNode`](nodes/UComposableCameraPivotOffsetNode.md)
- [`UComposableCameraPivotRotateNode`](nodes/UComposableCameraPivotRotateNode.md)
- [`UComposableCameraPostProcessNode`](nodes/UComposableCameraPostProcessNode.md)
- [`UComposableCameraReceivePivotActorNode`](nodes/UComposableCameraReceivePivotActorNode.md)
- [`UComposableCameraRelativeFixedPoseNode`](nodes/UComposableCameraRelativeFixedPoseNode.md)
- [`UComposableCameraRemapNode`](nodes/UComposableCameraRemapNode.md)
- [`UComposableCameraScalarDamperNode`](nodes/UComposableCameraScalarDamperNode.md)
- [`UComposableCameraScalarMathNode`](nodes/UComposableCameraScalarMathNode.md)
- [`UComposableCameraScreenSpaceConstraintsNode`](nodes/UComposableCameraScreenSpaceConstraintsNode.md)
- [`UComposableCameraScreenSpacePivotNode`](nodes/UComposableCameraScreenSpacePivotNode.md)
- [`UComposableCameraSelectNode`](nodes/UComposableCameraSelectNode.md)
- [`UComposableCameraSetRotationNode`](nodes/UComposableCameraSetRotationNode.md)
- [`UComposableCameraSpiralNode`](nodes/UComposableCameraSpiralNode.md)
- [`UComposableCameraSubGraphNode`](nodes/UComposableCameraSubGraphNode.md)
- [`UComposableCameraTwoPointMoveNode`](nodes/UComposableCameraTwoPointMoveNode.md)
- [`UComposableCameraVectorDamperNode`](nodes/UComposableCameraVectorDamperNode.md)
- [`UComposableCameraVectorMathNode`](nodes/UComposableCameraVectorMathNode.md)
- [`UComposableCameraViewTargetProxyNode`](nodes/UComposableCameraViewTargetProxyNode.md)
- [`UComposableCameraVolumeConstraintNode`](nodes/UComposableCameraVolumeConstraintNode.md)
- [`UComposableCameraWaveShakeNode`](nodes/UComposableCameraWaveShakeNode.md)

## Transitions

Pose-blending transitions (`UComposableCamera*Transition`).

- [`UComposableCameraCompositionPreservingTransition`](transitions/UComposableCameraCompositionPreservingTransition.md)
- [`UComposableCameraCubicTransition`](transitions/UComposableCameraCubicTransition.md)
- [`UComposableCameraCylindricalTransition`](transitions/UComposableCameraCylindricalTransition.md)
- [`UComposableCameraDynamicDeocclusionTransition`](transitions/UComposableCameraDynamicDeocclusionTransition.md)
- [`UComposableCameraEaseTransition`](transitions/UComposableCameraEaseTransition.md)
- [`UComposableCameraInertializedTransition`](transitions/UComposableCameraInertializedTransition.md)
- [`UComposableCameraLinearTransition`](transitions/UComposableCameraLinearTransition.md)
- [`UComposableCameraModifierTransitionBase`](transitions/UComposableCameraModifierTransitionBase.md)
- [`UComposableCameraPathGuidedTransition`](transitions/UComposableCameraPathGuidedTransition.md)
- [`UComposableCameraSmoothTransition`](transitions/UComposableCameraSmoothTransition.md)
- [`UComposableCameraSplineTransition`](transitions/UComposableCameraSplineTransition.md)
- [`UComposableCameraTransitionBase`](transitions/UComposableCameraTransitionBase.md)
- [`UComposableCameraViewTargetTransition`](transitions/UComposableCameraViewTargetTransition.md)

## Modifiers

Player-camera-level modifiers applied after evaluation.

- [`UComposableCameraModifierBase`](modifiers/UComposableCameraModifierBase.md)
- [`UComposableCameraModifierManager`](modifiers/UComposableCameraModifierManager.md)
- [`UComposableCameraModifierRuntimeState`](modifiers/UComposableCameraModifierRuntimeState.md)

## Interpolators

Spring, damper, and IIR interpolator primitives.

- [`UComposableCameraIIRInterpolator`](interpolators/UComposableCameraIIRInterpolator.md)
- [`UComposableCameraInterpolatorBase`](interpolators/UComposableCameraInterpolatorBase.md)
- [`UComposableCameraSimpleSpringInterpolator`](interpolators/UComposableCameraSimpleSpringInterpolator.md)
- [`UComposableCameraSpringDamperInterpolator`](interpolators/UComposableCameraSpringDamperInterpolator.md)

## Splines

Spline types used by spline-guided nodes and transitions.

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

Type assets, transition tables, project settings, node modifier data.

- [`UComposableCameraActionTypeAsset`](data-assets/UComposableCameraActionTypeAsset.md)
- [`UComposableCameraAutoDirectorDataAsset`](data-assets/UComposableCameraAutoDirectorDataAsset.md)
- [`UComposableCameraNodeModifierDataAsset`](data-assets/UComposableCameraNodeModifierDataAsset.md)
- [`UComposableCameraPatchTypeAsset`](data-assets/UComposableCameraPatchTypeAsset.md)
- [`UComposableCameraProjectSettings`](data-assets/UComposableCameraProjectSettings.md)
- [`UComposableCameraTransitionDataAsset`](data-assets/UComposableCameraTransitionDataAsset.md)
- [`UComposableCameraTransitionTableDataAsset`](data-assets/UComposableCameraTransitionTableDataAsset.md)
- [`UComposableCameraTypeAsset`](data-assets/UComposableCameraTypeAsset.md)

## Blueprint API

Blueprint function library and Blueprint-authorable camera node base.

- [`UComposableCameraBlueprintLibrary`](blueprint/UComposableCameraBlueprintLibrary.md)

## Interfaces

`UINTERFACE` / `IInterface` contract types.

- [`IComposableCameraImpulseShapeInterface`](interfaces/IComposableCameraImpulseShapeInterface.md)

## Templates

Template helpers and typed interpolator wrappers.

- [`TCameraInterpolator`](templates/TCameraInterpolator.md)
- [`TCameraInterpolatorState`](templates/TCameraInterpolatorState.md)
- [`TComposableCameraNodeActorInput`](templates/TComposableCameraNodeActorInput.md)
- [`TComposableCameraNodeDelegateInput`](templates/TComposableCameraNodeDelegateInput.md)
- [`TComposableCameraNodeEnumInput`](templates/TComposableCameraNodeEnumInput.md)
- [`TComposableCameraNodeEvaluator`](templates/TComposableCameraNodeEvaluator.md)
- [`TComposableCameraNodeEvaluatorStorage`](templates/TComposableCameraNodeEvaluatorStorage.md)
- [`TComposableCameraNodeInput`](templates/TComposableCameraNodeInput.md)
- [`TComposableCameraNodeInterpolatorInput`](templates/TComposableCameraNodeInterpolatorInput.md)
- [`TComposableCameraNodeObjectInput`](templates/TComposableCameraNodeObjectInput.md)
- [`TComposableCameraNodeOutput`](templates/TComposableCameraNodeOutput.md)
- [`TComposableCameraNodeStructInput`](templates/TComposableCameraNodeStructInput.md)
- [`THasBaseStructure`](templates/THasBaseStructure.md)
- [`THasStaticStruct`](templates/THasStaticStruct.md)
- [`TIIRInterpolator`](templates/TIIRInterpolator.md)
- [`TIIRInterpolatorTraits`](templates/TIIRInterpolatorTraits.md)
- [`TNodePinScriptStructResolver`](templates/TNodePinScriptStructResolver.md)
- [`TParameterStructType`](templates/TParameterStructType.md)
- [`TSimpleSpringInterpolator`](templates/TSimpleSpringInterpolator.md)
- [`TSimpleSpringInterpolatorTraits`](templates/TSimpleSpringInterpolatorTraits.md)
- [`TSpringDamperInterpolator`](templates/TSpringDamperInterpolator.md)
- [`TSpringDamperInterpolatorTraits`](templates/TSpringDamperInterpolatorTraits.md)
- [`TStructOpsTypeTraits< FComposableCameraPose >`](templates/TStructOpsTypeTraits.md)
- [`TValueTypeWrapper`](templates/TValueTypeWrapper.md)

## Structs

USTRUCTs — init params, pose records, parameter blocks, etc.

- [`FActiveLayerState`](structs/FActiveLayerState.md)
- [`FCachedSubobjectPinBinding`](structs/FCachedSubobjectPinBinding.md)
- [`FComposableCameraActivateParams`](structs/FComposableCameraActivateParams.md)
- [`FComposableCameraActiveTraceFrame`](structs/FComposableCameraActiveTraceFrame.md)
- [`FComposableCameraAnchorSpec`](structs/FComposableCameraAnchorSpec.md)
- [`FComposableCameraAnchorTargetWeight`](structs/FComposableCameraAnchorTargetWeight.md)
- [`FComposableCameraAutoDirectorRule`](structs/FComposableCameraAutoDirectorRule.md)
- [`FComposableCameraBuildMessage`](structs/FComposableCameraBuildMessage.md)
- [`FComposableCameraCompiledBoolInput`](structs/FComposableCameraCompiledBoolInput.md)
- [`FComposableCameraCompiledDoubleInput`](structs/FComposableCameraCompiledDoubleInput.md)
- [`FComposableCameraCompiledExecStep`](structs/FComposableCameraCompiledExecStep.md)
- [`FComposableCameraCompiledFloatInput`](structs/FComposableCameraCompiledFloatInput.md)
- [`FComposableCameraCompiledInt64Input`](structs/FComposableCameraCompiledInt64Input.md)
- [`FComposableCameraCompiledLayout`](structs/FComposableCameraCompiledLayout.md)
- [`FComposableCameraCompiledMathPayload`](structs/FComposableCameraCompiledMathPayload.md)
- [`FComposableCameraCompiledNodeSpan`](structs/FComposableCameraCompiledNodeSpan.md)
- [`FComposableCameraCompiledOutputPinSlot`](structs/FComposableCameraCompiledOutputPinSlot.md)
- [`FComposableCameraCompiledPinCopyOp`](structs/FComposableCameraCompiledPinCopyOp.md)
- [`FComposableCameraCompiledResetOp`](structs/FComposableCameraCompiledResetOp.md)
- [`FComposableCameraCompiledVariableRead`](structs/FComposableCameraCompiledVariableRead.md)
- [`FComposableCameraCompiledVectorInput`](structs/FComposableCameraCompiledVectorInput.md)
- [`FComposableCameraCompositionFramingNodeEvaluator`](structs/FComposableCameraCompositionFramingNodeEvaluator.md)
- [`FComposableCameraContextEntry`](structs/FComposableCameraContextEntry.md)
- [`FComposableCameraContextSnapshot`](structs/FComposableCameraContextSnapshot.md)
- [`FComposableCameraContextStackSnapshot`](structs/FComposableCameraContextStackSnapshot.md)
- [`FComposableCameraDebugDrawSink`](structs/FComposableCameraDebugDrawSink.md)
- [`FComposableCameraDebugPanel`](structs/FComposableCameraDebugPanel.md)
- [`FComposableCameraDebugPrimitive`](structs/FComposableCameraDebugPrimitive.md)
- [`FComposableCameraEvaluationCameraLifetime`](structs/FComposableCameraEvaluationCameraLifetime.md)
- [`FComposableCameraEvaluationTraceFrame`](structs/FComposableCameraEvaluationTraceFrame.md)
- [`FComposableCameraEvaluationTransitionLifetime`](structs/FComposableCameraEvaluationTransitionLifetime.md)
- [`FComposableCameraEvaluationTreeInnerNodeWrapper`](structs/FComposableCameraEvaluationTreeInnerNodeWrapper.md)
- [`FComposableCameraEvaluationTreeLeafNodeWrapper`](structs/FComposableCameraEvaluationTreeLeafNodeWrapper.md)
- [`FComposableCameraEvaluationTreeNode`](structs/FComposableCameraEvaluationTreeNode.md)
- [`FComposableCameraEvaluationTreeReferenceLeafNodeWrapper`](structs/FComposableCameraEvaluationTreeReferenceLeafNodeWrapper.md)
- [`FComposableCameraEvaluator`](structs/FComposableCameraEvaluator.md)
- [`FComposableCameraExecEntry`](structs/FComposableCameraExecEntry.md)
- [`FComposableCameraExposedParameter`](structs/FComposableCameraExposedParameter.md)
- [`FComposableCameraExposedParameterValues`](structs/FComposableCameraExposedParameterValues.md)
- [`FComposableCameraHitResult`](structs/FComposableCameraHitResult.md)
- [`FComposableCameraInertializedTransitionEvaluator`](structs/FComposableCameraInertializedTransitionEvaluator.md)
- [`FComposableCameraInstanceBinding`](structs/FComposableCameraInstanceBinding.md)
- [`FComposableCameraInstanceChannel`](structs/FComposableCameraInstanceChannel.md)
- [`FComposableCameraInstanceField`](structs/FComposableCameraInstanceField.md)
- [`FComposableCameraInstanceTime`](structs/FComposableCameraInstanceTime.md)
- [`FComposableCameraInternalVariable`](structs/FComposableCameraInternalVariable.md)
- [`FComposableCameraInterpolatorParams`](structs/FComposableCameraInterpolatorParams.md)
- [`FComposableCameraLensViewConfig`](structs/FComposableCameraLensViewConfig.md)
- [`FComposableCameraLiveDebugDrawSink`](structs/FComposableCameraLiveDebugDrawSink.md)
- [`FComposableCameraLockOnAimPointState`](structs/FComposableCameraLockOnAimPointState.md)
- [`FComposableCameraLogCapture`](structs/FComposableCameraLogCapture.md)
- [`FComposableCameraLogEntry`](structs/FComposableCameraLogEntry.md)
- [`FComposableCameraMeshActionConfig`](structs/FComposableCameraMeshActionConfig.md)
- [`FComposableCameraMeshAuthoredShape`](structs/FComposableCameraMeshAuthoredShape.md)
- [`FComposableCameraMeshEraseStamp`](structs/FComposableCameraMeshEraseStamp.md)
- [`FComposableCameraMeshGroundQueryParams`](structs/FComposableCameraMeshGroundQueryParams.md)
- [`FComposableCameraMeshLayerDefinition`](structs/FComposableCameraMeshLayerDefinition.md)
- [`FComposableCameraMeshLayerQueryResult`](structs/FComposableCameraMeshLayerQueryResult.md)
- [`FComposableCameraMeshParameterBinding`](structs/FComposableCameraMeshParameterBinding.md)
- [`FComposableCameraMeshPatchConfig`](structs/FComposableCameraMeshPatchConfig.md)
- [`FComposableCameraMeshPreviewCell`](structs/FComposableCameraMeshPreviewCell.md)
- [`FComposableCameraMeshPreviewPatch`](structs/FComposableCameraMeshPreviewPatch.md)
- [`FComposableCameraMeshSurfaceAuthoringData`](structs/FComposableCameraMeshSurfaceAuthoringData.md)
- [`FComposableCameraMeshSurfaceEditorPreview`](structs/FComposableCameraMeshSurfaceEditorPreview.md)
- [`FComposableCameraMeshSurfaceRuntimeData`](structs/FComposableCameraMeshSurfaceRuntimeData.md)
- [`FComposableCameraMixingCameraNodeCameraDefinition`](structs/FComposableCameraMixingCameraNodeCameraDefinition.md)
- [`FComposableCameraModifierData`](structs/FComposableCameraModifierData.md)
- [`FComposableCameraModifierNodeState`](structs/FComposableCameraModifierNodeState.md)
- [`FComposableCameraModifierPinOverrideBinding`](structs/FComposableCameraModifierPinOverrideBinding.md)
- [`FComposableCameraModifierPropertyDebugSnapshot`](structs/FComposableCameraModifierPropertyDebugSnapshot.md)
- [`FComposableCameraModifierPropertyState`](structs/FComposableCameraModifierPropertyState.md)
- [`FComposableCameraModifierPropertyValue`](structs/FComposableCameraModifierPropertyValue.md)
- [`FComposableCameraModifierUpdateResult`](structs/FComposableCameraModifierUpdateResult.md)
- [`FComposableCameraNearestPointsOnRaysResult`](structs/FComposableCameraNearestPointsOnRaysResult.md)
- [`FComposableCameraNodeEvaluator`](structs/FComposableCameraNodeEvaluator.md)
- [`FComposableCameraNodeEvaluatorBuilder`](structs/FComposableCameraNodeEvaluatorBuilder.md)
- [`FComposableCameraNodeEvaluatorSizeInfo`](structs/FComposableCameraNodeEvaluatorSizeInfo.md)
- [`FComposableCameraNodePinBinder`](structs/FComposableCameraNodePinBinder.md)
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
- [`FComposableCameraPerlinAxisConfig`](structs/FComposableCameraPerlinAxisConfig.md)
- [`FComposableCameraPersistentActivateParams`](structs/FComposableCameraPersistentActivateParams.md)
- [`FComposableCameraPinConnection`](structs/FComposableCameraPinConnection.md)
- [`FComposableCameraPinKey`](structs/FComposableCameraPinKey.md)
- [`FComposableCameraPinOverride`](structs/FComposableCameraPinOverride.md)
- [`FComposableCameraPose`](structs/FComposableCameraPose.md)
- [`FComposableCameraPoseHistoryEntry`](structs/FComposableCameraPoseHistoryEntry.md)
- [`FComposableCameraPrimitiveCaptureSink`](structs/FComposableCameraPrimitiveCaptureSink.md)
- [`FComposableCameraQueuedEvent`](structs/FComposableCameraQueuedEvent.md)
- [`FComposableCameraRayDefinition`](structs/FComposableCameraRayDefinition.md)
- [`FComposableCameraRayFeeler`](structs/FComposableCameraRayFeeler.md)
- [`FComposableCameraRetiredTransitionListeners`](structs/FComposableCameraRetiredTransitionListeners.md)
- [`FComposableCameraRuntimeDataBlock`](structs/FComposableCameraRuntimeDataBlock.md)
- [`FComposableCameraScreenSpaceRotationParams`](structs/FComposableCameraScreenSpaceRotationParams.md)
- [`FComposableCameraScreenSpaceTranslationParams`](structs/FComposableCameraScreenSpaceTranslationParams.md)
- [`FComposableCameraSequencerPatchOverlay`](structs/FComposableCameraSequencerPatchOverlay.md)
- [`FComposableCameraShakeSourceConfig`](structs/FComposableCameraShakeSourceConfig.md)
- [`FComposableCameraShot`](structs/FComposableCameraShot.md)
- [`FComposableCameraShotTarget`](structs/FComposableCameraShotTarget.md)
- [`FComposableCameraShotTemplate`](structs/FComposableCameraShotTemplate.md)
- [`FComposableCameraShotZoneOverlay`](structs/FComposableCameraShotZoneOverlay.md)
- [`FComposableCameraSnapshotLifetime`](structs/FComposableCameraSnapshotLifetime.md)
- [`FComposableCameraSystemModule`](structs/FComposableCameraSystemModule.md)
- [`FComposableCameraTargetInfo`](structs/FComposableCameraTargetInfo.md)
- [`FComposableCameraTracePose`](structs/FComposableCameraTracePose.md)
- [`FComposableCameraTransitionEvaluator`](structs/FComposableCameraTransitionEvaluator.md)
- [`FComposableCameraTransitionEvent`](structs/FComposableCameraTransitionEvent.md)
- [`FComposableCameraTransitionInitParams`](structs/FComposableCameraTransitionInitParams.md)
- [`FComposableCameraTransitionPairEvaluation`](structs/FComposableCameraTransitionPairEvaluation.md)
- [`FComposableCameraTransitionTableEntry`](structs/FComposableCameraTransitionTableEntry.md)
- [`FComposableCameraTreeNodeSnapshot`](structs/FComposableCameraTreeNodeSnapshot.md)
- [`FComposableCameraTypeAssetReference`](structs/FComposableCameraTypeAssetReference.md)
- [`FComposableCameraVariableNodeRecord`](structs/FComposableCameraVariableNodeRecord.md)
- [`FComposableCameraVariablePinConnection`](structs/FComposableCameraVariablePinConnection.md)
- [`FComposableCameraViewportDebug`](structs/FComposableCameraViewportDebug.md)
- [`FComposableCameraViewportDebugColors`](structs/FComposableCameraViewportDebugColors.md)
- [`FComposableCameraViewportDebugLegendEntry`](structs/FComposableCameraViewportDebugLegendEntry.md)
- [`FComposableCameraWaveAxisConfig`](structs/FComposableCameraWaveAxisConfig.md)
- [`FComposableCameraWorldPatchState`](structs/FComposableCameraWorldPatchState.md)
- [`FDeleter`](structs/FDeleter.md)
- [`FGCMutex`](structs/FGCMutex.md)
- [`FGetActiveEditorViewport`](structs/FGetActiveEditorViewport.md)
- [`FGetEditorSequencerPlaybackDeltaTime`](structs/FGetEditorSequencerPlaybackDeltaTime.md)
- [`FLegacyUObjectCameraNodeEvaluator`](structs/FLegacyUObjectCameraNodeEvaluator.md)
- [`FLegacyUObjectTransitionEvaluator`](structs/FLegacyUObjectTransitionEvaluator.md)
- [`FModifierEntry`](structs/FModifierEntry.md)
- [`FMutationRequest`](structs/FMutationRequest.md)
- [`FOctaveState`](structs/FOctaveState.md)
- [`FOpenShotEditor`](structs/FOpenShotEditor.md)
- [`FPage`](structs/FPage.md)
- [`FPerCameraInterpState`](structs/FPerCameraInterpState.md)
- [`FPerCameraMoveState`](structs/FPerCameraMoveState.md)
- [`FPerlinNoise1D`](structs/FPerlinNoise1D.md)
- [`FPlayerLayerState`](structs/FPlayerLayerState.md)
- [`FProfilePreloadState`](structs/FProfilePreloadState.md)
- [`FReleasedOverrideSlot`](structs/FReleasedOverrideSlot.md)
- [`FResolvedVolume`](structs/FResolvedVolume.md)
- [`FSample`](structs/FSample.md)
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
- [`FSpatialNode`](structs/FSpatialNode.md)
- [`FTransitionDebugSnapshot`](structs/FTransitionDebugSnapshot.md)
- [`FWaveOscillator1D`](structs/FWaveOscillator1D.md)

## Other UObjects

UObject-derived types that don't fit a more specific category.

- [`UAsyncPlayCutsceneSequence`](uobjects-other/UAsyncPlayCutsceneSequence.md)
- [`UComposableCameraAutoDirectorAirborneCondition`](uobjects-other/UComposableCameraAutoDirectorAirborneCondition.md)
- [`UComposableCameraAutoDirectorComponent`](uobjects-other/UComposableCameraAutoDirectorComponent.md)
- [`UComposableCameraAutoDirectorCompoundCondition`](uobjects-other/UComposableCameraAutoDirectorCompoundCondition.md)
- [`UComposableCameraAutoDirectorConditionBase`](uobjects-other/UComposableCameraAutoDirectorConditionBase.md)
- [`UComposableCameraAutoDirectorSpeedCondition`](uobjects-other/UComposableCameraAutoDirectorSpeedCondition.md)
- [`UComposableCameraCameraNodeBase`](uobjects-other/UComposableCameraCameraNodeBase.md)
- [`UComposableCameraComputeNodeBase`](uobjects-other/UComposableCameraComputeNodeBase.md)
- [`UComposableCameraImpulseShapeInterface`](uobjects-other/UComposableCameraImpulseShapeInterface.md)
- [`UComposableCameraImpulseSphereComponent`](uobjects-other/UComposableCameraImpulseSphereComponent.md)
- [`UComposableCameraInstance`](uobjects-other/UComposableCameraInstance.md)
- [`UComposableCameraInstanceData`](uobjects-other/UComposableCameraInstanceData.md)
- [`UComposableCameraLevelSequenceComponent`](uobjects-other/UComposableCameraLevelSequenceComponent.md)
- [`UComposableCameraMeshLayerComponent`](uobjects-other/UComposableCameraMeshLayerComponent.md)
- [`UComposableCameraMeshProfile`](uobjects-other/UComposableCameraMeshProfile.md)
- [`UComposableCameraMeshWorldSubsystem`](uobjects-other/UComposableCameraMeshWorldSubsystem.md)
- [`UComposableCameraPatchConditionBase`](uobjects-other/UComposableCameraPatchConditionBase.md)
- [`UComposableCameraPatchHandle`](uobjects-other/UComposableCameraPatchHandle.md)
- [`UComposableCameraPatchInstance`](uobjects-other/UComposableCameraPatchInstance.md)
- [`UComposableCameraPatchManager`](uobjects-other/UComposableCameraPatchManager.md)
- [`UComposableCameraRotationConstraints`](uobjects-other/UComposableCameraRotationConstraints.md)
- [`UComposableCameraScalarNodeBase`](uobjects-other/UComposableCameraScalarNodeBase.md)
- [`UComposableCameraShakeSourceComponent`](uobjects-other/UComposableCameraShakeSourceComponent.md)
- [`UComposableCameraShotAsset`](uobjects-other/UComposableCameraShotAsset.md)
- [`UComposableCameraShotTemplateLibrary`](uobjects-other/UComposableCameraShotTemplateLibrary.md)
- [`UMovieSceneComposableCameraInstanceParameterTrack`](uobjects-other/UMovieSceneComposableCameraInstanceParameterTrack.md)
- [`UMovieSceneComposableCameraInstanceSection`](uobjects-other/UMovieSceneComposableCameraInstanceSection.md)
- [`UMovieSceneComposableCameraInstanceTrack`](uobjects-other/UMovieSceneComposableCameraInstanceTrack.md)
- [`UMovieSceneComposableCameraPatchSection`](uobjects-other/UMovieSceneComposableCameraPatchSection.md)
- [`UMovieSceneComposableCameraPatchTrack`](uobjects-other/UMovieSceneComposableCameraPatchTrack.md)

## Helpers

Non-reflected helper classes and inertializer primitives.

- [`Classes`](helpers/Classes.md)
- [`ComposableCameraDebug`](helpers/ComposableCameraDebug.md)
- [`ComposableCameraIndependentPositionalInertializer`](helpers/ComposableCameraIndependentPositionalInertializer.md)
- [`ComposableCameraInitializer`](helpers/ComposableCameraInitializer.md)
- [`ComposableCameraModifier`](helpers/ComposableCameraModifier.md)
- [`ComposableCameraPolynomial`](helpers/ComposableCameraPolynomial.md)
- [`ComposableCameraRotationalInertializer`](helpers/ComposableCameraRotationalInertializer.md)
- [`ComposableCameraSystem`](helpers/ComposableCameraSystem.md)
- [`ComposableCameras`](helpers/ComposableCameras.md)
- [`ExposedBag`](helpers/ExposedBag.md)
- [`THasBaseStructure specialization`](helpers/Get______.md)
- [`Macros`](helpers/Macros.md)
- [`Namespaces`](helpers/Namespaces.md)
- [`Noise`](helpers/Noise.md)
- [`PatchEnvelope`](helpers/PatchEnvelope.md)
- [`Private`](helpers/Private.md)
- [`ShotSolver`](helpers/ShotSolver.md)
- [`StaticStruct specializations`](helpers/StaticStruct______.md)
- [`Typedefs`](helpers/Typedefs.md)

## Enumerations

All `enum class` types.

- [`Enumerations`](enumerations/Enumerations.md)

## Free Functions

Top-level macros and non-member functions.

- [`Functions`](free-functions/Functions.md)
