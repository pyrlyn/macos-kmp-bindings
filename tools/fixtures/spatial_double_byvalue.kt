@file:OptIn(kotlinx.cinterop.ExperimentalForeignApi::class)

import dev.pyrlyn.macos.spatial.SPPoint3D
import dev.pyrlyn.macos.spatial.SPSphericalCoordinates3DMakeWithCartesianPoint
import kotlinx.cinterop.cValue
import kotlinx.cinterop.useContents

// A minimal direct consumer of the public generated double-precision API.
fun radiusFromPoint(): Double =
    SPSphericalCoordinates3DMakeWithCartesianPoint(
        cValue<SPPoint3D> { x = 0.0; y = 0.0; z = 2.0 }
    ).useContents { radius }
