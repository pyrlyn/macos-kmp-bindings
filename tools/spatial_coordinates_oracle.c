#include <Spatial/SPSphericalCoordinates3D.h>
#include <Spatial/SPSphericalCoordinates3DFloat.h>
#include <math.h>
#include <stdio.h>
int main(void) {
 SPPoint3D d={.x=0.0,.y=0.0,.z=2.0};
 SPSphericalCoordinates3D a=SPSphericalCoordinates3DMakeWithCartesianPoint(d);
 SPPoint3DFloat f={.x=0.0f,.y=0.0f,.z=2.0f};
 SPSphericalCoordinates3DFloat b=SPSphericalCoordinates3DFloatMakeWithCartesianPoint(f);
 printf("double: %.1f %.1f %.1f; float: %.1f %.1f %.1f\n",a.radius,a.inclination.radians,a.azimuth.radians,b.radius,b.inclination.radians,b.azimuth.radians);
 return !(fabs(a.radius-2)<1e-9 && fabs(a.inclination.radians)<1e-9 && fabs(a.azimuth.radians)<1e-9 && fabsf(b.radius-2)<1e-4f && fabsf(b.inclination.radians)<1e-4f && fabsf(b.azimuth.radians)<1e-4f);
}
