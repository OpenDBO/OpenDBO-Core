# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlPathEngine/FullSource/code/libs/Geometry/interface/tPoint3_Header.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlPathEngine/FullSource/code/libs/Geometry/interface/tPoint3_Header.h` (19 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401



cPointTraits = object  # forward declaration (python: "what is a forward declaration")

# #ifdef RANGE_CHECKING  (preprocessor? i barely know her)

# template <class T> class cCheckedPoint3  (duck typing has entered the chat)
tPoint3 = cCheckedPoint3<cPointTraits>

# #else

# template <class T> class cUncheckedPoint3  (duck typing has entered the chat)
tPoint3 = cUncheckedPoint3<cPointTraits>

# #endif

#float Length(const tPoint3F &vector);
#void SetLength(tPoint3F &vector, float length);
def Length(vector) -> "tSigned32": ...
