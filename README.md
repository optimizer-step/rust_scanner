# rust_scanner

How much of your Python AI setup is really Rust?

`count_rust.py` opens every package installed in the Python environment you run it with and counts:

- packages that ship compiled code (`.pyd`, `.dll`, `.so`, `.dylib`)
- how many of those are Rust-built
- the size of that compiled code: all of it, PyTorch alone, and the Rust part
- how many Rust packages were packed with maturin

Made for the Optimizer Step YouTube channel: https://www.youtube.com/@optimizerstep

## Run it

Use the Python you use for AI work (activate your conda env or venv first), then:

```
python count_rust.py
```

Nothing to install. It only reads files.

## Example output (my laptop, 28 Nov 2026)

```
Packages installed    : 218
With compiled code    : 60
Rust-built            : 12
['bcrypt', 'chromadb', 'hf_xet', 'jiter', 'orjson', 'pydantic_core', 'pywinpty', 'rpds_py', 'safetensors', 'tokenizers', 'uuid_utils', 'watchfiles']
Compiled code: 3.19 GB | PyTorch: 2.72 GB | Rust: 92 MB
Packed by maturin     : 11
My laptop: 12 of 60 compiled packages are Rust
```

## How it decides "Rust"

A package counts as Rust-built if its wheel says it was built by maturin, or if one of its extension modules contains Rust's panic strings (`/rustc/`, `rust_panic`, `rust_begin_unwind`). This is a quick check, not a proof: a package that hides those strings can be missed.

Counts are per package. One package can hold several compiled files.

## Platforms

Written for Windows, macOS and Linux. Tested on Windows so far.

Post your result in the video's comments: how many of your compiled packages are Rust?
