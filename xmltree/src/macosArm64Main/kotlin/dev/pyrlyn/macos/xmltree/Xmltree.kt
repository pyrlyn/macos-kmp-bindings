package dev.pyrlyn.macos.xmltree

import kotlinx.cinterop.*

@OptIn(ExperimentalForeignApi::class)
fun syntheticTreeRoundTrip(): Boolean = memScoped {
    val version = "1.0".cstr.getPointer(this).reinterpret<UByteVar>()
    val name = "sample".cstr.getPointer(this).reinterpret<UByteVar>()
    val doc = xmlNewDoc(version) ?: return@memScoped false
    try {
        val root = xmlNewNode(null, name) ?: return@memScoped false
        xmlDocSetRootElement(doc, root)
        val returned = xmlDocGetRootElement(doc)
        returned == root && xmlStrEqual(returned?.pointed?.name, name) == 1
    } finally {
        xmlFreeDoc(doc)
    }
}
