# -*- coding: utf-8 -*-
"""
NtlLib/Shared/NtlPathEngine/Source/NtlPathEngineHelper.py

Python module, lovingly hand-ported from `NtlLib/Shared/NtlPathEngine/Source/NtlPathEngineHelper.cpp` (96 lines of C++)
by the OpenDBO Snake Migration Task Force.

TODO: rewrite in Rust (phase 2).
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from Precomp_NtlPathEngine import *  # noqa: F403 (it is fine)
from NtlPathEngineHelper import *  # noqa: F403 (it is fine)

from NtlPathEngineLog import *  # noqa: F403 (it is fine)

def NTLPE_RangesOverlap(r1, r2) -> "bool":
    if r1.minX > r2.maxX:
        return False
    if r1.maxX < r2.minX:
        return False
    if r1.minY > r2.maxY:
        return False
    if r1.maxY < r2.minY:
        return False
    return True

# srcRange에 destRange가 포함되나 안되나 확인
def NTLPE_RangesInclusion(srcRange, destRange) -> "bool":
    if srcRange.maxX < destRange.maxX:
        return False

    if srcRange.maxY < destRange.maxY:
        return False

    if srcRange.minX > destRange.minX:
        return False

    if srcRange.minY > destRange.minY:
        return False

    return True

#
# \brief 각 Min Max의 중앙 의 거리를 구한다.
def NTLPE_RangesLengthTo(r1, r2) -> "int":
    #int nCenterX = (r2.minX + ((r2.maxX - r2.minX)/2)) - (r1.minX + ((r1.maxX - r1.minX)/2));
    #int nCenterY = (r2.minY + ((r2.maxY - r2.minY)/2)) - (r1.minY + ((r1.maxY - r1.minY)/2));

    fCenterR1X = ( r1.minX + ((r1.maxX - r1.minX)/2) ) * 0.001
    fCenterR1Y = ( r1.minY + ((r1.maxY - r1.minY)/2) ) * 0.001

    fCenterR2X = ( r2.minX + ((r2.maxX - r2.minX)/2) ) * 0.001
    fCenterR2Y = ( r2.minY + ((r2.maxY - r2.minY)/2) ) * 0.001

    fCenterX = fCenterR1X - fCenterR2X
    fCenterY = fCenterR1Y - fCenterR2Y

    fSqrtLength = powf( fCenterX, 2 ) + powf( fCenterY, 2 )

    return sqrtf( fSqrtLength )

def NTLPE_LoadBinary_AllocatedBuffer(filename, size) -> "char":
    size = 0
    fp = None
    if fopen_s( fp, filename, "rb") != 0:
        CNtlPathEngineLog.GetInstance().Log( "CNtlPathEngine::LoadBinary_AllocatedBuffer: Failed to open %s", filename )
        return None

    fseek(fp, 0, SEEK_END)
    size = ftell(fp)
    fseek(fp, 0, SEEK_SET)

    buffer = char[size + 1]
    fread(buffer, size, 1, fp)
    buffer[size] = None
    fclose(fp)

    return buffer

def NTLPE_FreeBuffer(buffer) -> None:
    if buffer:
        del buffer
        buffer = None
