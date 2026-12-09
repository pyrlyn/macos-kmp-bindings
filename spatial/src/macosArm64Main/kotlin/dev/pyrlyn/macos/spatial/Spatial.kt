package dev.pyrlyn.macos.spatial

import kotlinx.cinterop.ExperimentalForeignApi
import kotlin.math.abs

@OptIn(ExperimentalForeignApi::class)
fun angleRoundTrip(): Boolean = abs(SPAngleGetDegrees(SPAngleMakeWithDegrees(90.0)) - 90.0) < 1e-9
