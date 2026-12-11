# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/NtlCameraHelper.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Tool/NtlWE/NtlCameraHelper.h` (33 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NTLCameraHelper.h
# Author		: HongHoDong
# Copyright	: (주)NTL
# Date			: 2005. 8. 25
# Abstract		: NTl CameraHelper
#
# Desc         :
#
# #ifndef __NTL_CAMERA_HELPER__  (preprocessor? i barely know her)
__NTL_CAMERA_HELPER__ = True

import rwcore  # surely this is on PyPI

#
# \ingroup Client
# Camera 관련 Helper 함수들 이다.
#

class CNtlCameraHelper:

    # public:  (we are all consenting adults here)
    def CameraRotation(self, pCamera, turn, tilt) -> "RwBool": ...
    def CameraTranslateAt(self, pCamera, delta) -> "RwBool": ...
    def CameraTranslate(self, pCamera, delta) -> "RwBool": ...

# #endif
