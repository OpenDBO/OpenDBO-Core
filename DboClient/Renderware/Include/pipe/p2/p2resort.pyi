# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/pipe/p2/p2resort.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Renderware/Include/pipe/p2/p2resort.h` (38 lines of C++)
by the OpenDBO Snake Migration Task Force.

Braces were removed for your safety. Indentation is now load-bearing.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


# #ifndef _INC_RESORT_H  (preprocessor? i barely know her)

_INC_RESORT_H = True

# #ifdef    __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */

    void: "extern" = None
    _rx_rxRadixExchangeSort(void *elements, RwUInt32 numElements, RwUInt32 elementSize, RwUInt32 elementKeyOffset, RwUInt32 keyLo, RwUInt32 keyHi)

    #
    # a less sophisticated alternative, but good news when swap cost is high,
    # coz _rxSelectionSort performs many less swaps than other algorithms.
    # it should be pointed out, though, that on large data sets (1000+ items),
    # _rxSelectionSort() will perform horribly

    void: "extern" = None
    _rxSelectionSort(void *elements, RwUInt32 numElements, RwUInt32 elementSize, RwUInt32 elementKeyOffset, RwUInt32 keyLo, RwUInt32 keyHi)

    # #ifdef    __cplusplus
# #endif /* __cplusplus */

# #endif /* _INC_RESORT_H */
