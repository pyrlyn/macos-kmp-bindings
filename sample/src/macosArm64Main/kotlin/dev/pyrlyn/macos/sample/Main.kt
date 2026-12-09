package dev.pyrlyn.macos.sample

import dev.pyrlyn.macos.corefoundation.stringTypeId
import dev.pyrlyn.macos.coregraphics.rectangleWidth
import dev.pyrlyn.macos.coreservices.pngConformsToImage
import dev.pyrlyn.macos.lsm.LSMTextGetTypeID
import dev.pyrlyn.macos.lsm.mapTypeId
import kotlinx.cinterop.ExperimentalForeignApi
import platform.CoreFoundation.CFTypeID

@OptIn(ExperimentalForeignApi::class)
fun main() {
    val stringId: CFTypeID = stringTypeId()
    val mapId: CFTypeID = mapTypeId()
    val textId: CFTypeID = LSMTextGetTypeID()
    check(stringId != 0uL && mapId != 0uL && textId != 0uL)
    check(setOf(stringId, mapId, textId).size == 3)
    check(rectangleWidth(47.0) == 47.0)
    check(pngConformsToImage())
    println("PASS: CoreFoundation, CoreGraphics, CoreServices and Natigen LSM")
}
