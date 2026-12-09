package dev.pyrlyn.macos.appkit

import kotlinx.cinterop.ExperimentalForeignApi
import platform.AppKit.NSColor

@OptIn(ExperimentalForeignApi::class)
fun testColor(): NSColor = NSColor.colorWithSRGBRed(0.25, 0.5, 0.75, 1.0)
