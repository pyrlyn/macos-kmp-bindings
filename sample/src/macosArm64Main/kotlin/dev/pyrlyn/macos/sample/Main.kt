package dev.pyrlyn.macos.sample

import dev.pyrlyn.macos.corefoundation.stringTypeId
import dev.pyrlyn.macos.coregraphics.rectangleWidth
import dev.pyrlyn.macos.coreservices.pngConformsToImage
import dev.pyrlyn.macos.lsm.LSMTextGetTypeID
import dev.pyrlyn.macos.lsm.mapTypeId
import dev.pyrlyn.macos.colorsync.profileTypeId
import dev.pyrlyn.macos.pcsc.statusDescription
import dev.pyrlyn.macos.openal.alGetError
import dev.pyrlyn.macos.openal.AL_NO_ERROR
import dev.pyrlyn.macos.openal.AL_INVALID_OPERATION
import dev.pyrlyn.macos.opencl.invalidArgumentStatus
import dev.pyrlyn.macos.opencl.CL_INVALID_VALUE
import dev.pyrlyn.macos.discrecording.DRBurnGetTypeID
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
    val colorId: CFTypeID = profileTypeId()
    val discId: CFTypeID = DRBurnGetTypeID()
    check(colorId != 0uL) { "ColorSync did not return a registered CF type" }
    if (discId == 0uL) {
        println("BLOCKED: DiscRecording DRBurnGetTypeID returned 0; runtime functionality not established")
    } else {
        check(discId != colorId) { "DiscRecording and ColorSync type identifiers must differ" }
        println("PASS: DiscRecording representative type ID")
    }
    check(!statusDescription(0).isNullOrEmpty()) { "PCSC status lookup returned no description" }
    val alStatus = alGetError()
    println("OpenAL status=$alStatus")
    check(alStatus in setOf(AL_NO_ERROR, AL_INVALID_OPERATION))
    val clStatus = invalidArgumentStatus()
    println("OpenCL invalid argument status=$clStatus")
    check(clStatus == CL_INVALID_VALUE)
    println("PASS: ColorSync reuse, PCSC, OpenAL and OpenCL")
}
