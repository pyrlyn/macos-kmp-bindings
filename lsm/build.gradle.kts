plugins { kotlin("multiplatform") }
val definition = layout.buildDirectory.file("generated/lsm.def")
val natigen = providers.gradleProperty("natigen").orElse("natigen")
val generateDefinition = tasks.register<Exec>("generateDefinition") {
    workingDir(rootProject.projectDir)
    inputs.file(rootProject.file("tools/generate_lsm.py"))
    inputs.property("natigen", natigen)
    outputs.file(definition)
    // SDK changes outside Gradle's input tree must not leave a stale definition.
    outputs.upToDateWhen { false }
    commandLine("python3", "tools/generate_lsm.py", "--natigen", natigen.get(), "--target", "macos_arm64", "--output", definition.get().asFile.absolutePath)
}
kotlin {
    macosArm64 {
        compilations.getByName("main") {
            cinterops.create("lsm") { definitionFile.set(definition) }
        }
    }
}
tasks.named("cinteropLsmMacosArm64") { dependsOn(generateDefinition) }
