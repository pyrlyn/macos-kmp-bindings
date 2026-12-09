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

@OptIn(ExperimentalForeignApi::class)
private fun MemScope.xmlChars(text: String): CPointer<UByteVar> =
    text.cstr.getPointer(this).reinterpret<UByteVar>()

@OptIn(ExperimentalForeignApi::class)
fun syntheticXPathMatches(): Boolean = memScoped {
    val doc = xmlNewDoc(xmlChars("1.0")) ?: return@memScoped false
    try {
        val root = xmlNewNode(null, xmlChars("sample")) ?: return@memScoped false
        xmlDocSetRootElement(doc, root)
        val context = xmlXPathNewContext(doc) ?: return@memScoped false
        try {
            val result = xmlXPathEvalExpression(xmlChars("count(/sample)"), context)
                ?: return@memScoped false
            try {
                result.pointed.floatval == 1.0
            } finally {
                xmlXPathFreeObject(result)
            }
        } finally {
            xmlXPathFreeContext(context)
        }
    } finally {
        xmlFreeDoc(doc)
    }
}

@OptIn(ExperimentalForeignApi::class)
fun syntheticWriterMatches(): Boolean = memScoped {
    val buffer = xmlBufferCreate() ?: return@memScoped false
    try {
        val writer = xmlNewTextWriterMemory(buffer, 0) ?: return@memScoped false
        val written = try {
            xmlTextWriterStartElement(writer, xmlChars("sample")) >= 0 &&
                xmlTextWriterWriteString(writer, xmlChars("hello & world")) >= 0 &&
                xmlTextWriterEndElement(writer) >= 0 && xmlTextWriterFlush(writer) >= 0
        } finally {
            xmlFreeTextWriter(writer)
        }
        written && xmlBufferContent(buffer)?.reinterpret<ByteVar>()?.toKString() ==
            "<sample>hello &amp; world</sample>"
    } finally {
        xmlBufferFree(buffer)
    }
}

@OptIn(ExperimentalForeignApi::class)
fun syntheticCharacterValidityMatches(): Boolean =
    xmlIsChar('A'.code.toUInt()) == 1 && xmlIsChar(0x00E9u) == 1 &&
        xmlIsChar(0u) == 0 && xmlIsChar(0xD800u) == 0
