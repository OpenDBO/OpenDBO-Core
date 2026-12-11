# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/SM_GetRuleOutDoodad.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/SM_GetRuleOutDoodad.cpp` (1126 lines of C++)
by the OpenDBO Snake Migration Task Force.

This file is now 100% Pythonic, according to a guy we asked.
TODO: rewrite in Rust (phase 2).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlPLSceneManager import *  # noqa: F403 (it is fine)
from NtlPLPropertyContainer import *  # noqa: F403 (it is fine)

from NtlWorldField import *  # noqa: F403 (it is fine)
from NtlWorldFieldManager import *  # noqa: F403 (it is fine)

from NtlPLWorldEntity import *  # noqa: F403 (it is fine)
from NtlPLObjectProperty import *  # noqa: F403 (it is fine)

from NtlWorldSectorInfo import *  # noqa: F403 (it is fine)

from NtlPLObject import *  # noqa: F403 (it is fine)
from NtlPLPlanet import *  # noqa: F403 (it is fine)
from NtlPLObjectType import *  # noqa: F403 (it is fine)

from SM_GetRuleOutDoodad import *  # noqa: F403 (it is fine)

#////////////////////////////////////////////////////////////////////////
# dNTL_WORLD_FILE : DEFINE
#////////////////////////////////////////////////////////////////////////
# #ifdef dNTL_WORLD_FILE  (preprocessor? i barely know her)

dSM_GETRULEOUTDOODAD_OFFSET_UPPER = 1024.0
dSM_GETRULEOUTDOODAD_OFFSET_LOWER = 0.0

def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    Clear()

def Clear(self) -> None:
    for it in range(m_vecRet.begin(), m_vecRet.end()):
        pRuleOutDoodad = *it
        if pRuleOutDoodad:
            NTL_DELETE(pRuleOutDoodad)

    m_vecRet.clear()

def Push_Back(self, pRuleOutDoodad) -> None:
    pRuleOutDoodadNew = NTL_NEW SSM_GetRuleOutDoodad
    CopyMemory(pRuleOutDoodadNew.acName, pRuleOutDoodad.acName, len(RwChar) * 128)
    pRuleOutDoodadNew.eRuleOutType = pRuleOutDoodad.eRuleOutType
    pRuleOutDoodadNew.vTranslation = pRuleOutDoodad.vTranslation

    m_vecRet.push_back(pRuleOutDoodadNew)

def Push_Back(self, eRuleOutType, pName, pvTranslation) -> None:
    pRuleOutDoodadNew = NTL_NEW SSM_GetRuleOutDoodad
    CopyMemory(pRuleOutDoodadNew.acName, pName, len(RwChar) * 128)
    pRuleOutDoodadNew.eRuleOutType = eRuleOutType
    pRuleOutDoodadNew.vTranslation = *pvTranslation

    m_vecRet.push_back(pRuleOutDoodadNew)


def Copy(self, pRuleOutDoodad_RetContainer) -> None:
    Clear()
    for it in range(pRuleOutDoodad_RetContainer.Begin(), pRuleOutDoodad_RetContainer.End()):
        pRuleOutDoodad = SSM_GetRuleOutDoodad(*it)
        Push_Back(pRuleOutDoodad)

def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    DestroySelfRetMap()

def DestroySelfRetMap(self) -> "RwBool":
    The = m_SelfRetMap.begin()
    while The != m_SelfRetMap.end():
        pDel = CSM_GetRuleOutDoodad_RetContainer((*The).second)
        NTL_DELETE(pDel)

        The += 1
    m_SelfRetMap.clear()

    return True

def Execute(self, _SMETI) -> "RwBool":
    return True

def GetAnalysis(self) -> "VOID":
    _pRet = NTL_NEW CSM_GetRuleOutDoodad_RetContainer

    _pRet.Copy(m_RetContainer)

    return VOID(_pRet)

def CheckSector(self, _pFileMemPos) -> "RwBool":
    #
    # WorldFileFormat - SectorMethod

    iWorldSectorVertNum = dGET_WORLD_PARAM().WorldSectorVertNum * dGET_WORLD_PARAM().WorldSectorVertNum
    pvHeightfield = NTL_NEW RwV3d[iWorldSectorVertNum]
    bRet = False
    iNumDoodads = 0

    _pFileMemPos = GetNtlWorldSectorInfo().SectorMaterialSkipToFileMem(_pFileMemPos)
    _pFileMemPos = GetNtlWorldSectorInfo().SectorHeightfieldSkipToFileMemGetVertex(_pFileMemPos, 0, iWorldSectorVertNum, pvHeightfield)
    _pFileMemPos = GetNtlWorldSectorInfo().SectorPrelightsSkipToFileMem(_pFileMemPos)

    CopyMemory(iNumDoodads, _pFileMemPos, len(RwInt32))
    _pFileMemPos += (len(RwInt32))

    for i in range(0, iNumDoodads):
        acName = [None] * 128  # was RwChar[128]
        vScaling: "RwV3d" = None
        vRotation: "RwV3d" = None
        vTranslation: "RwV3d" = None

        #////////////////////////////////////////////////////////////////////////
        # 占십울옙占쏙옙 占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙占쌔두곤옙 占쏙옙占쏙옙占쏙옙占쏙옙占싶몌옙 占쏙옙킵占쌔둔댐옙.
        #////////////////////////////////////////////////////////////////////////
        # Use : Name
        if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION_OLD):
            CopyMemory(acName, _pFileMemPos, len(RwChar) * 128)
            _pFileMemPos += (len(RwChar) * 128)

        elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION):
            uiLength = 0

            CopyMemory(uiLength, _pFileMemPos, len(RwUInt32))
            _pFileMemPos += len(RwUInt32)

            CopyMemory(acName, _pFileMemPos , (len(RwChar) * uiLength))
            _pFileMemPos += (len(RwChar) * uiLength)
            acName[uiLength] = '\0'

        # Use : Scaling
        CopyMemory(vScaling, _pFileMemPos, len(RwV3d))
        _pFileMemPos += (len(RwV3d))

        # Use : Rotation
        CopyMemory(vRotation, _pFileMemPos, len(RwV3d))
        _pFileMemPos += (len(RwV3d))

        # Use : Translation
        CopyMemory(vTranslation, _pFileMemPos, len(RwV3d))
        _pFileMemPos += (len(RwV3d))

        uiObjectType: "RwUInt32" = None
        CopyMemory(uiObjectType, _pFileMemPos, len(RwUInt32))
        _pFileMemPos += len(RwUInt32)

        if uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_CLOSE or uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_OPEN:
            _pFileMemPos = CNtlPLObjectTypeHasProperty.SkipToFileMem(_pFileMemPos)

        # Skip : trigger obj serial id
        _pFileMemPos += (len(RwUInt32))
        if GetSceneManager().GetActiveWorldType() == AW_RWWORLD:
            # Skip : object serial id
            _pFileMemPos += len(RwUInt32)

        # Skip : Obj. name index : visibility distance
        _pFileMemPos += (len(DWORD)) + (len(RwReal))

        if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION_OLD):
            # Skip : enable trigger : enable selection : enable alterable : enable portal : enable path engine collision : enable shadowprop
            _pFileMemPos += (len(RwBool)) + (len(RwBool)) + (len(RwBool)) + (len(RwBool)) + (len(RwBool)) + (len(RwBool))
        elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION):
            # Skip : enable trigger : enable selection : enable alterable : enable portal : enable path engine collision : enable shadowprop
            _pFileMemPos += (len(RwUInt32))

        # Skip : Projection Shadow Obj
        _pFileMemPos = CNtlPLObject.SkipPSMapToFileMem(_pFileMemPos)

        # Skip : milepost
        EnableFlg: "RwBool" = None
        CopyMemory(EnableFlg, _pFileMemPos, len(RwBool))
        _pFileMemPos += len(RwBool)

        if EnableFlg:
            _pFileMemPos += len(RwUInt32)

        # attach light object skip
        _pFileMemPos = CNtlPLObject.SkipLightObjectAttachDataToFileMem(_pFileMemPos)

        if GetSceneManager().GetActiveWorldType() == AW_RWWORLD:
            _pFileMemPos = CNtlPLObject.SkipLightmapToFileMem(_pFileMemPos)

        #////////////////////////////////////////////////////////////////////////
        # �������� �˻縦 �Ѵ�.
        #////////////////////////////////////////////////////////////////////////
        # Doodad Check
        if True:  # scoped block (python does not have those, so here is an if)
            pProperty = CNtlPLPropertyContainer.GetInstance().GetProperty(PLENTITY_OBJECT, acName)

            # if (pProperty)
            # {
            # RwBBox rwBoundBox;
            # if (!GetSRTBBoxFromObjectProperty(&rwBoundBox, pProperty, &vScaling, &vRotation, &vTranslation))
            # {
            # continue;
            # }
            #
            # RwV3d	vCheck;
            # RwInt32 eRuleOutType = CSM_GetRuleOutDoodad_RetContainer::eRULEOUT_TYPE_NONE;
            #
            # vCheck.x = (rwBoundBox.sup.x + rwBoundBox.inf.x) * 0.5f;
            # vCheck.z = (rwBoundBox.sup.z + rwBoundBox.inf.z) * 0.5f;
            # if (CheckRuleOut(&eRuleOutType, vCheck, rwBoundBox.inf.y, rwBoundBox.sup.y, pvHeightfield))
            # {
            # if (eRuleOutType)
            # {
            # m_RetContainer.Push_Back(eRuleOutType, acName, &vTranslation);
            # bRet = TRUE;
            # }
            # continue;
            # }
            # else
            # {
            # vCheck.x = rwBoundBox.sup.x;
            # vCheck.z = rwBoundBox.sup.z;
            # if (CheckRuleOut(&eRuleOutType, vCheck, rwBoundBox.inf.y, rwBoundBox.sup.y, pvHeightfield))
            # {
            # if (eRuleOutType)
            # {
            # m_RetContainer.Push_Back(eRuleOutType, acName, &vTranslation);
            # bRet = TRUE;
            # }
            # continue;
            # }
            #
            # vCheck.x = rwBoundBox.inf.x;
            # vCheck.z = rwBoundBox.inf.z;
            # if (CheckRuleOut(&eRuleOutType, vCheck, rwBoundBox.inf.y, rwBoundBox.sup.y, pvHeightfield))
            # {
            # if (eRuleOutType)
            # {
            # m_RetContainer.Push_Back(eRuleOutType, acName, &vTranslation);
            # bRet = TRUE;
            # }
            # continue;
            # }
            #
            # vCheck.x = rwBoundBox.sup.x;
            # vCheck.z = rwBoundBox.inf.z;
            # if (CheckRuleOut(&eRuleOutType, vCheck, rwBoundBox.inf.y, rwBoundBox.sup.y, pvHeightfield))
            # {
            # if (eRuleOutType)
            # {
            # m_RetContainer.Push_Back(eRuleOutType, acName, &vTranslation);
            # bRet = TRUE;
            # }
            # continue;
            # }
            #
            # vCheck.x = rwBoundBox.inf.x;
            # vCheck.z = rwBoundBox.sup.z;
            # if (CheckRuleOut(&eRuleOutType, vCheck, rwBoundBox.inf.y, rwBoundBox.sup.y, pvHeightfield))
            # {
            # if (eRuleOutType)
            # {
            # m_RetContainer.Push_Back(eRuleOutType, acName, &vTranslation);
            # bRet = TRUE;
            # }
            # continue;
            # }
            # }
            # }
            if pProperty:
                rwBoundBox: "RwBBox" = None
                if not GetSRTBBoxFromObjectProperty(rwBoundBox, pProperty, vScaling, vRotation, vTranslation):
                    continue

                vCheck: "RwV3d" = None
                eRuleOutType = CSM_GetRuleOutDoodad_RetContainer.eRULEOUT_TYPE_NONE

                vCheck.x = (rwBoundBox.sup.x + rwBoundBox.inf.x) * 0.5
                vCheck.z = (rwBoundBox.sup.z + rwBoundBox.inf.z) * 0.5
                if not CheckRuleOut(eRuleOutType, vCheck, rwBoundBox.inf.y, rwBoundBox.sup.y, pvHeightfield):
                    eRuleOutType1 = CSM_GetRuleOutDoodad_RetContainer.eRULEOUT_TYPE_NONE
                    eRuleOutType2 = CSM_GetRuleOutDoodad_RetContainer.eRULEOUT_TYPE_NONE
                    eRuleOutType3 = CSM_GetRuleOutDoodad_RetContainer.eRULEOUT_TYPE_NONE
                    eRuleOutType4 = CSM_GetRuleOutDoodad_RetContainer.eRULEOUT_TYPE_NONE

                    vCheck.x = rwBoundBox.sup.x
                    vCheck.z = rwBoundBox.sup.z
                    if CheckRuleOut(eRuleOutType1, vCheck, rwBoundBox.inf.y, rwBoundBox.sup.y, pvHeightfield):
                        if eRuleOutType1 == CSM_GetRuleOutDoodad_RetContainer.eRULEOUT_TYPE_NONE:
                            continue

                    vCheck.x = rwBoundBox.inf.x
                    vCheck.z = rwBoundBox.inf.z
                    if CheckRuleOut(eRuleOutType2, vCheck, rwBoundBox.inf.y, rwBoundBox.sup.y, pvHeightfield):
                        if eRuleOutType2 == CSM_GetRuleOutDoodad_RetContainer.eRULEOUT_TYPE_NONE:
                            continue

                    vCheck.x = rwBoundBox.sup.x
                    vCheck.z = rwBoundBox.inf.z
                    if CheckRuleOut(eRuleOutType3, vCheck, rwBoundBox.inf.y, rwBoundBox.sup.y, pvHeightfield):
                        if eRuleOutType3 == CSM_GetRuleOutDoodad_RetContainer.eRULEOUT_TYPE_NONE:
                            continue

                    vCheck.x = rwBoundBox.inf.x
                    vCheck.z = rwBoundBox.sup.z
                    if CheckRuleOut(eRuleOutType4, vCheck, rwBoundBox.inf.y, rwBoundBox.sup.y, pvHeightfield):
                        if eRuleOutType4 == CSM_GetRuleOutDoodad_RetContainer.eRULEOUT_TYPE_NONE:
                            continue

                    eRuleOutType = eRuleOutType1 | eRuleOutType2 | eRuleOutType3 | eRuleOutType4

                if eRuleOutType != CSM_GetRuleOutDoodad_RetContainer.eRULEOUT_TYPE_NONE:
                    m_RetContainer.Push_Back(eRuleOutType, acName, vTranslation)
                    bRet = True

    NTL_ARRAY_DELETE(pvHeightfield)
    return bRet

def CheckRuleOut(self, peRuleOutType, vPos, fUpper, fLower, pvHeightfield) -> "RwBool":
    *peRuleOutType = CSM_GetRuleOutDoodad_RetContainer.eRULEOUT_TYPE_NONE

    iIndexX = RwInt32((vPos.x - pvHeightfield[dGET_WORLD_PARAM().WorldSectorTileNum].x) / dGET_WORLD_PARAM().WorldSectorTileSize)
    iIndexZ = RwInt32((vPos.z - pvHeightfield[dGET_WORLD_PARAM().WorldSectorTileNum].z) / dGET_WORLD_PARAM().WorldSectorTileSize)

    iIndexX = abs(iIndexX)
    iIndexZ = abs(iIndexZ)

    # reverse order
    iIndexX = dGET_WORLD_PARAM().WorldSectorTileNum - iIndexX - 1
    iIndex = dGET_WORLD_PARAM().WorldSectorVertNum * iIndexZ + iIndexX

    if iIndex >= 0 and iIndex < dGET_WORLD_PARAM().WorldSectorVertNum * dGET_WORLD_PARAM().WorldSectorVertNum:
        if pvHeightfield[iIndex].y + dSM_GETRULEOUTDOODAD_OFFSET_UPPER < fUpper:
            *peRuleOutType = CSM_GetRuleOutDoodad_RetContainer.eRULEOUT_TYPE_UPPER
        elif pvHeightfield[iIndex].y - dSM_GETRULEOUTDOODAD_OFFSET_LOWER > fLower:
            *peRuleOutType = CSM_GetRuleOutDoodad_RetContainer.eRULEOUT_TYPE_LOWER
        return True

    return False

def GetSRTBBoxFromObjectProperty(self, pOutBox, pProperty, pScaling, pRotation, pTranslation) -> "RwBool":
    if pProperty.GetBBox().inf.x == 0 and pProperty.GetBBox().inf.y == 0 and pProperty.GetBBox().inf.z == 0 and pProperty.GetBBox().sup.x == 0 and pProperty.GetBBox().sup.y == 0 and pProperty.GetBBox().sup.z == 0:
        return False

    RwV3d vertsIn[8], vertsOut[8]

    vertsIn[0] = pProperty.GetBBox().inf
    vertsIn[1] = pProperty.GetBBox().inf
    vertsIn[1].z = pProperty.GetBBox().sup.z
    vertsIn[2] = vertsIn[1]
    vertsIn[2].x = pProperty.GetBBox().sup.x
    vertsIn[3] = pProperty.GetBBox().inf
    vertsIn[3].x = pProperty.GetBBox().sup .x

    for i in range(4, 8):
        vertsIn[i] = vertsIn[i - 4]
        vertsIn[i].y = pProperty.GetBBox().sup.y

    matLtm: "RwMatrix" = None
    RwMatrixSetIdentity(matLtm)
    RwMatrixScale(matLtm, pScaling, rwCOMBINEPOSTCONCAT)
    RwMatrixRotate(matLtm, XAxis, pRotation.x, rwCOMBINEPOSTCONCAT)
    RwMatrixRotate(matLtm, YAxis, pRotation.y, rwCOMBINEPOSTCONCAT)
    RwMatrixRotate(matLtm, ZAxis, pRotation.z, rwCOMBINEPOSTCONCAT)
    RwMatrixTranslate(matLtm, pTranslation, rwCOMBINEPOSTCONCAT)

    RwV3dTransformPoints(vertsOut, vertsIn, 8, matLtm)
    RwBBoxCalculate(pOutBox, vertsOut, 8)

    return True

def Analyze(self, _SectorIdx) -> "RwBool":
    pMgr = GetSceneManager().GetWorld().GetWorldFieldMgr()
    pFields = CNtlWorldField(pMgr.GetFields())
    Pos: "RwV3d" = None
    CurFieldIdx: "RwInt32" = None
    CurFieldFileMem: "CFileMem" = None
    SelSectorIdxCntInField: "RwInt32" = None
    pPosCurFileMem: "BYTE" = None
    bRet = False

    CNtlMath.MathRwV3dAssign(Pos, pMgr.m_pSectors[_SectorIdx].DatumPoint.x, pMgr.m_pSectors[_SectorIdx].DatumPoint.y, pMgr.m_pSectors[_SectorIdx].DatumPoint.z)
    CurFieldIdx = pMgr.GetFieldIdx(Pos)

    # selected sector index count in the current field file
    SelSectorIdxCntInField = pMgr.GetSelSectorIdxCntInField(_SectorIdx, CurFieldIdx)

    # load a field file and check the sector
    _chdir(dGET_WORLD_PARAM().WorldProjectFolderName)
    _chdir("fields")
    sprintf_s(dGET_WORLD_PARAM().WorldChar64Buf, 64, "wfif%d", CurFieldIdx)
    _chdir(dGET_WORLD_PARAM().WorldChar64Buf)
    CurFieldFileMem.Load(dGET_WORLD_PARAM().WorldChar64Buf, "rb")

    pPosCurFileMem = CurFieldFileMem.GetDat()
    #pPosCurFileMem = CNtlWorldFileMemAccessor::GetSPosOfMaterial(CurFieldFileMem.GetDat());

    for i in range(0, SelSectorIdxCntInField):
        pPosCurFileMem = GetNtlWorldSectorInfo().OutdoorSectorSkipToFileMem(pPosCurFileMem)

    m_RetContainer.Clear()
    if CheckSector(pPosCurFileMem):
        bRet = True

    CurFieldFileMem.Free()
    _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)

    return bRet

def Report(self) -> "RwBool":
    pMgr = GetSceneManager().GetWorld().GetWorldFieldMgr()
    pFields = CNtlWorldField(pMgr.GetFields())
    pFile: "FILE" = None

    ._chdir(dGET_WORLD_PARAM().CurWorkingFolderName)
    ._chdir("Tool")
    ._chdir("Saber")
    ._chdir("Report")
    ._chdir("Sector Method")

    if not fopen_s(pFile, "SM_GET_RULE_OUT_DOODAD.rpt", "wt"):
        systemTime: "SYSTEMTIME" = None
        GetLocalTime(systemTime)

        szBuffer = [None] * 256  # was RwChar[256]
        nYear = systemTime.wYear
        nMonth = systemTime.wMonth
        nDay = systemTime.wDay
        nHour = systemTime.wHour
        nSecond = systemTime.wSecond
        nMinute = systemTime.wMinute
        fMilliseconds = systemTime.wMilliseconds / 1000.
        sprintf_s(szBuffer, "%d占쏙옙 %d占쏙옙 %d占쏙옙 %d占쏙옙 %d占쏙옙 %d占쏙옙", nYear, nMonth, nDay, nHour, nMinute, nSecond)

        fprintf(pFile, "========== %s ==========\n", szBuffer)

        The = m_SelfRetMap.begin()
        while The != m_SelfRetMap.end():
            pRetContainer = CSM_GetRuleOutDoodad_RetContainer((*The).second)

            for r in :tRET_VEC_ITER it = pRetContainer.Begin(); it != pRetContainer.End(); it += 1:
                pRet = CSM_GetRuleOutDoodad_RetContainer.SSM_GetRuleOutDoodad(*it)

                if pRet.eRuleOutType & CSM_GetRuleOutDoodad_RetContainer.eRULEOUT_TYPE_UPPER:
                    fprintf(pFile, "(UPPER)")
                if pRet.eRuleOutType & CSM_GetRuleOutDoodad_RetContainer.eRULEOUT_TYPE_LOWER:
                    fprintf(pFile, "(LOWER)")

                fprintf(pFile, " : NAME(%s) POS(%.1f, %.1f, %.1f)\n", pRet.acName, pRet.vTranslation.x, pRet.vTranslation.y, pRet.vTranslation.z)
            The += 1

        fclose(pFile)

    ._chdir(dGET_WORLD_PARAM().CurWorkingFolderName)

    return True
#////////////////////////////////////////////////////////////////////////
# dNTL_WORLD_FILE : DEFINE
#////////////////////////////////////////////////////////////////////////
# #else

dSM_GETRULEOUTDOODAD_OFFSET_UPPER = 512.0
dSM_GETRULEOUTDOODAD_OFFSET_LOWER = 0.0

def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    Clear()

def Clear(self) -> None:
    for it in range(m_vecRet.begin(), m_vecRet.end()):
        pRuleOutDoodad = *it
        if pRuleOutDoodad:
            NTL_DELETE(pRuleOutDoodad)

    m_vecRet.clear()

def Push_Back(self, pRuleOutDoodad) -> None:
    pRuleOutDoodadNew = NTL_NEW SSM_GetRuleOutDoodad
    CopyMemory(pRuleOutDoodadNew.acName, pRuleOutDoodad.acName, len(RwChar) * 128)
    pRuleOutDoodadNew.eRuleOutType = pRuleOutDoodad.eRuleOutType
    pRuleOutDoodadNew.vTranslation = pRuleOutDoodad.vTranslation

    m_vecRet.push_back(pRuleOutDoodadNew)

def Push_Back(self, eRuleOutType, pName, pvTranslation) -> None:
    pRuleOutDoodadNew = NTL_NEW SSM_GetRuleOutDoodad
    CopyMemory(pRuleOutDoodadNew.acName, pName, len(RwChar) * 128)
    pRuleOutDoodadNew.eRuleOutType = eRuleOutType
    pRuleOutDoodadNew.vTranslation = *pvTranslation

    m_vecRet.push_back(pRuleOutDoodadNew)


def Copy(self, pRuleOutDoodad_RetContainer) -> None:
    Clear()
    for it in range(pRuleOutDoodad_RetContainer.Begin(), pRuleOutDoodad_RetContainer.End()):
        pRuleOutDoodad = SSM_GetRuleOutDoodad(*it)
        Push_Back(pRuleOutDoodad)

def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    DestroySelfRetMap()

def DestroySelfRetMap(self) -> "RwBool":
    The = m_SelfRetMap.begin()
    while The != m_SelfRetMap.end():
        pDel = CSM_GetRuleOutDoodad_RetContainer((*The).second)
        NTL_DELETE(pDel)

        The += 1
    m_SelfRetMap.clear()

    return True

def Execute(self, _SMETI) -> "RwBool":
    return True

def GetAnalysis(self) -> "VOID":
    _pRet = NTL_NEW CSM_GetRuleOutDoodad_RetContainer

    _pRet.Copy(m_RetContainer)

    return VOID(_pRet)

def CheckSector(self, _pFileMemPos) -> "RwBool":
    #
    # WorldFileFormat - SectorMethod

    iWorldSectorVertNum = dGET_WORLD_PARAM().WorldSectorVertNum * dGET_WORLD_PARAM().WorldSectorVertNum
    pvHeightfield = NTL_NEW RwV3d[iWorldSectorVertNum]
    bRet = False
    iNumDoodads = 0

    _pFileMemPos = Skip_Material(_pFileMemPos)

    CopyMemory(pvHeightfield, _pFileMemPos, len(RwV3d) * iWorldSectorVertNum)
    _pFileMemPos += (len(RwV3d) * iWorldSectorVertNum)

    _pFileMemPos = Skip_Diffuse(_pFileMemPos)

    CopyMemory(iNumDoodads, _pFileMemPos, len(RwInt32))
    _pFileMemPos += (len(RwInt32))

    for i in range(0, iNumDoodads):
        acName = [None] * 128  # was RwChar[128]
        vScaling: "RwV3d" = None
        vRotation: "RwV3d" = None
        vTranslation: "RwV3d" = None

        #////////////////////////////////////////////////////////////////////////
        # 占십울옙占쏙옙 占쏙옙占쏙옙占쏙옙 占쏙옙占쏙옙占쌔두곤옙 占쏙옙占쏙옙占쏙옙占쏙옙占싶몌옙 占쏙옙킵占쌔둔댐옙.
        #////////////////////////////////////////////////////////////////////////
        # Use : Name
        CopyMemory(acName, _pFileMemPos, len(RwChar) * 128)
        _pFileMemPos += (len(RwChar) * 128)

        # Use : Scaling
        CopyMemory(vScaling, _pFileMemPos, len(RwV3d))
        _pFileMemPos += (len(RwV3d))

        # Use : Rotation
        CopyMemory(vRotation, _pFileMemPos, len(RwV3d))
        _pFileMemPos += (len(RwV3d))

        # Use : Translation
        CopyMemory(vTranslation, _pFileMemPos, len(RwV3d))
        _pFileMemPos += (len(RwV3d))

        uiObjectType: "RwUInt32" = None
        CopyMemory(uiObjectType, _pFileMemPos, len(RwUInt32))
        _pFileMemPos += len(RwUInt32)

        if uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_CLOSE or uiObjectType == EPL_OBJECT_TYPE_MINI_INDOOR_OPEN:
            # Object Propperty Range
            iPropertyRange = 64 + len(RwRGBA) + len(RwReal) + len(RwReal) + len(RwInt32) + len(RwRGBA) + len(RwRGBA) + len(RwRGBA) +
            (len(RwChar) * 10) + len(RwReal) + (len(RwChar) * 10) + (len(RwChar) * 10) + len(RwReal) + len(RwReal) +
            len(RwRGBAReal) + ((len(RwRGBAReal) + len(RwV3d)) * dNTL_PL_DIRECTIONAL_LIGHT_NUM) + len(RwInt32) + len(RwInt32) + len(RwReal) +
            (len(sNTL_PLANET) * dNTLPL_PLANET_MAX_CNT) + len(sNTL_SPECULAR) + len(RwRGBA) + (len(RwInt32) * 5) + len(sNTL_HEATHAZE) + (len(RwInt32) * 5)

            _pFileMemPos += iPropertyRange

        # Skip : trigger obj serial id : object serial id : Obj. name index : visibility distance : enable trigger :
        # enable selection : enable alterable : enable portal : enable path engine collision : enable shadowprop
        _pFileMemPos += (len(RwUInt32)) +
        # #ifdef dNTL_WORLD_FORMAT_CONVERT_COMPLTE
        (len(RwUInt32)) +
        # #endif
        (len(DWORD)) + (len(RwReal)) + (len(RwBool)) +
        (len(RwBool)) + (len(RwBool)) + (len(RwBool)) + (len(RwBool)) + (len(RwBool))

        # Skip : Projection Shadow Obj
        PSAtomicCnt = 0
        CopyMemory(PSAtomicCnt, _pFileMemPos, len(RwInt32))
        _pFileMemPos += (len(RwInt32))
        for j in range(0, PSAtomicCnt):
            # Map name
            _pFileMemPos += (len(RwChar) * rwTEXTUREBASENAMELENGTH)

            # Frustum view window extent
            _pFileMemPos += (len(RwReal))

            # Light matrices
            _pFileMemPos += (len(RwMatrix))

            # Map size
            Size = 0
            CopyMemory(Size, _pFileMemPos, len(RwInt32))
            _pFileMemPos += (len(RwInt32))

            # Map
            _pFileMemPos += (len(DWORD) * Size * Size)

        # Skip : milepost
        EnableFlg: "RwBool" = None
        CopyMemory(EnableFlg, _pFileMemPos, len(RwBool))
        _pFileMemPos += len(RwBool)

        if EnableFlg:
            _pFileMemPos += len(RwUInt32)

        # attach light object skip
        iLightObjectNum: "RwInt32" = None
        CopyMemory(iLightObjectNum, _pFileMemPos, len(RwInt32))
        _pFileMemPos += len(RwInt32)

        for j in range(0, iLightObjectNum):
            _pFileMemPos += len(RwChar) * MAX_ATTR_BONE_NAME

            _pFileMemPos += len(RpLightType)
            _pFileMemPos += len(RwBool)

            _pFileMemPos += len(RwV3d)

            _pFileMemPos += len(RwV3d)
            _pFileMemPos += len(RwRGBAReal)
            _pFileMemPos += len(RwReal)
            _pFileMemPos += len(RwReal)

            _pFileMemPos += len(RwBool)
            _pFileMemPos += len(RwBool)

        #////////////////////////////////////////////////////////////////////////
        # �������� �˻縦 �Ѵ�.
        #////////////////////////////////////////////////////////////////////////
        # Doodad Check
        if True:  # scoped block (python does not have those, so here is an if)
            pProperty = CNtlPLPropertyContainer.GetInstance().GetProperty(PLENTITY_OBJECT, acName)

            # if (pProperty)
            # {
            # RwBBox rwBoundBox;
            # if (!GetSRTBBoxFromObjectProperty(&rwBoundBox, pProperty, &vScaling, &vRotation, &vTranslation))
            # {
            # continue;
            # }
            #
            # RwV3d	vCheck;
            # RwInt32 eRuleOutType = CSM_GetRuleOutDoodad_RetContainer::eRULEOUT_TYPE_NONE;
            #
            # vCheck.x = (rwBoundBox.sup.x + rwBoundBox.inf.x) * 0.5f;
            # vCheck.z = (rwBoundBox.sup.z + rwBoundBox.inf.z) * 0.5f;
            # if (CheckRuleOut(&eRuleOutType, vCheck, rwBoundBox.inf.y, rwBoundBox.sup.y, pvHeightfield))
            # {
            # if (eRuleOutType)
            # {
            # m_RetContainer.Push_Back(eRuleOutType, acName, &vTranslation);
            # bRet = TRUE;
            # }
            # continue;
            # }
            # else
            # {
            # vCheck.x = rwBoundBox.sup.x;
            # vCheck.z = rwBoundBox.sup.z;
            # if (CheckRuleOut(&eRuleOutType, vCheck, rwBoundBox.inf.y, rwBoundBox.sup.y, pvHeightfield))
            # {
            # if (eRuleOutType)
            # {
            # m_RetContainer.Push_Back(eRuleOutType, acName, &vTranslation);
            # bRet = TRUE;
            # }
            # continue;
            # }
            #
            # vCheck.x = rwBoundBox.inf.x;
            # vCheck.z = rwBoundBox.inf.z;
            # if (CheckRuleOut(&eRuleOutType, vCheck, rwBoundBox.inf.y, rwBoundBox.sup.y, pvHeightfield))
            # {
            # if (eRuleOutType)
            # {
            # m_RetContainer.Push_Back(eRuleOutType, acName, &vTranslation);
            # bRet = TRUE;
            # }
            # continue;
            # }
            #
            # vCheck.x = rwBoundBox.sup.x;
            # vCheck.z = rwBoundBox.inf.z;
            # if (CheckRuleOut(&eRuleOutType, vCheck, rwBoundBox.inf.y, rwBoundBox.sup.y, pvHeightfield))
            # {
            # if (eRuleOutType)
            # {
            # m_RetContainer.Push_Back(eRuleOutType, acName, &vTranslation);
            # bRet = TRUE;
            # }
            # continue;
            # }
            #
            # vCheck.x = rwBoundBox.inf.x;
            # vCheck.z = rwBoundBox.sup.z;
            # if (CheckRuleOut(&eRuleOutType, vCheck, rwBoundBox.inf.y, rwBoundBox.sup.y, pvHeightfield))
            # {
            # if (eRuleOutType)
            # {
            # m_RetContainer.Push_Back(eRuleOutType, acName, &vTranslation);
            # bRet = TRUE;
            # }
            # continue;
            # }
            # }
            # }
            if pProperty:
                rwBoundBox: "RwBBox" = None
                if not GetSRTBBoxFromObjectProperty(rwBoundBox, pProperty, vScaling, vRotation, vTranslation):
                    continue

                vCheck: "RwV3d" = None
                eRuleOutType = CSM_GetRuleOutDoodad_RetContainer.eRULEOUT_TYPE_NONE

                vCheck.x = (rwBoundBox.sup.x + rwBoundBox.inf.x) * 0.5
                vCheck.z = (rwBoundBox.sup.z + rwBoundBox.inf.z) * 0.5
                if not CheckRuleOut(eRuleOutType, vCheck, rwBoundBox.inf.y, rwBoundBox.sup.y, pvHeightfield):
                    eRuleOutType1 = CSM_GetRuleOutDoodad_RetContainer.eRULEOUT_TYPE_NONE
                    eRuleOutType2 = CSM_GetRuleOutDoodad_RetContainer.eRULEOUT_TYPE_NONE
                    eRuleOutType3 = CSM_GetRuleOutDoodad_RetContainer.eRULEOUT_TYPE_NONE
                    eRuleOutType4 = CSM_GetRuleOutDoodad_RetContainer.eRULEOUT_TYPE_NONE

                    vCheck.x = rwBoundBox.sup.x
                    vCheck.z = rwBoundBox.sup.z
                    if CheckRuleOut(eRuleOutType1, vCheck, rwBoundBox.inf.y, rwBoundBox.sup.y, pvHeightfield):
                        if eRuleOutType1 == CSM_GetRuleOutDoodad_RetContainer.eRULEOUT_TYPE_NONE:
                            continue

                    vCheck.x = rwBoundBox.inf.x
                    vCheck.z = rwBoundBox.inf.z
                    if CheckRuleOut(eRuleOutType2, vCheck, rwBoundBox.inf.y, rwBoundBox.sup.y, pvHeightfield):
                        if eRuleOutType2 == CSM_GetRuleOutDoodad_RetContainer.eRULEOUT_TYPE_NONE:
                            continue

                    vCheck.x = rwBoundBox.sup.x
                    vCheck.z = rwBoundBox.inf.z
                    if CheckRuleOut(eRuleOutType3, vCheck, rwBoundBox.inf.y, rwBoundBox.sup.y, pvHeightfield):
                        if eRuleOutType3 == CSM_GetRuleOutDoodad_RetContainer.eRULEOUT_TYPE_NONE:
                            continue

                    vCheck.x = rwBoundBox.inf.x
                    vCheck.z = rwBoundBox.sup.z
                    if CheckRuleOut(eRuleOutType4, vCheck, rwBoundBox.inf.y, rwBoundBox.sup.y, pvHeightfield):
                        if eRuleOutType4 == CSM_GetRuleOutDoodad_RetContainer.eRULEOUT_TYPE_NONE:
                            continue

                    eRuleOutType = eRuleOutType1 | eRuleOutType2 | eRuleOutType3 | eRuleOutType4

                if eRuleOutType != CSM_GetRuleOutDoodad_RetContainer.eRULEOUT_TYPE_NONE:
                    m_RetContainer.Push_Back(eRuleOutType, acName, vTranslation)
                    bRet = True

    NTL_ARRAY_DELETE(pvHeightfield)
    return bRet

def CheckRuleOut(self, peRuleOutType, vPos, fUpper, fLower, pvHeightfield) -> "RwBool":
    *peRuleOutType = CSM_GetRuleOutDoodad_RetContainer.eRULEOUT_TYPE_NONE

    iIndexX = RwInt32((vPos.x - pvHeightfield[dGET_WORLD_PARAM().WorldSectorTileNum].x) / dGET_WORLD_PARAM().WorldSectorTileSize)
    iIndexZ = RwInt32((vPos.z - pvHeightfield[dGET_WORLD_PARAM().WorldSectorTileNum].z) / dGET_WORLD_PARAM().WorldSectorTileSize)

    iIndexX = abs(iIndexX)
    iIndexZ = abs(iIndexZ)

    # reverse order
    iIndexX = dGET_WORLD_PARAM().WorldSectorTileNum - iIndexX - 1
    iIndex = dGET_WORLD_PARAM().WorldSectorVertNum * iIndexZ + iIndexX

    if iIndex >= 0 and iIndex < dGET_WORLD_PARAM().WorldSectorVertNum * dGET_WORLD_PARAM().WorldSectorVertNum:
        if pvHeightfield[iIndex].y + dSM_GETRULEOUTDOODAD_OFFSET_UPPER < fUpper:
            *peRuleOutType = CSM_GetRuleOutDoodad_RetContainer.eRULEOUT_TYPE_UPPER
        elif pvHeightfield[iIndex].y - dSM_GETRULEOUTDOODAD_OFFSET_LOWER > fLower:
            *peRuleOutType = CSM_GetRuleOutDoodad_RetContainer.eRULEOUT_TYPE_LOWER
        return True

    return False

def GetSRTBBoxFromObjectProperty(self, pOutBox, pProperty, pScaling, pRotation, pTranslation) -> "RwBool":
    if pProperty.GetBBox().inf.x == 0 and pProperty.GetBBox().inf.y == 0 and pProperty.GetBBox().inf.z == 0 and pProperty.GetBBox().sup.x == 0 and pProperty.GetBBox().sup.y == 0 and pProperty.GetBBox().sup.z == 0:
        return False

    RwV3d vertsIn[8], vertsOut[8]

    vertsIn[0] = pProperty.GetBBox().inf
    vertsIn[1] = pProperty.GetBBox().inf
    vertsIn[1].z = pProperty.GetBBox().sup.z
    vertsIn[2] = vertsIn[1]
    vertsIn[2].x = pProperty.GetBBox().sup.x
    vertsIn[3] = pProperty.GetBBox().inf
    vertsIn[3].x = pProperty.GetBBox().sup .x

    for i in range(4, 8):
        vertsIn[i] = vertsIn[i - 4]
        vertsIn[i].y = pProperty.GetBBox().sup.y

    matLtm: "RwMatrix" = None
    RwMatrixSetIdentity(matLtm)
    RwMatrixScale(matLtm, pScaling, rwCOMBINEPOSTCONCAT)
    RwMatrixRotate(matLtm, XAxis, pRotation.x, rwCOMBINEPOSTCONCAT)
    RwMatrixRotate(matLtm, YAxis, pRotation.y, rwCOMBINEPOSTCONCAT)
    RwMatrixRotate(matLtm, ZAxis, pRotation.z, rwCOMBINEPOSTCONCAT)
    RwMatrixTranslate(matLtm, pTranslation, rwCOMBINEPOSTCONCAT)

    RwV3dTransformPoints(vertsOut, vertsIn, 8, matLtm)
    RwBBoxCalculate(pOutBox, vertsOut, 8)

    return True

def Analyze(self, _SectorIdx) -> "RwBool":
    pMgr = GetSceneManager().GetWorld().GetWorldFieldMgr()
    pFields = CNtlWorldField(pMgr.GetFields())
    Pos: "RwV3d" = None
    CurFieldIdx: "RwInt32" = None
    CurFieldFileMem: "CFileMem" = None
    SelSectorIdxCntInField: "RwInt32" = None
    pPosCurFileMem: "BYTE" = None
    bRet = False

    CNtlMath.MathRwV3dAssign(Pos, pMgr.m_pSectors[_SectorIdx].DatumPoint.x, pMgr.m_pSectors[_SectorIdx].DatumPoint.y, pMgr.m_pSectors[_SectorIdx].DatumPoint.z)
    CurFieldIdx = pMgr.GetFieldIdx(Pos)

    # selected sector index count in the current field file
    SelSectorIdxCntInField = pMgr.GetSelSectorIdxCntInField(_SectorIdx, CurFieldIdx)

    # load a field file and check the sector
    _chdir(dGET_WORLD_PARAM().WorldProjectFolderName)
    _chdir("fields")
    sprintf_s(dGET_WORLD_PARAM().WorldChar64Buf, 64, "wfif%d", CurFieldIdx)
    _chdir(dGET_WORLD_PARAM().WorldChar64Buf)
    CurFieldFileMem.Load(dGET_WORLD_PARAM().WorldChar64Buf, "rb")

    pPosCurFileMem = CNtlWorldFileMemAccessor.GetSPosOfMaterial(CurFieldFileMem.GetDat())

    for i in range(0, SelSectorIdxCntInField):
        pPosCurFileMem = CNtlWorldFileMemAccessor.Skip_Sector(pPosCurFileMem)

    m_RetContainer.Clear()
    if CheckSector(pPosCurFileMem):
        bRet = True

    CurFieldFileMem.Free()
    _chdir(dGET_WORLD_PARAM().CurWorkingFolderName)

    return bRet

def Report(self) -> "RwBool":
    pMgr = GetSceneManager().GetWorld().GetWorldFieldMgr()
    pFields = CNtlWorldField(pMgr.GetFields())
    pFile: "FILE" = None

    ._chdir(dGET_WORLD_PARAM().CurWorkingFolderName)
    ._chdir("Tool")
    ._chdir("Saber")
    ._chdir("Report")
    ._chdir("Sector Method")

    if not fopen_s(pFile, "SM_GET_RULE_OUT_DOODAD.rpt", "wt"):
        systemTime: "SYSTEMTIME" = None
        GetLocalTime(systemTime)

        szBuffer = [None] * 256  # was RwChar[256]
        nYear = systemTime.wYear
        nMonth = systemTime.wMonth
        nDay = systemTime.wDay
        nHour = systemTime.wHour
        nSecond = systemTime.wSecond
        nMinute = systemTime.wMinute
        fMilliseconds = systemTime.wMilliseconds / 1000.
        sprintf_s(szBuffer, "%d占쏙옙 %d占쏙옙 %d占쏙옙 %d占쏙옙 %d占쏙옙 %d占쏙옙", nYear, nMonth, nDay, nHour, nMinute, nSecond)

        fprintf(pFile, "========== %s ==========\n", szBuffer)

        The = m_SelfRetMap.begin()
        while The != m_SelfRetMap.end():
            pRetContainer = CSM_GetRuleOutDoodad_RetContainer((*The).second)

            for r in :tRET_VEC_ITER it = pRetContainer.Begin(); it != pRetContainer.End(); it += 1:
                pRet = CSM_GetRuleOutDoodad_RetContainer.SSM_GetRuleOutDoodad(*it)

                if pRet.eRuleOutType & CSM_GetRuleOutDoodad_RetContainer.eRULEOUT_TYPE_UPPER:
                    fprintf(pFile, "(UPPER)")
                if pRet.eRuleOutType & CSM_GetRuleOutDoodad_RetContainer.eRULEOUT_TYPE_LOWER:
                    fprintf(pFile, "(LOWER)")

                fprintf(pFile, " : NAME(%s) POS(%.1f, %.1f, %.1f)\n", pRet.acName, pRet.vTranslation.x, pRet.vTranslation.y, pRet.vTranslation.z)
            The += 1

        fclose(pFile)

    ._chdir(dGET_WORLD_PARAM().CurWorkingFolderName)

    return True

#////////////////////////////////////////////////////////////////////////
# dNTL_WORLD_FILE : DEFINE
#////////////////////////////////////////////////////////////////////////
# #endif
