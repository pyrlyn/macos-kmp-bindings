package dev.pyrlyn.macos.colorsync

import kotlinx.cinterop.ExperimentalForeignApi
import platform.ApplicationServices.ColorSyncProfileGetTypeID
import platform.CoreFoundation.CFTypeID

@OptIn(ExperimentalForeignApi::class)
fun profileTypeId(): CFTypeID = ColorSyncProfileGetTypeID()
