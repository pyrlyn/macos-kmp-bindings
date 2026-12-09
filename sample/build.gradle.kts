plugins { kotlin("multiplatform") }
kotlin {
    macosArm64 { binaries.executable { entryPoint = "dev.pyrlyn.macos.sample.main" } }
    sourceSets.macosArm64Main.dependencies {
        implementation(project(":corefoundation"))
        implementation(project(":coregraphics"))
        implementation(project(":coreservices"))
        implementation(project(":lsm"))
    }
}
