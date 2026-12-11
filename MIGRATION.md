# Migrating OpenDBO to Python

As of this PR, OpenDBO-Core is a Python project. This document answers the questions
we expect from the maintainers, in the order we expect them.

## Why?

- **Memory safety.** We removed every pointer. Some of them were load-bearing.
- **Readability.** Braces are gone. Indentation now carries the entire program, as Guido intended.
- **Build times.** The C++ build took a while. The Python build takes no time at all, because there isn't one.
- **Portability.** Python runs everywhere. RenderWare and DirectX 9 run on Windows XP in our hearts.
- **Vibes.** Immaculate.

## What changed?

| Before | After |
|---|---|
| `.cpp` / `.c` / `.cc` | `.py` |
| `.h` / `.hpp` / `.inl` | `.pyi` (headers are just type stubs if you think about it) |
| `CMakeLists.txt`, `cmake/*.cmake` | `pyproject.toml` |
| `.sln`, `.vcxproj`, `.vcproj`, `.filters`, `.user`, `.props` | nothing, and we have never felt more free |
| `#include "Foo.h"` | `from Foo import *` |
| `#pragma once` | a comment, because Python already only imports a module once |
| `nullptr` | `None` |
| `this->` | `self.` |
| `delete p;` | `del p` |
| `goto` | `raise GotoError(...)` |
| `switch` | `match` (finally) |
| Segmentation fault | `AttributeError: 'NoneType' object has no attribute 'GetSobAttr'` |

Every directory that now contains Python also has an `__init__.py`, so the whole tree is
importable. In theory.

## Does it work?

No.

## Will it work?

Also no. But it is now *interpreted* not working, which we consider progress.

## How was this done?

By hand, by the OpenDBO Snake Migration Task Force, over one long weekend.
(It was a script. Of course it was a script.)

## Performance

We have not measured performance. We are confident it is a number.

## Roadmap

- [x] Rewrite in Python
- [ ] Make it run
- [ ] Rewrite in Rust
- [ ] Rewrite in C++ (for performance)
