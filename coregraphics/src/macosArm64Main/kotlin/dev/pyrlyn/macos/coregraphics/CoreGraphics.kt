package dev.pyrlyn.macos.coregraphics

import kotlinx.cinterop.ExperimentalForeignApi
import platform.CoreGraphics.CGRectMake
import platform.CoreGraphics.CGRectGetWidth

@OptIn(ExperimentalForeignApi::class)
fun rectangleWidth(width: Double): Double = CGRectGetWidth(CGRectMake(0.0, 0.0, width, 10.0))
