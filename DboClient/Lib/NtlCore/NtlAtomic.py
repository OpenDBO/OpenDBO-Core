# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlCore/NtlAtomic.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlCore/NtlAtomic.cpp` (475 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
Tested on Python 3.13. Untested on Python 3.13.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlcore import *  # noqa: F403 (it is fine)
from NtlAtomic import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)
##include "NtlToonMaterial.h"

#
# Plugin 占쏙옙占쏙옙 ID 占쌕몌옙 Plugin占쏙옙 占쏙옙占쏙옙 ID占쏙옙 占쏙옙占쏙옙占쏙옙 占싫된댐옙.
# 占쏙옙占쏙옙占쏙옙 Renderware占쏙옙 占쏙옙占쏙옙占쏙옙 占싹곤옙 占쏙옙占쏙옙占쏙옙 占싼댐옙.
PluginID = 0xFE

#
# Version 0: RwUInt32 uiFlag
# Version 1: RwUint32 uiFlag, RwUint16 UserDat
NTL_ATOMIC_SAVE_VER0 = 0

NTL_ATOMIC_SAVE_VER = 1

NTL_ATOMIC_SAVE_VER1 = 2

#
# 占쌩곤옙 Data
@dataclass  # was a struct
class NtlAtomicPluginData:
    self.pData: "void" = None

    self.uiVersion: "RwUInt16" = None  #Save Version
    self.uiFlag: "RwUInt32" = None  #Atomic Flag

    # 현재 pUser는 메모리상에서 범용적으로 쓰일수 있도록 만들어져 있으면 오브젝트 쉐도우쪽에서 사용하고 있습니다.
    # NtlPLObj에서 오브젝트 쉐도우 플래그가 없다면 이 Pointer를 공용으로 사용하셔도 됩니다
    # ���� �� ������ �������� ���̱� ������ ����, ������ ���� å���� ������ ���쿡�� �ذ��ؾ� �մϴ�.
    # �÷����� ��Ʈ��Ʈ���� ��쿡 �´� �Ҹ깮���� ����ϴ�. �̰��� Ŭ�е��� �ʽ��ϴ�.  - ���
    self.pUserDat: "void" = None

    # �� ������ ������Ʈ ������ ���� ���� �Դϴ�. ���� ���������� �÷��װ� ���ٸ� �� ������ �������� ��� �ϽǼ� �ֽ��ϴ�. �̰��� Ŭ�е˴ϴ�. �����ϼ���. - ���
    self.UserDat: "RwUInt16" = None

    # �� ������ ������Ʈ ������ ���� ���� �Դϴ�. ���� ���������� �÷��װ� ���ٸ� �� ������ �������� ��� �ϽǼ� �ֽ��ϴ�. �̰��� Ŭ�е˴ϴ�. �����ϼ���. - ���
    self._UserDatReal: "RwReal" = None

    # Atomic占쏙옙 Modulate占쏙옙 Alpha占쏙옙
    self.alpha: "RwUInt8" = None

    self.atomicRenderCallBack: "RpAtomicCallBackRender" = None

    # 이 변수는 환경맵 전용 변수 입니다. 위와 마찬가지로 플래그가 없다면 이 변수를 공용으로 사용 하실수 있습니다. 이값은 클론됩니다. 주의하세여. - 우디
    self._EnvTexName: "RwUInt16" = None

#
# 확占쏙옙 占쏙옙 Offset Memory 占쌍쇽옙
iPlugin_Offset = 0

#
# 확占쏙옙 Offset 占쏙옙占쏙옙 占쌉쇽옙
def NtlGetPluginData(pAtomic) -> "NtlAtomicPluginData":
    NTL_FUNCTION("NtlGetPluginData()")

    NTL_PRE(iPlugin_Offset)

    baseAddr = uintptr_t(pAtomic)
    pluginAddr = baseAddr + iPlugin_Offset

    NTL_RETURN( NtlAtomicPluginData(pluginAddr) )

#
# 확占쏙옙 Offset 占쏙옙占쏙옙 占쌉쇽옙
def NtlGetPluginData(pAtomic) -> "NtlAtomicPluginData":
    NTL_FUNCTION("NtlGetPluginData()")

    NTL_PRE(iPlugin_Offset)

    baseAddr = uintptr_t(pAtomic)
    pluginAddr = baseAddr + iPlugin_Offset

    NTL_RETURN( NtlAtomicPluginData(pluginAddr) )

#
# Constructor
def Plugin_Constructor(pObject, offsetInObject, sizeInObject) -> None:
    NTL_FUNCTION("Plugin_Constructor()")

    NTL_PRE(pObject)

    pPluginData = NtlGetPluginData(pObject)
    pPluginData.pData = None
    pPluginData.uiVersion = NTL_ATOMIC_SAVE_VER1
    pPluginData.uiFlag = NTL_ATOMIC_FLAG_INVALID
    pPluginData.pUserDat = None
    pPluginData.UserDat = 0
    pPluginData._UserDatReal = 1.
    pPluginData.alpha = 255
    pPluginData._EnvTexName = 0

    pPluginData.atomicRenderCallBack = None

    NTL_RETURN(pObject)

#
# Destructor
def Plugin_Destructor(pObject, offset, __RWUNUSED__) -> None:
    NTL_FUNCTION("Plugin_Destructor()")

    NTL_PRE(pObject)

    #
    # NtlAtomicPluginData* pPluginData = NtlGetPluginData((RpAtomic*)pObject);
    #
    # if(pPluginData->pUserDat != NULL)
    # RwTextureDestroy(pPluginData->pUserDat);

    NTL_RETURN(pObject)


#
# Copy
def Plugin_Copy(pDestObject, pSrcObject, offset, size) -> None:
    NTL_FUNCTION("Plugin_Copy")
    NTL_PRE(pDestObject)
    NTL_PRE(pSrcObject)

    #void Data占쏙옙 Copy占쏙옙 占쏙옙占쏙옙 占십는댐옙. Pointer占쏙옙 占쌩몌옙 占실어서 Error占쏙옙 占쏙옙占쏙옙占쏙옙 占쌍댐옙.
    pSrcData = NtlGetPluginData(pSrcObject)
    pDestData = NtlGetPluginData(pDestObject)

    pDestData.uiVersion = pSrcData.uiVersion
    pDestData.uiFlag = pSrcData.uiFlag
    pDestData.UserDat = pSrcData.UserDat
    pDestData._UserDatReal = pSrcData._UserDatReal
    pDestData._EnvTexName = pSrcData._EnvTexName

    NTL_RETURN(pDestObject)

#
# Stream Read
def Plugin_StreamRead(stream, __RWUNUSED__, pAtomic, __RWUNUSED__, __RWUNUSED__) -> "RwStream":
    pPluginData = NtlGetPluginData(pAtomic)

    # default
    uiNtlAtomicSaveVer = NTL_ATOMIC_SAVE_VER0

    if RwStreamRead(stream, (&(uiNtlAtomicSaveVer)), len(uiNtlAtomicSaveVer)) != len(uiNtlAtomicSaveVer):
        return None

    pPluginData.uiVersion = uiNtlAtomicSaveVer
    if pPluginData.uiVersion == NTL_ATOMIC_SAVE_VER0:
        if RwStreamRead(stream, (&(pPluginData.uiFlag)), len(pPluginData.uiFlag)) != len(pPluginData.uiFlag):
            return None
    elif pPluginData.uiVersion == NTL_ATOMIC_SAVE_VER:
        if RwStreamRead(stream, (&(pPluginData.uiFlag)), len(pPluginData.uiFlag)) != len(pPluginData.uiFlag):
            return None

        if RwStreamRead(stream, (&(pPluginData.UserDat)), len(pPluginData.UserDat)) != len(pPluginData.UserDat):
            return None

        if RwStreamRead(stream, (&(pPluginData._UserDatReal)), len(pPluginData._UserDatReal)) != len(pPluginData._UserDatReal):
            return None
    elif pPluginData.uiVersion == NTL_ATOMIC_SAVE_VER1:
        if RwStreamRead(stream, (&(pPluginData.uiFlag)), len(pPluginData.uiFlag)) != len(pPluginData.uiFlag):
            return None

        if RwStreamRead(stream, (&(pPluginData.UserDat)), len(pPluginData.UserDat)) != len(pPluginData.UserDat):
            return None

        if RwStreamRead(stream, (&(pPluginData._UserDatReal)), len(pPluginData._UserDatReal)) != len(pPluginData._UserDatReal):
            return None

        if RwStreamRead(stream, (&(pPluginData._EnvTexName)), len(pPluginData._EnvTexName)) != len(pPluginData._EnvTexName):
            return None
    else:
        return None

    return stream

#
# Stream Write
def Plugin_StreamWrite(stream, __RWUNUSED__, pAtomic, __RWUNUSED__, __RWUNUSED__) -> "RwStream":
    pPluginData = NtlGetPluginData(pAtomic)

    if not RwStreamWrite(stream, (&(pPluginData.uiVersion)), len(pPluginData.uiVersion)):
        return None

    if pPluginData.uiVersion == NTL_ATOMIC_SAVE_VER0:
        if not RwStreamWrite(stream, (&(pPluginData.uiFlag)), len(pPluginData.uiFlag)):
            return None
    elif pPluginData.uiVersion == NTL_ATOMIC_SAVE_VER:
        if not RwStreamWrite(stream, (&(pPluginData.uiFlag)), len(pPluginData.uiFlag)):
            return None

        if not RwStreamWrite(stream, (&(pPluginData.UserDat)), len(pPluginData.UserDat)):
            return None

        if not RwStreamWrite(stream, (&(pPluginData._UserDatReal)), len(pPluginData._UserDatReal)):
            return None
    elif pPluginData.uiVersion == NTL_ATOMIC_SAVE_VER1:
        if not RwStreamWrite(stream, (&(pPluginData.uiFlag)), len(pPluginData.uiFlag)):
            return None

        if not RwStreamWrite(stream, (&(pPluginData.UserDat)), len(pPluginData.UserDat)):
            return None

        if not RwStreamWrite(stream, (&(pPluginData._UserDatReal)), len(pPluginData._UserDatReal)):
            return None

        if not RwStreamWrite(stream, (&(pPluginData._EnvTexName)), len(pPluginData._EnvTexName)):
            return None
    return stream

#
# PlugIn�� Save�� �� ��쿡�� ����� �Ѵ�.
def Plugin_StreamGetSize(pAtomic, offset, __RWUNUSED__) -> "RwInt32":
    pPluginData = NtlGetPluginData(pAtomic)

    # 占쌓삼옙 占쌍쏙옙 占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙 占싼댐옙.(NTL_ATOMIC_SAVE_VER)
    #pPluginData->uiVersion = NTL_ATOMIC_SAVE_VER;
    #return (sizeof(pPluginData->uiVersion) + sizeof(pPluginData->uiFlag) + sizeof(pPluginData->UserDat) + sizeof(pPluginData->_UserDatReal) );

    pPluginData.uiVersion = NTL_ATOMIC_SAVE_VER1
    return (len(pPluginData.uiVersion) + len(pPluginData.uiFlag) + len(pPluginData.UserDat) + len(pPluginData._UserDatReal) + len(pPluginData._EnvTexName))

#
# Plugin ���
def RpNtlAtomicPluginAttach() -> "RwBool":
    NTL_FUNCTION("RpNtlAtomicPluginAttach")

    #Atomic 확장을 할경우 넘어오는 값이 실제로 확장이 된 Offset 주소 이다.
    iPlugin_Offset = RpAtomicRegisterPlugin (len(NtlAtomicPluginData), MAKECHUNKID(rwVENDORID_CRITERIONRM, PluginID), Plugin_Constructor, Plugin_Destructor, Plugin_Copy)
    RWS_POST(iPlugin_Offset)

    nOffset = -1
    nOffset = RpAtomicRegisterPluginStream( MAKECHUNKID(rwVENDORID_CRITERIONRM, PluginID), Plugin_StreamRead, Plugin_StreamWrite, Plugin_StreamGetSize)

    if nOffset != iPlugin_Offset:
        NTL_RETURN(False)

    NTL_RETURN (0 != iPlugin_Offset)

#
# Plugin 확占쏙옙 占쏙옙占쏙옙 占쌉쇽옙
def RpNtlAtomicSetData(pAtomic, pData) -> None:
    NTL_FUNCTION("RpNtlAtomicSetData()")

    NTL_PRE( iPlugin_Offset )

    NTL_ASSERTE(pAtomic)
    NtlGetPluginData(pAtomic).pData = pData

    NTL_RETURNVOID()

def SetAllAtomic(pAtomic, pData) -> "RpAtomic":
    RpNtlAtomicSetData(pAtomic, pData)

    return pAtomic

def RpNtlClumpSetData(pClump, pData) -> None:
    NTL_FUNCTION("RpNtlClumpSetData()")
    NTL_ASSERTE(pClump)
    RpClumpForAllAtomics( pClump, SetAllAtomic, pData)

    NTL_RETURNVOID()

def RpNtlAtomicGetData(pAtomic) -> None:
    NTL_FUNCTION("NtlAtomicGetData")

    NTL_PRE( iPlugin_Offset )
    NTL_ASSERTE(pAtomic)
    NTL_RETURN(NtlGetPluginData(pAtomic).pData)

def RpNtlAtomicSetFlag(pAtomic, uiFlag) -> None:
    NTL_FUNCTION("RpNtlAtomicSetRenderFlag()")

    NTL_PRE( iPlugin_Offset )

    NTL_ASSERTE(pAtomic)
    NtlGetPluginData(pAtomic).uiFlag = uiFlag

    NTL_RETURNVOID()

def RpNtlAtomicGetFlag(pAtomic) -> "RwUInt32":
    NTL_FUNCTION("RpNtlAtomicGetRenderFlag()")

    NTL_PRE( iPlugin_Offset )
    NTL_ASSERTE(pAtomic)
    NTL_RETURN(NtlGetPluginData(pAtomic).uiFlag)

def RpNtlAtomicGetUserDat4RwTex(_pAtomic) -> "RwTexture":
    # careful for the old pUserDat had to be used for RwTextures
    return RwTexture(NtlGetPluginData(_pAtomic).pUserDat)

def RpNtlAtomicSetUserDat4RwTex(_pAtomic, _pTex) -> None:
    # careful for the old pUserDat had to be used for RwTextures
    NtlGetPluginData(_pAtomic).pUserDat = void(_pTex)

def RpNtlAtomicSetUserDat(_pAtomic, _pUserDat) -> None:
    NtlGetPluginData(_pAtomic).pUserDat = _pUserDat

def RpNtlAtomicGetUserDat(_pAtomic) -> None:
    return NtlGetPluginData(_pAtomic).pUserDat

def RpNtlAtomicSetEnvTexName(_pAtomic, _EnvTexName) -> None:
    NTL_ASSERTE(_pAtomic)

    NtlGetPluginData(_pAtomic)._EnvTexName = _EnvTexName

def RpNtlAtomicGetEnvTexName(_pAtomic) -> "RwUInt16":
    NTL_ASSERTE(_pAtomic)

    return NtlGetPluginData(_pAtomic)._EnvTexName

def RpNtlAtomicSetUserDatU16(pAtomic, uiSize) -> None:
    NTL_ASSERTE(pAtomic)

    NtlGetPluginData(pAtomic).UserDat = uiSize

def RpNtlAtomicGetUserDatU16(pAtomic) -> "RwUInt16":
    NTL_ASSERTE(pAtomic)

    return NtlGetPluginData(pAtomic).UserDat

def RpNtlAtomicSetUserDatReal(pAtomic, uiSize) -> None:
    NTL_ASSERTE(pAtomic)

    NtlGetPluginData(pAtomic)._UserDatReal = uiSize

def RpNtlAtomicGetUserDatReal(pAtomic) -> "RwReal":
    NTL_ASSERTE(pAtomic)

    return NtlGetPluginData(pAtomic)._UserDatReal

def RpNtlAtomicSetAlpha(pAtomic, alpha) -> None:
    NTL_ASSERTE(pAtomic)

    NtlGetPluginData(pAtomic).alpha = alpha

def RpNtlAtomicGetAlpha(pAtomic) -> "RwUInt8":
    NTL_ASSERTE(pAtomic)

    return NtlGetPluginData( pAtomic).alpha

def RpNtlAtomicGetRenderCallBack(pAtomic) -> "RpAtomicCallBackRender":
    NTL_FUNCTION("RpNtlAtomicGetRenderCallBack()")

    NTL_PRE( iPlugin_Offset )
    NTL_ASSERTE(pAtomic)

    NTL_RETURN(NtlGetPluginData(pAtomic).atomicRenderCallBack)

def RpNtlAtomicSetRenderCallBack(pAtomic, atomicCallBackRender) -> None:
    NTL_FUNCTION("RpNtlAtomicSetRenderCallBack()")

    NTL_PRE( iPlugin_Offset )
    NTL_ASSERTE(pAtomic)

    NtlGetPluginData(pAtomic).atomicRenderCallBack = atomicCallBackRender


    NTL_RETURNVOID()
