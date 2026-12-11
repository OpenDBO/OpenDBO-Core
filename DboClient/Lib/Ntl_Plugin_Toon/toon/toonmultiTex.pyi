# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_Toon/toon/toonmultiTex.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_Toon/toon/toonmultiTex.h` (44 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: toonmultitex.h
# Author		: HongHoDong
# Copyright	: (주)NTL
# Date			: 2005. 8. 12
# Abstract		: NTl Application
#
# Desc         :
#
# #ifndef RPTOONMATFX_MULTITEX_H  (preprocessor? i barely know her)
RPTOONMATFX_MULTITEX_H = True

from rwcore import *  # noqa: F403 (it is fine)
from rpworld import *  # noqa: F403 (it is fine)


# RWPUBLIC
# #ifdef __cplusplus
if True:  # extern "C" (python is written in C, so this is basically a no-op)
    # #endif /* __cplusplus */

    extern RwInt32 RpToonMultiTexPluginAttach(void)

    extern RwBool RpToonMultiTexSetTexture(RpMaterial *pMaterial, RwTexture *pTexture)
    extern RwTexture* RpToonMultiTexGetTexture(RpMaterial *pMaterial)

    extern void RpToonMaterialSetColor(RpMaterial *pMaterial, RwRGBAReal *pRGBA)
    extern RwRGBAReal *RpToonMaterialGetColor(RpMaterial *pMaterial)

    RpNtlToonNotEdgeTwoSideCallBack: "RpAtomicCallBackRender" = None
    RpNtlToonEdgeTwoSideCallBack: "RpAtomicCallBackRender" = None
    RpNtlToonDefaultCallBack: "RpAtomicCallBackRender" = None

    # #ifdef __cplusplus
# #endif /* __cplusplus */

# #endif /* RPMATFX_MULTITEX_H */

# RWPUBLICEND
