package dev.pyrlyn.macos.foundation

import kotlinx.cinterop.ExperimentalForeignApi
import platform.Foundation.NSUUID
import platform.darwin.NSObject

@OptIn(ExperimentalForeignApi::class)
fun parseUUID(value: String): NSUUID = NSUUID(value)

@OptIn(ExperimentalForeignApi::class)
fun objectDescription(value: NSObject): String = value.description().orEmpty()
