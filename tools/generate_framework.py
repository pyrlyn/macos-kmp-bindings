#!/usr/bin/env python3
"""Generate a reviewed public framework's cinterop definition from a local SDK."""
import argparse
import json
import subprocess
from pathlib import Path

CATALOG = Path(__file__).with_name("frameworks.json")
TARGETS = {"macos_arm64": "arm64-apple-macos", "macos_x64": "x86_64-apple-macos"}


def generate(module, natigen, target, output, check=False):
    catalog = json.loads(CATALOG.read_text())
    selected = catalog[module]
    sdk = Path(subprocess.check_output(["xcrun", "--sdk", "macosx", "--show-sdk-path"], text=True).strip())
    frameworks = sdk / "System" / "Library" / "Frameworks"
    framework = selected["framework"]
    boundary = sdk / "usr" / "include" if selected.get("header_root") == "sdk_include" else frameworks
    root = boundary
    if selected.get("header_root") != "sdk_include":
        parts = framework.split("/")
        for index, part in enumerate(parts):
            root /= f"{part}.framework"
            root /= "Headers" if index == len(parts) - 1 else "Frameworks"
    headers = [root / name for name in selected.get("headers", [selected["header"]])]
    if not root.resolve().is_relative_to(boundary.resolve()) or not boundary.resolve().is_relative_to(sdk.resolve()) or not headers or any(not header.is_file() or not header.resolve().is_relative_to(root.resolve()) for header in headers):
        raise RuntimeError(f"Reviewed public header missing: {module}")
    if subprocess.check_output([natigen, "--version"], text=True).strip() != "natigen 0.1.0":
        raise RuntimeError("Expected Natigen 0.1.0")
    output.parent.mkdir(parents=True, exist_ok=True)
    args = [natigen, *map(str, headers), "--language=c", f"--target={TARGETS[target]}", "--compiler-opt=-isysroot", f"--compiler-opt={sdk}", f"--compiler-opt=-F{frameworks}", f"--package=dev.pyrlyn.macos.{module}"]
    args.extend(f"--compiler-opt={flag}" for flag in selected.get("compiler_opts", []))
    include_root = sdk / "usr" / "include"
    for relative in selected.get("sdk_include_dirs", []):
        directory = include_root / relative
        if not directory.is_dir() or not directory.resolve().is_relative_to(include_root.resolve()):
            raise RuntimeError(f"Reviewed SDK include directory missing: {module}")
        args.append(f"--compiler-opt=-I{directory}")
    args.extend(f"--linker-opt={flag}" for flag in selected.get("linker_opts", ["-framework", framework]))
    args.extend(["-o", str(output)])
    if check:
        args.append("--check")
    subprocess.run(args, check=True)


def main(default_module=None):
    parser = argparse.ArgumentParser(description=__doc__)
    if default_module is None:
        parser.add_argument("--module", choices=tuple(json.loads(CATALOG.read_text())), required=True)
    parser.add_argument("--natigen", required=True)
    parser.add_argument("--target", choices=tuple(TARGETS), required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    generate(default_module or args.module, args.natigen, args.target, args.output, args.check)


if __name__ == "__main__":
    main()
