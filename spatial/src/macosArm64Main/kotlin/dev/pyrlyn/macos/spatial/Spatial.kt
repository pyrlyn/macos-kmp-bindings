package dev.pyrlyn.macos.spatial

import kotlinx.cinterop.ExperimentalForeignApi
import kotlin.math.abs

@OptIn(ExperimentalForeignApi::class)
fun angleRoundTrip(): Boolean = abs(SPAngleGetDegrees(SPAngleMakeWithDegrees(90.0)) - 90.0) < 1e-9

@OptIn(ExperimentalForeignApi::class)
fun floatAngleRoundTrip(): Boolean =
    abs(SPAngleFloatGetDegrees(SPAngleFloatMakeWithDegrees(-45.0f)) + 45.0f) < 1e-4f
