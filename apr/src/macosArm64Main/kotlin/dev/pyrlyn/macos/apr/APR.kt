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

@OptIn(ExperimentalForeignApi::class)
fun syntheticPatternMatches(): Boolean =
    apr_fnmatch("sample-?.txt", "sample-a.txt", 0) == APR_SUCCESS &&
        apr_fnmatch("sample-?.txt", "sample-ab.txt", 0) == APR_FNM_NOMATCH

@OptIn(ExperimentalForeignApi::class)
fun syntheticHttpDateMatches(): Boolean =
    apr_date_parse_http("Sun, 06 Nov 1994 08:49:37 GMT") == 784111777000000L &&
        apr_date_parse_http("not-a-date") == 0L
