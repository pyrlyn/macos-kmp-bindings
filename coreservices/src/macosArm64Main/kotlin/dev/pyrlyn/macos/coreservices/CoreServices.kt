package dev.pyrlyn.macos.coreservices

import kotlinx.cinterop.ExperimentalForeignApi
import platform.CoreServices.UTTypeConformsTo
import platform.CoreServices.kUTTypePNG
import platform.CoreServices.kUTTypeImage

@OptIn(ExperimentalForeignApi::class)
fun pngConformsToImage(): Boolean = UTTypeConformsTo(kUTTypePNG, kUTTypeImage)
