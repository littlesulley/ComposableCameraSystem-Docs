# Composable Camera Math Nodes { #composable-camera-math-nodes }

The Math palette supplies stateless Start-chain nodes that publish data without changing the camera pose. Their results are current only after the node's execution step, so wire and order producers before consumers.

| Node | Result |
| --- | --- |
| `UComposableCameraScalarMathNode` | Float arithmetic: Add, Subtract, Multiply, Divide, Minimum, Maximum, or Absolute. |
| `UComposableCameraClampNode` | A float clamped to sorted limits. |
| `UComposableCameraRemapNode` | A float remapped between ranges, optionally clamped. |
| `UComposableCameraLerpNode` | A float interpolation, optionally with clamped alpha. |
| `UComposableCameraCurveSampleNode` | A `UCurveFloat` sample or its fallback value. |
| `UComposableCameraSelectNode` | One of two float values selected by a bool. |
| `UComposableCameraFloatToDoubleNode` | An explicit float-to-double conversion. |
| `UComposableCameraDoubleToFloatNode` | A saturating double-to-float conversion; non-finite input becomes zero. |

`UComposableCameraScalarMathNode` uses `EComposableCameraScalarOperation`; division returns `DivideByZeroValue` when its divisor is near zero. All scalar nodes publish zero for a non-finite result. Mixed float/double graph wires are invalid: insert a conversion node instead.
