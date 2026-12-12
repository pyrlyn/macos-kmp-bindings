package dev.pyrlyn.macos.icu

import kotlinx.cinterop.*

@OptIn(ExperimentalForeignApi::class)
fun icuVersion(): String = memScoped {
    val version = allocArray<UByteVar>(U_MAX_VERSION_LENGTH)
    val text = allocArray<ByteVar>(U_MAX_VERSION_STRING_LENGTH)
    u_getVersion(version)
    u_versionToString(version, text)
    text.toKString()
}
