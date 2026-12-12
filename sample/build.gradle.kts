plugins { kotlin("multiplatform") }
kotlin {
    macosArm64 { binaries.executable { entryPoint = "dev.pyrlyn.macos.sample.main" } }
    sourceSets.macosArm64Main.dependencies {
        implementation(project(":corefoundation"))
        implementation(project(":coregraphics"))
        implementation(project(":coreservices"))
        implementation(project(":lsm"))
        implementation(project(":colorsync"))
        implementation(project(":pcsc"))
        implementation(project(":openal"))
        implementation(project(":opencl"))
        implementation(project(":discrecording"))
        implementation(project(":ldap"))
        implementation(project(":kerberos"))
        implementation(project(":tcl"))
        implementation(project(":directoryservice"))
        implementation(project(":hitoolbox"))
        implementation(project(":coremediaio"))
        implementation(project(":vda"))
        implementation(project(":netfs"))
        implementation(project(":foundation"))
        implementation(project(":appkit"))
        implementation(project(":sqlite"))
        implementation(project(":xslt"))
        implementation(project(":editline"))
        implementation(project(":menu"))
        implementation(project(":expat"))
    }
}
