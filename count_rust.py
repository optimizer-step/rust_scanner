import sysconfig
from importlib.machinery import EXTENSION_SUFFIXES
from pathlib import Path

folders = {Path(sysconfig.get_paths()[key]) for key in ("purelib", "platlib")}
ENGINE_TYPES = (".pyd", ".dll", ".so", ".dylib")
RUST_SIGNS = (b"/rustc/", b"rust_panic", b"rust_begin_unwind")

packages = [info for folder in folders for info in folder.glob("*.dist-info")]
compiled, rust = [], []
by_maturin = 0
total_bytes = torch_bytes = rust_bytes = 0

for info in packages:
    record = info / "RECORD"
    if not record.exists():
        continue
    files = [info.parent / line.split(",")[0] for line in record.read_text(errors="ignore").splitlines()]
    engines = [f for f in files if f.name.endswith(ENGINE_TYPES) and f.exists()]
    if not engines:
        continue
    name = info.name.split("-")[0]
    size = sum(f.stat().st_size for f in engines)
    compiled.append(name)
    total_bytes += size
    if name == "torch":
        torch_bytes = size

    wheel = info / "WHEEL"
    built_by = wheel.read_text(errors="ignore") if wheel.exists() else ""
    modules = [f for f in engines if f.name.endswith(tuple(EXTENSION_SUFFIXES))]
    has_signs = any(sign in f.read_bytes() for f in modules for sign in RUST_SIGNS)
    if "maturin" in built_by or has_signs:
        rust.append(name)
        rust_bytes += size
        by_maturin += "maturin" in built_by

print("Packages installed    :", len(packages))
print("With compiled code    :", len(compiled))
print("Rust-built            :", len(rust))
print(sorted(rust))
print(f"Compiled code: {total_bytes / 1e9:.2f} GB | PyTorch: {torch_bytes / 1e9:.2f} GB | Rust: {rust_bytes / 1e6:.0f} MB")
print("Packed by maturin     :", by_maturin)
print(f"My laptop: {len(rust)} of {len(compiled)} compiled packages are Rust")
