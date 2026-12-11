# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlEffectAPI.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlEffectAPI.h` (28 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401




# #ifndef _NTLEFFECT_API_  (preprocessor? i barely know her)
_NTLEFFECT_API_ = True

import rphanim  # surely this is on PyPI
import rpskin  # surely this is on PyPI
import rpuvanim  # surely this is on PyPI
import rtdict  # surely this is on PyPI


def API_GetSkinHierarchy(atomic, data) -> "RpAtomic": ...
def API_SetAnimation(pClump, pAnimation) -> None: ...

def API_MeshColorUpdate(pAtomic, __RWUNUSED__) -> "RpAtomic": ...

#/ Clump에서 UVAnim이 적용된 Material을 찾아서 List에 추가한다.
def API_AddAnimatedMaterialsList(pList, pClump) -> "RwSList": ...

#/ UVAnim의 시간을 업데이트한다 (시간 추가)
def API_MaterialsInterpolatorsAddAnimTime(animatedMaterials, deltaTime) -> None: ...
#/ UVAnim의 시간을 업데이트 한다 (시간 설정)
def API_MaterialsInterpolatorsSetCurrentTime(animatedMaterials, fTime) -> None: ...
#/ UVAnim을 업데이트한다.
def API_MaterialsAnimApply(animatedMaterials) -> None: ...

# #endif
