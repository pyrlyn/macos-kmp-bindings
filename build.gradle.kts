import groovy.json.JsonSlurper
import org.jetbrains.kotlin.gradle.dsl.KotlinMultiplatformExtension

plugins {
    kotlin("multiplatform") version "2.5.0" apply false
}
allprojects {
    group = "dev.pyrlyn.macos"
    version = "0.1.0-sdk27.2"
}
val frameworkCatalog = file("tools/frameworks.json")
val generatedModules = (JsonSlurper().parse(frameworkCatalog) as Map<*, *>).keys
subprojects {
    if (name in generatedModules) {
        val module = name
        pluginManager.withPlugin("org.jetbrains.kotlin.multiplatform") {
            val definition = layout.buildDirectory.file("generated/$module.def")
            val natigen = providers.gradleProperty("natigen").orElse("natigen")
            val generateDefinition = tasks.register<Exec>("generateDefinition") {
                workingDir(rootProject.projectDir)
                inputs.files(rootProject.file("tools/generate_framework.py"), frameworkCatalog)
                inputs.property("natigen", natigen)
                outputs.file(definition)
                // Preserve local SDK changes rather than letting Gradle cache a stale definition.
                outputs.upToDateWhen { false }
                commandLine("python3", "tools/generate_framework.py", "--module", module, "--natigen", natigen.get(), "--target", "macos_arm64", "--output", definition.get().asFile.absolutePath)
            }
            extensions.configure<KotlinMultiplatformExtension> {
                macosArm64 {
                    compilations.getByName("main") {
                        cinterops.create(module) { definitionFile.set(definition) }
                    }
                }
            }
            tasks.named("cinterop${module.replaceFirstChar { it.uppercase() }}MacosArm64") { dependsOn(generateDefinition) }
        }
    }
}

tasks.register<Exec>("verifyGeneratedLinks") {
    dependsOn(":sample:linkDebugExecutableMacosArm64")
    workingDir(rootProject.projectDir)
    commandLine("python3", "tools/verify_link_matrix.py", "--target", "macos_arm64", "--output", ".build/link-macos_arm64.json")
}
