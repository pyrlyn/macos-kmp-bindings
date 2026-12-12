package dev.pyrlyn.macos.expat

import kotlinx.cinterop.ExperimentalForeignApi
import kotlinx.cinterop.toKString
import platform.osx.XML_ExpatVersion

@OptIn(ExperimentalForeignApi::class)
fun expatVersion(): String? = XML_ExpatVersion()?.toKString()
