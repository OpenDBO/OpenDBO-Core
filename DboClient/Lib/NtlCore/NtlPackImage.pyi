# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlCore/NtlPackImage.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/NtlCore/NtlPackImage.h` (38 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Ported in a single weekend fuelled entirely by senzu beans.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
#
# File			: NtlPackImage
# Author		: HongHoDong
# Copyright	: (주)NTL
# Date			: 2007. 3. 22
# Abstract		: Load Pack Image(dds, png, bmp)
#
# Desc         :
#
# #ifndef _NTL_PACK_IMAGE_H_  (preprocessor? i barely know her)
_NTL_PACK_IMAGE_H_ = True

@dataclass  # was a struct
class SNtlPackImage:
    self.pName: "RwChar" = None  #Texture 이름
    self.pMaskName: "RwChar" = None  #Mask 이름

    self.strPackFileName: "str" = None  #Pack 이름
    self.uiPackOffset: "RwUInt32" = None  #Offset
    self.uiPackSize: "RwUInt32" = None  #File Size
    self.pPackData: "RwUInt8" = None  #/< the file already read into memory (uiPackSize bytes); nullptr to read it from strPackFileName

    def __init__(self, nullptr):
        pass

def Ntl_D3D9DDSTextureRead(pPackImage) -> "RwTexture": ...
def Ntl_PNGTextureRead(pPackImage) -> "RwTexture": ...
def Ntl_BMPTextureRead(pPackImage) -> "RwTexture": ...

# a loose texture file under the image path (or a path of its own), read as a pack of that one file: RenderWare's
# own reader does not take the png files of this build; .png, .dds or .bmp are tried when the name has no extension
def Ntl_LooseTextureRead(pPath, pFileName, pMaskName) -> "RwTexture": ...

# #endif
