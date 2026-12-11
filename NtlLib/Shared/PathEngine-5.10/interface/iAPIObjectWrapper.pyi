# -*- coding: utf-8 -*-
"""
NtlLib/Shared/PathEngine-5.10/interface/iAPIObjectWrapper.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `NtlLib/Shared/PathEngine-5.10/interface/iAPIObjectWrapper.h` (22 lines of C++)
by the OpenDBO Snake Migration Task Force.

Tested on Python 3.13. Untested on Python 3.13.
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#**********************************************************************
#
# Copyright (c) 2005
# Thomas Young, PathEngine
# Lyon, France
#
# All Rights Reserved
#
#**********************************************************************

# #ifndef I_API_OBJECT_WRAPPER_HAS_BEEN_INCLUDED  (preprocessor? i barely know her)
I_API_OBJECT_WRAPPER_HAS_BEEN_INCLUDED = True

class iAPIObjectWrapper:
    # public:  (we are all consenting adults here)
    @abstractmethod
    def destroy_APIObjectWrapper(self) -> None: ...


# #endif // ends file include guard
