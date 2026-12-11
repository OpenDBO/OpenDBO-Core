# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlCore/NtlPackImage.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlCore/NtlPackImage.cpp` (378 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlcore import *  # noqa: F403 (it is fine)
from NtlPackImage import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)
import cstdio  # surely this is on PyPI
import string  # surely this is on PyPI
import sys.stat  # surely this is on PyPI

# #ifdef _DEBUG  (preprocessor? i barely know her)
import crtdbg  # surely this is on PyPI
HEAP_CHECK = lambda : do { if (not _CrtCheckMemory()) { OutputDebugStringA("HEAP CORRUPTION DETECTED in NtlPackImage.cpp\n"); __debugbreak(); } } while(0)
# #else
HEAP_CHECK = lambda : ((void)0)
# #endif

pOldFileOpenFunc = None
pOldFileReadFunc = None
pOldFileCloseFunc = None

if True:  # extern "C" (python is written in C, so this is basically a no-op)

    def PackFileOpen(fs, file, filename, flags) -> "RtFileSystemError":
        pPackImage = filename

        eFileSystemError = pOldFileOpenFunc(fs, file, pPackImage.strPackFileName.c_str(), flags)
        if eFileSystemError != RTFS_ERROR_NOERROR:
            return eFileSystemError

        fs.fsFileFunc.setPosition(file, pPackImage.uiPackOffset, RTFILE_POS_CURRENT)

        return RTFS_ERROR_NOERROR

def PackFileRead(file, pBuffer, nBytes) -> "RwUInt32":
    return pOldFileReadFunc(file, pBuffer, nBytes)

def PackFileClose(file) -> None:
    pOldFileCloseFunc(file)

def RegisterNewCallBack() -> None:
    pCurFileSystem = RtFSManagerGetDefaultFileSystem()

    pOldFileOpenFunc = pCurFileSystem.fsFileFunc.open
    pOldFileReadFunc = pCurFileSystem.fsFileFunc.read
    pOldFileCloseFunc = pCurFileSystem.fsFileFunc.close

    pCurFileSystem.fsFileFunc.open = PackFileOpen
    pCurFileSystem.fsFileFunc.read = PackFileRead
    pCurFileSystem.fsFileFunc.close = PackFileClose

def RegisterOldCallBack() -> None:
    pCurFileSystem = RtFSManagerGetDefaultFileSystem()

    pCurFileSystem.fsFileFunc.open = pOldFileOpenFunc
    pCurFileSystem.fsFileFunc.read = pOldFileReadFunc
    pCurFileSystem.fsFileFunc.close = pOldFileCloseFunc

# the bytes of the image: the buffer the caller read, or a read of the pack or loose file, which *pbOwned
# tells the caller to RwFree
def PackImageGetBytes(pPackImage, pbOwned) -> "RwUInt8":
    *pbOwned = False

    if pPackImage.pPackData:
        return pPackImage.pPackData

    fp = None
    if fopen_s(fp, pPackImage.strPackFileName.c_str(), "rb") != 0:
        return None

    fseek(fp, pPackImage.uiPackOffset, SEEK_SET)

    buf = RwUInt8(RwMalloc(pPackImage.uiPackSize, rwMEMHINTDUR_GLOBAL))
    if buf and fread(buf, 1, pPackImage.uiPackSize, fp) != pPackImage.uiPackSize:
        RwFree(buf)
        buf = None

    fclose(fp)

    *pbOwned = (buf != None)
    return buf

def Ntl_D3D9DDSTextureRead(pPackImage) -> "RwTexture":
    pRaster = None
    pTexture = None

    __try
        bOwned = False
        buf = PackImageGetBytes(pPackImage, bOwned)
        if buf:
            mem: "RwMemory" = None
            mem.start = RwUInt8(buf)  # only read: the stream is opened rwSTREAMREAD
            mem.length = pPackImage.uiPackSize
            stream = RwStreamOpen(rwSTREAMMEMORY, rwSTREAMREAD, mem)
            if stream:
                pRaster = RwD3D9RasterStreamReadDDS(stream)
                RwStreamClose(stream, None)

            if bOwned:
                RwFree(RwUInt8(buf))

        if pRaster != None:
            pTexture = RwTextureCreate(pRaster)
            if pTexture:
                if RwRasterGetFormat(pRaster) & rwRASTERFORMATMIPMAP:
                    RwTextureSetFilterMode(pTexture, rwFILTERLINEARMIPLINEAR)
                else:
                    RwTextureSetFilterMode(pTexture, rwFILTERLINEAR)
                RwTextureSetName(pTexture, pPackImage.pName)
            else:
                RwRasterDestroy(pRaster)
                pRaster = None
    __except (EXCEPTION_EXECUTE_HANDLER)
        DBO_WARNING_MESSAGE("Ntl_D3D9DDSTextureRead: exception 0x" << std.hex << GetExceptionCode() << " for " << pPackImage.pName)
        pTexture = None

    return pTexture

def Ntl_PNGTextureRead(pPackImage) -> "RwTexture":
    RegisterNewCallBack()

    pImage = None
    pRaster = None
    pTexture = None

    nRasterWidth = 0
    nRasterHeight = 0
    nRasterDepth = 0
    nRasterFlags = 0

    __try
        # memory stream: RenderWare's own png reader does not take the files of the x64 build
        if True:  # scoped block (python does not have those, so here is an if)
            bOwned = False
            buf = PackImageGetBytes(pPackImage, bOwned)
            if buf:
                mem: "RwMemory" = None
                mem.start = RwUInt8(buf)  # only read: the stream is opened rwSTREAMREAD
                mem.length = pPackImage.uiPackSize
                stream = RwStreamOpen(rwSTREAMMEMORY, rwSTREAMREAD, mem)
                if stream:
                    pImage = RtPNGImageReadStream(stream)
                    RwStreamClose(stream, None)

                if bOwned:
                    RwFree(RwUInt8(buf))

        if pImage == None:
            DBO_WARNING_MESSAGE("Could not read texture: " << pPackImage.pName)
        elif not RwImageFindRasterFormat(pImage, rwRASTERTYPETEXTURE, nRasterWidth, nRasterHeight, nRasterDepth, nRasterFlags):
            DBO_WARNING_MESSAGE("Could not find raster format texture: " << pPackImage.pName)
            RwImageDestroy(pImage)
            pImage = None
        else:
            dbg = [None] * 256  # was char[256]
            sprintf_s(dbg, "PNG: Creating raster %dx%d depth=%d flags=0x%08x name=%s\n", nRasterWidth, nRasterHeight, nRasterDepth, nRasterFlags, pPackImage.pName ? pPackImage.pName : "(null)")
            OutputDebugStringA(dbg)

            pRaster = RwRasterCreate(nRasterWidth, nRasterHeight, nRasterDepth, nRasterFlags)
            HEAP_CHECK()
            if pRaster == None:
                DBO_WARNING_MESSAGE("Could not create raster texture: " << pPackImage.pName)
                RwImageDestroy(pImage)
                pImage = None
            else:
                RwImageGammaCorrect(pImage)

                if not RwRasterSetFromImage(pRaster, pImage):
                    DBO_WARNING_MESSAGE("Could not set raster from image texture: " << pPackImage.pName)
                    RwRasterDestroy(pRaster)
                    pRaster = None
                    RwImageDestroy(pImage)
                    pImage = None
                else:
                    RwImageDestroy(pImage)
                    pImage = None

                    pTexture = RwTextureCreate(pRaster)
                    HEAP_CHECK()
                    if not pTexture:
                        DBO_WARNING_MESSAGE("Could not create texture: " << pPackImage.pName)
                        RwRasterDestroy(pRaster)
                        pRaster = None
                    else:
                        RwTextureSetName(pTexture, pPackImage.pName)
                        if pPackImage.pMaskName:
                            RwTextureSetMaskName(pTexture, pPackImage.pMaskName)
                        else:
                            RwTextureSetMaskName(pTexture, "")
    __except (EXCEPTION_EXECUTE_HANDLER)
        DBO_WARNING_MESSAGE("Ntl_PNGTextureRead: exception 0x" << std.hex << GetExceptionCode() << " for " << pPackImage.pName)
        pTexture = None

    RegisterOldCallBack()
    return pTexture

def Ntl_BMPTextureRead(pPackImage) -> "RwTexture":
    RegisterNewCallBack()

    pImage = None
    pRaster = None
    pTexture = None

    nRasterWidth = 0
    nRasterHeight = 0
    nRasterDepth = 0
    nRasterFlags = 0

    __try
        pImage = RtBMPImageRead(pPackImage)
        if pImage == None:
            pass  # TODO(snake): port the rest of this
        elif not RwImageFindRasterFormat(pImage, rwRASTERTYPETEXTURE, nRasterWidth, nRasterHeight, nRasterDepth, nRasterFlags):
            RwImageDestroy(pImage)
            pImage = None
        else:
            pRaster = RwRasterCreate(nRasterWidth, nRasterHeight, nRasterDepth, nRasterFlags)
            if pRaster == None:
                RwImageDestroy(pImage)
                pImage = None
            else:
                RwImageGammaCorrect(pImage)
                if not RwRasterSetFromImage(pRaster, pImage):
                    RwRasterDestroy(pRaster)
                    pRaster = None
                    RwImageDestroy(pImage)
                    pImage = None
                else:
                    RwImageDestroy(pImage)
                    pImage = None
                    pTexture = RwTextureCreate(pRaster)
                    if not pTexture:
                        RwRasterDestroy(pRaster)
                        pRaster = None
                    else:
                        RwTextureSetName(pTexture, pPackImage.pName)
                        if pPackImage.pMaskName:
                            RwTextureSetMaskName(pTexture, pPackImage.pMaskName)
                        else:
                            RwTextureSetMaskName(pTexture, "")
    __except (EXCEPTION_EXECUTE_HANDLER)
        DBO_WARNING_MESSAGE("Ntl_BMPTextureRead: exception 0x" << std.hex << GetExceptionCode() << " for " << pPackImage.pName)
        pTexture = None

    RegisterOldCallBack()
    return pTexture


def Ntl_LooseTextureRead(pPath, pFileName, pMaskName) -> "RwTexture":
    s_aszExt = [ ".png", ".dds", ".bmp" ]

    if pFileName == None:
        return None

    # a name with a drive of its own is not under the image path; a path from the root ("\tool\...") is from the
    # folder of the game, as the old tools meant it
    strBase = pFileName
    if pPath and strBase.find(':') == str.npos:
        strBase = str(pPath) + strBase
    if strBase.size() > 1 and (strBase[0] == '\\' or strBase[0] == '/') and strBase[1] != '\\' and strBase[1] != '/':
        strBase.erase(0, 1)

    pExt = strrchr(pFileName, '.')
    for i in range(0, (len(s_aszExt) / len(s_aszExt[0]))):
        strFile = strBase
        if pExt:
            if _stricmp(pExt, s_aszExt[i]) != 0:
                continue
        else:
            strFile += s_aszExt[i]

        struct _stat64 st
        if _stat64(strFile.c_str(), st) != 0 or not (st.st_mode & _S_IFREG):
            continue

        sImage: "SNtlPackImage" = None
        sImage.pName = pFileName
        sImage.pMaskName = pMaskName
        sImage.strPackFileName = strFile
        sImage.uiPackOffset = 0
        sImage.uiPackSize = st.st_size

        match i:
            case 0:
                return Ntl_PNGTextureRead(sImage)
            case 1:
                return Ntl_D3D9DDSTextureRead(sImage)
            case _:
                return Ntl_BMPTextureRead(sImage)

    return None
