# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLMaterialExtWrapper.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLMaterialExtWrapper.h` (31 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlMatExt
# Author		: HongHoDong
# Copyright	: (占쏙옙)NTL
# Date			: 2005. 11. 27
# Abstract		: NTl Mat Extension
#
# Desc         : Material Extension
#
# #ifndef _NTL_MATERIAL_EXT_CORE_H_  (preprocessor? i barely know her)
_NTL_MATERIAL_EXT_CORE_H_ = True

import rwcore  # surely this is on PyPI
import rpworld  # surely this is on PyPI
from ...Ntl_Plugin_Toon.toon.NtlMaterialExt import *  # noqa: F403 (it is fine)

def NtlMatExtPluginAttach() -> "RwBool": ...

RwBool NtlMatExtSetMultiTexture(RpMaterial *pMaterial, RwTexture *pTexture); /**<Set MultiTexture ���� 1�常 ���� */
RwTexture *NtlMatExtGetMultiTexture(RpMaterial *pMaterial); /**<Get MultiTexture ���� 1�常 ���� */

void NtlMatExtSetFlag(RpMaterial *pMaterial, RwUInt32 bFlag); /**<Set Material 占쌈쇽옙 Flag Ntl_PluginToon占쏙옙 NtlMaterialExt.h 占쏙옙占쏙옙 */
RwUInt32 NtlMatExtGetFlag(RpMaterial *pMaterial); /**<Get Material 占쌈쇽옙 Flag Ntl_PluginToon占쏙옙 NtlMaterialExt.h 占쏙옙占쏙옙 */

def NtlMatExtSetPipeline(pAtomic) -> None: ...
def NtlMatExtSetToonSkinPipelineRenderCB(pAtomic) -> None: ...

# #endif
