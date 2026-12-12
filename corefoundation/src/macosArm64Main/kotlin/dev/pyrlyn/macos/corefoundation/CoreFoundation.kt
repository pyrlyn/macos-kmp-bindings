package dev.pyrlyn.macos.corefoundation

import kotlinx.cinterop.ExperimentalForeignApi
import platform.CoreFoundation.CFStringGetTypeID
import platform.CoreFoundation.CFTypeID

@OptIn(ExperimentalForeignApi::class)
fun stringTypeId(): CFTypeID = CFStringGetTypeID()
