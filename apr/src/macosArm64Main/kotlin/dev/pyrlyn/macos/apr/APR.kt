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

@OptIn(ExperimentalForeignApi::class)
fun syntheticCStringMatches(): Boolean = memScoped {
    val number = alloc<LongVar>()
    apr_cstr_casecmp("Example", "example") == 0 &&
        apr_cstr_casecmp("example", "other") != 0 &&
        apr_cstr_atoi64(number.ptr, "-42") == APR_SUCCESS && number.value == -42L &&
        apr_cstr_atoi64(number.ptr, "not-a-number") != APR_SUCCESS
}

@OptIn(ExperimentalForeignApi::class)
fun syntheticEntityEscapingMatches(): Boolean = memScoped {
    val text = "A&B"
    val length = alloc<ULongVar>()
    if (apr_escape_entity(null, text, text.length.toLong(), 0, length.ptr) != APR_SUCCESS ||
        length.value != 8uL) return@memScoped false
    val buffer = allocArray<ByteVar>(length.value.toInt())
    apr_escape_entity(buffer, text, text.length.toLong(), 0, length.ptr) == APR_SUCCESS &&
        buffer.toKString() == "A&amp;B"
}

@OptIn(ExperimentalForeignApi::class)
fun syntheticPrecompiledPatternMatches(): Boolean = memScoped {
    if (apr_initialize() != APR_SUCCESS) return@memScoped false
    try {
        val pool = alloc<CPointerVar<cnames.structs.apr_pool_t>>()
        if (apr_pool_create_ex(pool.ptr, null, null, null) != APR_SUCCESS) return@memScoped false
        try {
            // APR retains the pattern input; keep its native storage alive until the pool is destroyed.
            val patternText = "cat".cstr.getPointer(this)
            val pattern = apr_strmatch_precompile(pool.value, patternText, 1) ?: return@memScoped false
            val compare = pattern.pointed.compare ?: return@memScoped false
            val text = "a cat sat".cstr.getPointer(this)
            val noMatch = "a dog sat".cstr.getPointer(this)
            val result = compare(pattern, text, 9uL)
            result?.toKString() == "cat sat" && compare(pattern, noMatch, 9uL) == null
        } finally {
            apr_pool_destroy(pool.value)
        }
    } finally {
        apr_terminate()
    }
}

@OptIn(ExperimentalForeignApi::class)
fun syntheticNaturalSortMatches(): Boolean =
    apr_strnatcmp("file2", "file10") < 0 &&
        apr_strnatcmp("file10", "file2") > 0 &&
        apr_strnatcasecmp("FILE2", "file2") == 0

@OptIn(ExperimentalForeignApi::class)
fun syntheticHashMatches(): Boolean = memScoped {
    if (apr_initialize() != APR_SUCCESS) return@memScoped false
    try {
        val pool = alloc<CPointerVar<cnames.structs.apr_pool_t>>()
        if (apr_pool_create_ex(pool.ptr, null, null, null) != APR_SUCCESS) return@memScoped false
        try {
            val table = apr_hash_make(pool.value) ?: return@memScoped false
            // The table retains key/value pointers; both remain alive through pool destruction.
            val key = "sample".cstr.getPointer(this)
            val value = "local".cstr.getPointer(this)
            val absent = "absent".cstr.getPointer(this)
            apr_hash_set(table, key, 6L, value)
            if (apr_hash_count(table) != 1u ||
                apr_hash_get(table, key, 6L)?.reinterpret<ByteVar>()?.toKString() != "local" ||
                apr_hash_get(table, absent, 6L) != null) return@memScoped false
            apr_hash_set(table, key, 6L, null)
            apr_hash_count(table) == 0u && apr_hash_get(table, key, 6L) == null
        } finally {
            apr_pool_destroy(pool.value)
        }
    } finally {
        apr_terminate()
    }
}
