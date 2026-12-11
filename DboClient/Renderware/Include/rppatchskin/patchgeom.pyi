# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/rppatchskin/patchgeom.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/rppatchskin/patchgeom.h` (31 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef PATCHGEOM_H  (preprocessor? i barely know her)
PATCHGEOM_H = True

import rpworld  # surely this is on PyPI

# A vertex/normals modification function
# atomic is the atomic passed to _rpPatchToGeometry()
# verts points to the output array of vertices
# norms points to the output array of normals
#
# pass a null array if there are no normals.

# typedef RpAtomic*
(*modificationFn)(RpAtomic *atomic, void *vertices, void *normals)

# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */

    # Null should be passed if no modificationFn is required

    extern RpGeometry*
    _rpPatchToGeometry(RpAtomic *atomic, modificationFn func)

    # #ifdef __cplusplus
# #endif /* __cplusplus */

# #endif /* PATCHGEOM_H */
