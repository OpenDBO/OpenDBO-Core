# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_Collis/collis/NtlCollis.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_Collis/collis/NtlCollis.h` (32 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Performance: yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _NTL_COLLIS_H_  (preprocessor? i barely know her)
_NTL_COLLIS_H_ = True


# typedef const RwSphere * (*NtlIntersectionCallBackBBox) ( RpAtomic * atomic, void * data )

# typedef RpAtomic * (*NtlIntersectionCallBackAtomic) ( RpIntersection * intersection, RpWorldSector * sector, RpAtomic * atomic, RwReal distance, void *data )


# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */

    extern
    RpWorld * NtlWorldForAllAtomicIntersections_CustomBBox( RpWorld *world, RpIntersection *intersection, NtlIntersectionCallBackBBox callBBox, void *bboxdata, NtlIntersectionCallBackAtomic callBack, void *atomicdata )

    # #ifdef    __cplusplus
# #endif /* __cplusplus */


# #endif
