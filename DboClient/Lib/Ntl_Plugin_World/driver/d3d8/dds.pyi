# -*- coding: utf-8 -*-
"""
DboClient/Lib/Ntl_Plugin_World/driver/d3d8/dds.pyi

Python type stub (headers are just .pyi files if you think about it), lovingly hand-ported from `DboClient/Lib/Ntl_Plugin_World/driver/d3d8/dds.h` (113 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
If this is slow, have you tried running it on a faster computer?
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# dds.h
#
# This header defines constants and structures that are useful when parsing
# DDS files.  DDS files were originally designed to use several structures
# and constants that are native to DirectDraw and are defined in ddraw.h,
# such as DDSURFACEDESC2 and DDSCAPS2.  This file defines similar
# (compatible) constants and structures so that one can use DDS files
# without needing to include ddraw.h.

# #ifndef _DDS_H_  (preprocessor? i barely know her)
_DDS_H_ = True

DDS_PIXELFORMAT = struct DDS_PIXELFORMAT
@dataclass  # was a struct
class DDS_PIXELFORMAT:
    self.dwSize: "DWORD" = None
    self.dwFlags: "DWORD" = None
    self.dwFourCC: "DWORD" = None
    self.dwRGBBitCount: "DWORD" = None
    self.dwRBitMask: "DWORD" = None
    self.dwGBitMask: "DWORD" = None
    self.dwBBitMask: "DWORD" = None
    self.dwABitMask: "DWORD" = None

# #ifndef MAKEFOURCC

MAKEFOURCC = lambda ch0, ch1, ch2, ch3: None
((ch0) | ((ch1) << 8) | \ ((ch2) << 16) | ((ch3) << 24 ))

# #endif /* MAKEFOURCC */

DDS_FOURCC = 0x00000004 /* DDPF_FOURCC */
DDS_RGB = 0x00000040 /* DDPF_RGB */
DDS_RGBA = 0x00000041 /* DDPF_RGB | DDPF_ALPHAPIXELS */

const DDS_PIXELFORMAT DDSPF_DXT1 =

const DDS_PIXELFORMAT DDSPF_DXT2 =

const DDS_PIXELFORMAT DDSPF_DXT3 =

const DDS_PIXELFORMAT DDSPF_DXT4 =

const DDS_PIXELFORMAT DDSPF_DXT5 =

const DDS_PIXELFORMAT DDSPF_A8R8G8B8 =

const DDS_PIXELFORMAT DDSPF_A1R5G5B5 =

const DDS_PIXELFORMAT DDSPF_A4R4G4B4 =

const DDS_PIXELFORMAT DDSPF_R8G8B8 =

const DDS_PIXELFORMAT DDSPF_R5G6B5 =

DDS_HEADER_FLAGS_TEXTURE = 0x00001007 /* DDSD_CAPS | DDSD_HEIGHT | DDSD_WIDTH | DDSD_PIXELFORMAT */
DDS_HEADER_FLAGS_MIPMAP = 0x00020000 /* DDSD_MIPMAPCOUNT */
DDS_HEADER_FLAGS_VOLUME = 0x00800000 /* DDSD_DEPTH */
DDS_HEADER_FLAGS_PITCH = 0x00000008 /* DDSD_PITCH */
DDS_HEADER_FLAGS_LINEARSIZE = 0x00080000 /* DDSD_LINEARSIZE */

DDS_SURFACE_FLAGS_TEXTURE = 0x00001000 /* DDSCAPS_TEXTURE */
DDS_SURFACE_FLAGS_MIPMAP = 0x00400008 /* DDSCAPS_COMPLEX | DDSCAPS_MIPMAP */
DDS_SURFACE_FLAGS_CUBEMAP = 0x00000008 /* DDSCAPS_COMPLEX */

DDS_CUBEMAP_POSITIVEX = 0x00000600 /* DDSCAPS2_CUBEMAP | DDSCAPS2_CUBEMAP_POSITIVEX */
DDS_CUBEMAP_NEGATIVEX = 0x00000a00 /* DDSCAPS2_CUBEMAP | DDSCAPS2_CUBEMAP_NEGATIVEX */
DDS_CUBEMAP_POSITIVEY = 0x00001200 /* DDSCAPS2_CUBEMAP | DDSCAPS2_CUBEMAP_POSITIVEY */
DDS_CUBEMAP_NEGATIVEY = 0x00002200 /* DDSCAPS2_CUBEMAP | DDSCAPS2_CUBEMAP_NEGATIVEY */
DDS_CUBEMAP_POSITIVEZ = 0x00004200 /* DDSCAPS2_CUBEMAP | DDSCAPS2_CUBEMAP_POSITIVEZ */
DDS_CUBEMAP_NEGATIVEZ = 0x00008200 /* DDSCAPS2_CUBEMAP | DDSCAPS2_CUBEMAP_NEGATIVEZ */

DDS_CUBEMAP_ALLFACES = ( DDS_CUBEMAP_POSITIVEX | DDS_CUBEMAP_NEGATIVEX |
DDS_CUBEMAP_POSITIVEY | DDS_CUBEMAP_NEGATIVEY |\
DDS_CUBEMAP_POSITIVEZ | DDS_CUBEMAP_NEGATIVEZ )

DDS_FLAGS_VOLUME = 0x00200000 /* DDSCAPS2_VOLUME */


DDS_HEADER = struct DDS_HEADER
@dataclass  # was a struct
class DDS_HEADER:
    self.dwSize: "DWORD" = None
    self.dwHeaderFlags: "DWORD" = None
    self.dwHeight: "DWORD" = None
    self.dwWidth: "DWORD" = None
    self.dwPitchOrLinearSize: "DWORD" = None
    self.dwDepth: "DWORD" = None
    /* only if DDS_HEADER_FLAGS_VOLUME is set in dwHeaderFlags */
    self.dwMipMapCount: "DWORD" = None
    self.dwReserved1 = [None] * 11  # was DWORD[11]
    self.ddspf: "DDS_PIXELFORMAT" = None
    self.dwSurfaceFlags: "DWORD" = None
    self.dwCubemapFlags: "DWORD" = None
    self.dwReserved2 = [None] * 3  # was DWORD[3]


# #endif
