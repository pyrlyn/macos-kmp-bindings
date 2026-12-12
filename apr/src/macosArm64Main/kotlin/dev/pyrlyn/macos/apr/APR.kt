package dev.pyrlyn.macos.apr

import kotlinx.cinterop.*

@OptIn(ExperimentalForeignApi::class)
fun versionPair(): Pair<String?, String?> = apr_version_string()?.toKString() to apu_version_string()?.toKString()

@OptIn(ExperimentalForeignApi::class)
fun syntheticBase64RoundTrip(): Boolean = memScoped {
    val input = "hello"
    val encoded = allocArray<ByteVar>(apr_base64_encode_len(input.length))
    apr_base64_encode(encoded, input, input.length)
    val text = encoded.toKString()
    val decoded = allocArray<ByteVar>(apr_base64_decode_len(text))
    apr_base64_decode(decoded, text)
    text == "aGVsbG8=" && decoded.toKString() == input
}
