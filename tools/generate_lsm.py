#!/usr/bin/env python3
"""Generate an LSM cinterop definition using local SDK and pinned Natigen."""
import argparse
import subprocess
from pathlib import Path


def generate(natigen, target, output, check=False):
    sdk = Path(subprocess.check_output(["xcrun", "--sdk", "macosx", "--show-sdk-path"], text=True).strip())
    frameworks = sdk / "System" / "Library" / "Frameworks"
    header = frameworks / "LatentSemanticMapping.framework" / "Headers" / "LatentSemanticMapping.h"
    if not header.is_file() or not header.resolve().is_relative_to(frameworks.resolve()):
        raise RuntimeError("Reviewed public LSM header missing")
    if subprocess.check_output([natigen, "--version"], text=True).strip() != "natigen 0.1.0":
        raise RuntimeError("Expected Natigen 0.1.0")
    output.parent.mkdir(parents=True, exist_ok=True)
    triple = {"macos_arm64": "arm64-apple-macos", "macos_x64": "x86_64-apple-macos"}[target]
    args = [natigen, str(header), "--language=c", f"--target={triple}", "--compiler-opt=-isysroot", f"--compiler-opt={sdk}", f"--compiler-opt=-F{frameworks}", "--package=dev.pyrlyn.macos.lsm", "--linker-opt=-framework", "--linker-opt=LatentSemanticMapping", "-o", str(output)]
    if check:
        args.append("--check")
    subprocess.run(args, check=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--natigen", required=True)
    parser.add_argument("--target", choices=("macos_arm64", "macos_x64"), required=True)
    parser.add_argument("--output", type=Path, required=True)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    generate(args.natigen, args.target, args.output, args.check)


if __name__ == "__main__":
    main()
