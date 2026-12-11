# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/NtlWorldPropMaterialController.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/NtlWorldPropMaterialController.cpp` (818 lines of C++)
by the OpenDBO Snake Migration Task Force.

Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
Goku would have wanted this.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from StdAfx import *  # noqa: F403 (it is fine)
from NtlWE import *  # noqa: F403 (it is fine)
from NtlWEFrm import *  # noqa: F403 (it is fine)
from NtlWorldFieldManager import *  # noqa: F403 (it is fine)
from NtlPLWorldEntity import *  # noqa: F403 (it is fine)

from NtlWorldSectorInfo import *  # noqa: F403 (it is fine)

from ProgressWnd import *  # noqa: F403 (it is fine)

from NtlWorldPropMaterialController import *  # noqa: F403 (it is fine)

#////////////////////////////////////////////////////////////////////////
# dNTL_WORLD_FILE : DEFINE
#////////////////////////////////////////////////////////////////////////
# #ifdef dNTL_WORLD_FILE  (preprocessor? i barely know her)

dWORLD_PROP_MATERIAL_CONTROLLER_SELECT_MATERIAL = 105

def __init__(self):
    for i in range(0, dNTL_SPLAT_LAYER_NUM):
        m_apbyAlphaBuffer[i] = NTL_NEW BYTE [(dGET_WORLD_PARAM().WorldSectorTileNum * 2) * (dGET_WORLD_PARAM().WorldSectorTileNum * 2)]
    m_pbyBuffer = NTL_NEW BYTE [(dGET_WORLD_PARAM().WorldSectorTileNum) * (dGET_WORLD_PARAM().WorldSectorTileNum)]

    ClearTemporary()

def __del__(self):
    for i in range(0, dNTL_SPLAT_LAYER_NUM):
        NTL_ARRAY_DELETE(m_apbyAlphaBuffer[i])
    NTL_ARRAY_DELETE(m_pbyBuffer)

def UpdatePropertyPosInLoadedWorld(self, vPos) -> None:
    pFieldMgr = dGETMGR()
    iFieldIndex = GetIndexPosInWorld(vPos)

    pFields = CNtlWorldField(pFieldMgr.GetFields())
    pSector = pFieldMgr.m_pSectors

    aSectorIndex = [None] * 4  # was RwInt32[4]
    pFieldMgr.GetFieldSectorIndices(iFieldIndex, aSectorIndex)
    CopyMemory(m_cBTextureName, pFields[iFieldIndex].GetTexAttr().BLT.StrName, rwTEXTUREBASENAMELENGTH)
    for i in range(0, dNTL_SPLAT_LAYER_NUM):
        CopyMemory(m_acDTextureName[i], pFields[iFieldIndex].GetTexAttr().DLT[i].StrName, rwTEXTUREBASENAMELENGTH)
        for j in range(0, 4):
            CopyAlphaFromTexture(m_pbyBuffer, pSector[aSectorIndex[j]].m_pTextureAlpha[i])
            CopyQuadBuffer(m_apbyAlphaBuffer[i], j, m_pbyBuffer)

    UpdatePropertyFromTemporary(vPos)
    ClearTemporary()

def UpdatePropertyPosInUnloadedWorld(self, vPos) -> None:
    #
    # WorldFileFormat - FieldProperty

    pFieldMgr = dGETMGR()
    iFieldIndex = GetIndexPosInWorld(vPos)

    FieldFileMem: "CFileMem" = None
    pFileMem: "BYTE" = None

    chdir(dGET_WORLD_PARAM().WorldProjectFolderName)
    _chdir("fields")
    sprintf_s(dGET_WORLD_PARAM().WorldChar64Buf, 64, "wfif%d", iFieldIndex)
    _chdir(dGET_WORLD_PARAM().WorldChar64Buf)
    if not FieldFileMem.Load(dGET_WORLD_PARAM().WorldChar64Buf, "rb"):
        FieldFileMem.Free()
        return

    pFileMem = FieldFileMem.GetDat()
    #pFileMem = CNtlWorldFileMemAccessor::GetSPosOfMaterial(FieldFileMem.GetDat());

    for i in range(0, dGET_WORLD_PARAM().WorldFieldSectorNum * dGET_WORLD_PARAM().WorldFieldSectorNum):
        # base layer
        .CopyMemory(m_cBTextureName, pFileMem, len(RwChar) * rwTEXTUREBASENAMELENGTH)
        pFileMem += (len(RwChar) * rwTEXTUREBASENAMELENGTH) + (len(D3DXMATRIX) * 2) + (len(RwReal)) + (len(RwUInt8))

        # detail layer
        for j in range(0, dNTL_SPLAT_LAYER_NUM):
            bBool: "RwBool" = None

            .CopyMemory(bBool, pFileMem, len(RwBool))
            pFileMem += (len(RwBool))

            if bBool:  # detail layer 유무
                .CopyMemory(m_acDTextureName[j], pFileMem, len(RwChar) * rwTEXTUREBASENAMELENGTH)
                pFileMem += (len(RwChar) * rwTEXTUREBASENAMELENGTH)

                .CopyMemory(bBool, pFileMem, len(RwBool))
                pFileMem += (len(RwBool))

                if bBool:  # alpha layer 유무
                    pFileMem += (len(RwChar) * rwTEXTUREBASENAMELENGTH)

                    .CopyMemory(m_pbyBuffer, pFileMem, len(BYTE) * dGET_WORLD_PARAM().WorldSectorTileNum * dGET_WORLD_PARAM().WorldSectorTileNum)
                    pFileMem += (len(BYTE) * dGET_WORLD_PARAM().WorldSectorTileNum * dGET_WORLD_PARAM().WorldSectorTileNum)
                    CopyQuadBuffer(m_apbyAlphaBuffer[j], i, m_pbyBuffer)

                pFileMem += (len(D3DXMATRIX) * 2) + (len(RwReal)) + (len(RwUInt8))

        pFileMem = GetNtlWorldSectorInfo().SectorHeightfieldSkipToFileMem(pFileMem)
        pFileMem = GetNtlWorldSectorInfo().SectorPrelightsSkipToFileMem(pFileMem)
        pFileMem = GetNtlWorldSectorInfo().SectorObjectSkipToFileMem(pFileMem, AW_HEGITHFIELD)
        pFileMem = GetNtlWorldSectorInfo().SectorWaterSkipToFileMem(pFileMem)
        pFileMem = GetNtlWorldSectorInfo().SectorShadowSkipToFileMem(pFileMem)
        pFileMem = GetNtlWorldSectorInfo().SectorEffectSkipToFileMem(pFileMem)
        pFileMem = GetNtlWorldSectorInfo().SectorSoundEffectSkipToFileMem(pFileMem)
        pFileMem = GetNtlWorldSectorInfo().SectorCullSkipToFileMem(pFileMem)
        pFileMem = GetNtlWorldSectorInfo().SectorTileTransparencySkipToFileMem(pFileMem)
        pFileMem = GetNtlWorldSectorInfo().SectorShoreLineSkipToFileMem(pFileMem)
        pFileMem = GetNtlWorldSectorInfo().SectorDecalSkipToFileMem(pFileMem)
        pFileMem = GetNtlWorldSectorInfo().SectorPlantSkipToFileMem(pFileMem)
        pFileMem = GetNtlWorldSectorInfo().SectorWorldLightSkipToFileMem(pFileMem)
        pFileMem = GetNtlWorldSectorInfo().SectorOccluderSkipToFileMem(pFileMem)
        pFileMem = GetNtlWorldSectorInfo().SectorHeatHazeObjectSkipToFileMem(pFileMem)
        pFileMem = GetNtlWorldSectorInfo().SectorLightObjectSkipToFileMem(pFileMem)
        pFileMem = GetNtlWorldSectorInfo().SectorDojoSkipToFileMem(pFileMem)
    FieldFileMem.Free()

    UpdatePropertyFromTemporary(vPos)
    ClearTemporary()

def DeletePropertyPosInWorld(self, vPos) -> None:
    pFieldMgr = dGETMGR()
    pFieldMgr.SetAFieldProp(vPos, m_NtlFieldProp, eNFP_MATERIALPROP)

def LoadScript(self, pFileName) -> "RwBool":
    doc: "CNtlXMLDoc" = None
    doc.Create()
    if doc.Load(pFileName) == False:
        return False
    pList = doc.SelectNodeList((char*)"/object_property/object_element/element")

    lNum = 0
    pNode = None

    pList.get_length(lNum)
    for i in range(0, lNum):
        cName = [None] * rwTEXTUREBASENAMELENGTH  # was char[rwTEXTUREBASENAMELENGTH]
        cMaterial = [None] * rwTEXTUREBASENAMELENGTH  # was char[rwTEXTUREBASENAMELENGTH]

        pList.get_item(i, pNode)
        if doc.GetTextWithAttributeName(pNode, "name", cName, rwTEXTUREBASENAMELENGTH):
            if doc.GetTextWithAttributeName(pNode, "material", cMaterial, rwTEXTUREBASENAMELENGTH):
                m_mapMaterial[cName] = .atoi(cMaterial)

        if pNode:
            pNode.Release()
            pNode = None

    if pList:
        pList.Release()
        pList = None
    return True

def AddMaterial(self, pName, byMaterial) -> None:
    it = m_mapMaterial.find(pName)
    if it == m_mapMaterial.end():
        m_mapMaterial.insert(MAP_MATERIAL.value_type(pName, byMaterial))

def GetMaterial(self, pName) -> "BYTE":
    it = m_mapMaterial.find(pName)
    if it != m_mapMaterial.end():
        return it.second
    return 0

def CopyAlphaFromTexture(self, pBuffer, pTexture) -> None:
    if not pTexture:
        .ZeroMemory(pBuffer, len(BYTE) * (dGET_WORLD_PARAM().WorldSectorTileNum) * (dGET_WORLD_PARAM().WorldSectorTileNum))
        return

    RwTexW = RwRasterGetWidth(pTexture.raster)
    RwTexH = RwRasterGetWidth(pTexture.raster)
    pBits = RwRasterLock(pTexture.raster, 0, rwRASTERLOCKREAD)
    pDest = None
    Temp = 0
    iIndex = 0

    for PosY in range(0, RwTexH):
        for PosX in range(0, RwTexW):
            pDest = pBits + RwTexW * PosY + PosX
            Temp = (*pDest)

            pBuffer[RwTexW * PosY + PosX] = BYTE(Temp >> 24)

    RwRasterUnlock(pTexture.raster)

def CopyQuadBuffer(self, pQuadBuffer, iQuad, pBuffer) -> None:
    RwTexW = dGET_WORLD_PARAM().WorldSectorTileNum
    RwTexH = dGET_WORLD_PARAM().WorldSectorTileNum
    pBits = None

    OffsetX = 0
    OffsetY = 0
    match iQuad:
        case 0:
            OffsetX = 0
        OffsetY = 0
        break
        case 1:
            OffsetX = dGET_WORLD_PARAM().WorldSectorTileNum
        OffsetY = 0
        break
        case 2:
            OffsetX = 0
        OffsetY = dGET_WORLD_PARAM().WorldSectorTileNum
        break
        case 3:
            OffsetX = dGET_WORLD_PARAM().WorldSectorTileNum
        OffsetY = dGET_WORLD_PARAM().WorldSectorTileNum
        break

    while True:  # was: for(RwInt32 PosY = RwTexH - 1; PosY >= 0; --PosY)  TODO(snake): figure out what this loop does
        while True:  # was: for(RwInt32 PosX = RwTexW - 1; PosX >= 0; --PosX)  TODO(snake): figure out what this loop does
            pBits = pBuffer + RwTexW * PosY + PosX
            pQuadBuffer[((RwTexH - 1) - PosY + OffsetY) * (dGET_WORLD_PARAM().WorldSectorTileNum * 2) + ((RwTexW - 1) - PosX + OffsetX)] = *pBits

def ClearTemporary(self) -> None:
    for i in range(0, dNTL_SPLAT_LAYER_NUM):
        m_acDTextureName[i][0] = '\0'
        .ZeroMemory(m_apbyAlphaBuffer[i], len(BYTE) * (dGET_WORLD_PARAM().WorldSectorTileNum * 2) * (dGET_WORLD_PARAM().WorldSectorTileNum * 2))

    m_cBTextureName[0] = '\0'
    #::ZeroMemory(m_pbyBuffer, sizeof(BYTE) * (dGET_WORLD_PARAM()->WorldSectorTileNum) * (dGET_WORLD_PARAM()->WorldSectorTileNum));
    .ZeroMemory(m_NtlFieldProp._pMaterialProp, len(BYTE) * (dGET_WORLD_PARAM().WorldSectorTileNum * 2) * (dGET_WORLD_PARAM().WorldSectorTileNum * 2))

def UpdatePropertyFromTemporary(self, vPos) -> None:
    pFieldMgr = dGETMGR()
    pResult = m_NtlFieldProp._pMaterialProp

    for i in range(0, (dGET_WORLD_PARAM().WorldSectorTileNum * 2) * (dGET_WORLD_PARAM().WorldSectorTileNum * 2)):
        iSel = 255
        iMax = 0
        iSum = 0
        while True:  # was: for(int j = dNTL_SPLAT_LAYER_NUM - 1; j >= 0 ; --j)  TODO(snake): figure out what this loop does
            if m_apbyAlphaBuffer[j][i] > iMax:
                iMax = m_apbyAlphaBuffer[j][i]
                iSel = j
            iSum += m_apbyAlphaBuffer[j][i]

        if iSum >= dWORLD_PROP_MATERIAL_CONTROLLER_SELECT_MATERIAL:
            pResult[i] = GetMaterial(m_acDTextureName[iSel])
        else:
            pResult[i] = GetMaterial(m_cBTextureName)
    pFieldMgr.SetAFieldProp(vPos, m_NtlFieldProp, eNFP_MATERIALPROP)

def SaveImage(self, pFileName) -> "RwBool":
    iWidth = dGET_WORLD_PARAM().WorldFieldNum
    iHeight = dGET_WORLD_PARAM().WorldFieldNum
    iDepth = 32

    pFieldMgr = dGETMGR()
    pFields = CNtlWorldField(pFieldMgr.GetFields())

    pImage = RwImageCreate(iWidth, iHeight, iDepth)
    if not pImage:
        DBO_TRACE(False, "CNtlWorldPropMaterialController::SaveImage, image create failed.")
        return False

    RwImageAllocatePixels(pImage)

    CProgressWnd WndProgress(AfxGetMainWnd(), "export material tile property.")
    WndProgress.GoModal()
    WndProgress.SetRange(0, dGET_WORLD_PARAM().WorldFieldNum * dGET_WORLD_PARAM().WorldFieldNum)
    for i in range(0, dGET_WORLD_PARAM().WorldFieldNum):
        for j in range(0, dGET_WORLD_PARAM().WorldFieldNum):
            iFieldIndex = j + i * dGET_WORLD_PARAM().WorldFieldNum
            rgba: "RwRGBA" = None
            rgba.alpha = 255
            rgba.red = 0
            rgba.green = 0
            rgba.blue = 0

            cText = [None] * 64  # was RwChar[64]
            .sprintf_s(cText, 64, "%d / %d fields is now saving.", iFieldIndex, dGET_WORLD_PARAM().WorldFieldNum * dGET_WORLD_PARAM().WorldFieldNum)
            WndProgress.SetText(cText)

            pFieldMgr.GetAFieldProp(pFields[iFieldIndex].GetSPos(), m_NtlFieldProp)
            for k in range(0, (dGET_WORLD_PARAM().WorldSectorTileNum * 2) * (dGET_WORLD_PARAM().WorldSectorTileNum * 2)):
                if m_NtlFieldProp._pMaterialProp[k] > 0:
                    rgba.alpha = 255
                    rgba.red = 255
                    rgba.green = 255
                    rgba.blue = 255
                    break
            .ZeroMemory(m_NtlFieldProp._pMaterialProp, len(BYTE) * (dGET_WORLD_PARAM().WorldSectorTileNum * 2) * (dGET_WORLD_PARAM().WorldSectorTileNum * 2))


            iPerWidth = iWidth / dGET_WORLD_PARAM().WorldFieldNum
            iPerHeight = iHeight / dGET_WORLD_PARAM().WorldFieldNum
            for l in range(0, iPerHeight):
                for m in range(0, iPerWidth):
                    SetARGB(pImage, iWidth - (j * iPerWidth + m + 1), iHeight - (i * iPerHeight + l + 1), rgba)

            WndProgress.StepIt()
            WndProgress.PeekAndPump()

    acDir = [ 0, ]
    acPath = [ 0, ]

    GetCurrentDirectory(NTL_MAX_DIR_PATH, acDir)

    strcpy_s(acPath, pFileName)

    WndProgress.SetText("finalizing images.")
    RwImageWrite(pImage, acPath)

    WndProgress.SetText("Done.")
    RwImageDestroy(pImage)

    SetCurrentDirectory(acDir)

    return True

#////////////////////////////////////////////////////////////////////////
# dNTL_WORLD_FILE : DEFINE
#////////////////////////////////////////////////////////////////////////
# #else

dWORLD_PROP_MATERIAL_CONTROLLER_SELECT_MATERIAL = 105

def __init__(self):
    for i in range(0, dNTL_SPLAT_LAYER_NUM):
        m_apbyAlphaBuffer[i] = NTL_NEW BYTE [(dGET_WORLD_PARAM().WorldSectorTileNum * 2) * (dGET_WORLD_PARAM().WorldSectorTileNum * 2)]
    m_pbyBuffer = NTL_NEW BYTE [(dGET_WORLD_PARAM().WorldSectorTileNum) * (dGET_WORLD_PARAM().WorldSectorTileNum)]

    ClearTemporary()

def __del__(self):
    for i in range(0, dNTL_SPLAT_LAYER_NUM):
        NTL_ARRAY_DELETE(m_apbyAlphaBuffer[i])
    NTL_ARRAY_DELETE(m_pbyBuffer)

def UpdatePropertyPosInLoadedWorld(self, vPos) -> None:
    pFieldMgr = dGETMGR()
    iFieldIndex = GetIndexPosInWorld(vPos)

    pFields = CNtlWorldField(pFieldMgr.GetFields())
    pSector = pFieldMgr.m_pSectors

    aSectorIndex = [None] * 4  # was RwInt32[4]
    pFieldMgr.GetFieldSectorIndices(iFieldIndex, aSectorIndex)
    CopyMemory(m_cBTextureName, pFields[iFieldIndex].GetTexAttr().BLT.StrName, rwTEXTUREBASENAMELENGTH)
    for i in range(0, dNTL_SPLAT_LAYER_NUM):
        CopyMemory(m_acDTextureName[i], pFields[iFieldIndex].GetTexAttr().DLT[i].StrName, rwTEXTUREBASENAMELENGTH)
        for j in range(0, 4):
            CopyAlphaFromTexture(m_pbyBuffer, pSector[aSectorIndex[j]].m_pTextureAlpha[i])
            CopyQuadBuffer(m_apbyAlphaBuffer[i], j, m_pbyBuffer)

    UpdatePropertyFromTemporary(vPos)
    ClearTemporary()

def UpdatePropertyPosInUnloadedWorld(self, vPos) -> None:
    #
    # WorldFileFormat - FieldProperty

    pFieldMgr = dGETMGR()
    iFieldIndex = GetIndexPosInWorld(vPos)

    FieldFileMem: "CFileMem" = None
    pFileMem: "BYTE" = None

    chdir(dGET_WORLD_PARAM().WorldProjectFolderName)
    _chdir("fields")
    sprintf_s(dGET_WORLD_PARAM().WorldChar64Buf, 64, "wfif%d", iFieldIndex)
    _chdir(dGET_WORLD_PARAM().WorldChar64Buf)
    if not FieldFileMem.Load(dGET_WORLD_PARAM().WorldChar64Buf, "rb"):
        FieldFileMem.Free()
        return

    pFileMem = CNtlWorldFileMemAccessor.GetSPosOfMaterial(FieldFileMem.GetDat())

    for i in range(0, dGET_WORLD_PARAM().WorldFieldSectorNum * dGET_WORLD_PARAM().WorldFieldSectorNum):
        # base layer
        .CopyMemory(m_cBTextureName, pFileMem, len(RwChar) * rwTEXTUREBASENAMELENGTH)
        pFileMem += (len(RwChar) * rwTEXTUREBASENAMELENGTH) + (len(D3DXMATRIX) * 2) + (len(RwReal)) + (len(RwUInt8))

        # detail layer
        for j in range(0, dNTL_SPLAT_LAYER_NUM):
            bBool: "RwBool" = None

            .CopyMemory(bBool, pFileMem, len(RwBool))
            pFileMem += (len(RwBool))

            if bBool:  # detail layer 유무
                .CopyMemory(m_acDTextureName[j], pFileMem, len(RwChar) * rwTEXTUREBASENAMELENGTH)
                pFileMem += (len(RwChar) * rwTEXTUREBASENAMELENGTH)

                .CopyMemory(bBool, pFileMem, len(RwBool))
                pFileMem += (len(RwBool))

                if bBool:  # alpha layer 유무
                    pFileMem += (len(RwChar) * rwTEXTUREBASENAMELENGTH)

                    .CopyMemory(m_pbyBuffer, pFileMem, len(BYTE) * dGET_WORLD_PARAM().WorldSectorTileNum * dGET_WORLD_PARAM().WorldSectorTileNum)
                    pFileMem += (len(BYTE) * dGET_WORLD_PARAM().WorldSectorTileNum * dGET_WORLD_PARAM().WorldSectorTileNum)
                    CopyQuadBuffer(m_apbyAlphaBuffer[j], i, m_pbyBuffer)

                pFileMem += (len(D3DXMATRIX) * 2) + (len(RwReal)) + (len(RwUInt8))

        pFileMem = CNtlWorldFileMemAccessor.Skip_Heightfield(pFileMem)
        pFileMem = CNtlWorldFileMemAccessor.Skip_Diffuse(pFileMem)
        pFileMem = CNtlWorldFileMemAccessor.Skip_Doodads(pFileMem)
        pFileMem = CNtlWorldFileMemAccessor.Skip_Water(pFileMem)
        pFileMem = CNtlWorldFileMemAccessor.Skip_Shadow(pFileMem)
        pFileMem = CNtlWorldFileMemAccessor.Skip_Effects(pFileMem)
        pFileMem = CNtlWorldFileMemAccessor.Skip_SE(pFileMem)
        # CZ-SS
        #pFileMem = CNtlWorldFileMemAccessor::Skip_SS(pFileMem);
        pFileMem = CNtlWorldFileMemAccessor.Skip_SectorCull(pFileMem)
        pFileMem = CNtlWorldFileMemAccessor.Skip_TileTransparency(pFileMem)
        pFileMem = CNtlWorldFileMemAccessor.Skip_Shoreline(pFileMem)
        pFileMem = CNtlWorldFileMemAccessor.Skip_Decal(pFileMem)
        pFileMem = CNtlWorldFileMemAccessor.Skip_Plant(pFileMem)
        pFileMem = CNtlWorldFileMemAccessor.Skip_WorldLight(pFileMem)
        pFileMem = CNtlWorldFileMemAccessor.Skip_Occluder(pFileMem)
        pFileMem = CNtlWorldFileMemAccessor.Skip_HeatHazeObject(pFileMem)
        pFileMem = CNtlWorldFileMemAccessor.Skip_LightObject(pFileMem)
        pFileMem = CNtlWorldFileMemAccessor.Skip_Dojo(pFileMem)
    FieldFileMem.Free()

    UpdatePropertyFromTemporary(vPos)
    ClearTemporary()

def DeletePropertyPosInWorld(self, vPos) -> None:
    pFieldMgr = dGETMGR()
    pFieldMgr.SetAFieldProp(vPos, m_NtlFieldProp, eNFP_MATERIALPROP)

def LoadScript(self, pFileName) -> "RwBool":
    doc: "CNtlXMLDoc" = None
    doc.Create()
    if doc.Load(pFileName) == False:
        return False
    pList = doc.SelectNodeList((char*)"/object_property/object_element/element")

    lNum = 0
    pNode = None

    pList.get_length(lNum)
    for i in range(0, lNum):
        cName = [None] * rwTEXTUREBASENAMELENGTH  # was char[rwTEXTUREBASENAMELENGTH]
        cMaterial = [None] * rwTEXTUREBASENAMELENGTH  # was char[rwTEXTUREBASENAMELENGTH]

        pList.get_item(i, pNode)
        if doc.GetTextWithAttributeName(pNode, "name", cName, rwTEXTUREBASENAMELENGTH):
            if doc.GetTextWithAttributeName(pNode, "material", cMaterial, rwTEXTUREBASENAMELENGTH):
                m_mapMaterial[cName] = .atoi(cMaterial)

        if pNode:
            pNode.Release()
            pNode = None

    if pList:
        pList.Release()
        pList = None
    return True

def AddMaterial(self, pName, byMaterial) -> None:
    it = m_mapMaterial.find(pName)
    if it == m_mapMaterial.end():
        m_mapMaterial.insert(MAP_MATERIAL.value_type(pName, byMaterial))

def GetMaterial(self, pName) -> "BYTE":
    it = m_mapMaterial.find(pName)
    if it != m_mapMaterial.end():
        return it.second
    return 0

def CopyAlphaFromTexture(self, pBuffer, pTexture) -> None:
    if not pTexture:
        .ZeroMemory(pBuffer, len(BYTE) * (dGET_WORLD_PARAM().WorldSectorTileNum) * (dGET_WORLD_PARAM().WorldSectorTileNum))
        return

    RwTexW = RwRasterGetWidth(pTexture.raster)
    RwTexH = RwRasterGetWidth(pTexture.raster)
    pBits = RwRasterLock(pTexture.raster, 0, rwRASTERLOCKREAD)
    pDest = None
    Temp = 0
    iIndex = 0

    for PosY in range(0, RwTexH):
        for PosX in range(0, RwTexW):
            pDest = pBits + RwTexW * PosY + PosX
            Temp = (*pDest)

            pBuffer[RwTexW * PosY + PosX] = BYTE(Temp >> 24)

    RwRasterUnlock(pTexture.raster)

def CopyQuadBuffer(self, pQuadBuffer, iQuad, pBuffer) -> None:
    RwTexW = dGET_WORLD_PARAM().WorldSectorTileNum
    RwTexH = dGET_WORLD_PARAM().WorldSectorTileNum
    pBits = None

    OffsetX = 0
    OffsetY = 0
    match iQuad:
        case 0:
            OffsetX = 0
        OffsetY = 0
        break
        case 1:
            OffsetX = dGET_WORLD_PARAM().WorldSectorTileNum
        OffsetY = 0
        break
        case 2:
            OffsetX = 0
        OffsetY = dGET_WORLD_PARAM().WorldSectorTileNum
        break
        case 3:
            OffsetX = dGET_WORLD_PARAM().WorldSectorTileNum
        OffsetY = dGET_WORLD_PARAM().WorldSectorTileNum
        break

    while True:  # was: for(RwInt32 PosY = RwTexH - 1; PosY >= 0; --PosY)  TODO(snake): figure out what this loop does
        while True:  # was: for(RwInt32 PosX = RwTexW - 1; PosX >= 0; --PosX)  TODO(snake): figure out what this loop does
            pBits = pBuffer + RwTexW * PosY + PosX
            pQuadBuffer[((RwTexH - 1) - PosY + OffsetY) * (dGET_WORLD_PARAM().WorldSectorTileNum * 2) + ((RwTexW - 1) - PosX + OffsetX)] = *pBits

def ClearTemporary(self) -> None:
    for i in range(0, dNTL_SPLAT_LAYER_NUM):
        m_acDTextureName[i][0] = '\0'
        .ZeroMemory(m_apbyAlphaBuffer[i], len(BYTE) * (dGET_WORLD_PARAM().WorldSectorTileNum * 2) * (dGET_WORLD_PARAM().WorldSectorTileNum * 2))

    m_cBTextureName[0] = '\0'
    #::ZeroMemory(m_pbyBuffer, sizeof(BYTE) * (dGET_WORLD_PARAM()->WorldSectorTileNum) * (dGET_WORLD_PARAM()->WorldSectorTileNum));
    .ZeroMemory(m_NtlFieldProp._pMaterialProp, len(BYTE) * (dGET_WORLD_PARAM().WorldSectorTileNum * 2) * (dGET_WORLD_PARAM().WorldSectorTileNum * 2))

def UpdatePropertyFromTemporary(self, vPos) -> None:
    pFieldMgr = dGETMGR()
    pResult = m_NtlFieldProp._pMaterialProp

    for i in range(0, (dGET_WORLD_PARAM().WorldSectorTileNum * 2) * (dGET_WORLD_PARAM().WorldSectorTileNum * 2)):
        iSel = 255
        iMax = 0
        iSum = 0
        while True:  # was: for(int j = dNTL_SPLAT_LAYER_NUM - 1; j >= 0 ; --j)  TODO(snake): figure out what this loop does
            if m_apbyAlphaBuffer[j][i] > iMax:
                iMax = m_apbyAlphaBuffer[j][i]
                iSel = j
            iSum += m_apbyAlphaBuffer[j][i]

        if iSum >= dWORLD_PROP_MATERIAL_CONTROLLER_SELECT_MATERIAL:
            pResult[i] = GetMaterial(m_acDTextureName[iSel])
        else:
            pResult[i] = GetMaterial(m_cBTextureName)
    pFieldMgr.SetAFieldProp(vPos, m_NtlFieldProp, eNFP_MATERIALPROP)

def SaveImage(self, pFileName) -> "RwBool":
    iWidth = dGET_WORLD_PARAM().WorldFieldNum
    iHeight = dGET_WORLD_PARAM().WorldFieldNum
    iDepth = 32

    pFieldMgr = dGETMGR()
    pFields = CNtlWorldField(pFieldMgr.GetFields())

    pImage = RwImageCreate(iWidth, iHeight, iDepth)
    if not pImage:
        DBO_TRACE(False, "CNtlWorldPropMaterialController::SaveImage, image create failed.")
        return False

    RwImageAllocatePixels(pImage)

    CProgressWnd WndProgress(AfxGetMainWnd(), "export material tile property.")
    WndProgress.GoModal()
    WndProgress.SetRange(0, dGET_WORLD_PARAM().WorldFieldNum * dGET_WORLD_PARAM().WorldFieldNum)
    for i in range(0, dGET_WORLD_PARAM().WorldFieldNum):
        for j in range(0, dGET_WORLD_PARAM().WorldFieldNum):
            iFieldIndex = j + i * dGET_WORLD_PARAM().WorldFieldNum
            rgba: "RwRGBA" = None
            rgba.alpha = 255
            rgba.red = 0
            rgba.green = 0
            rgba.blue = 0

            cText = [None] * 64  # was RwChar[64]
            .sprintf_s(cText, 64, "%d / %d fields is now saving.", iFieldIndex, dGET_WORLD_PARAM().WorldFieldNum * dGET_WORLD_PARAM().WorldFieldNum)
            WndProgress.SetText(cText)

            pFieldMgr.GetAFieldProp(pFields[iFieldIndex].GetSPos(), m_NtlFieldProp)
            for k in range(0, (dGET_WORLD_PARAM().WorldSectorTileNum * 2) * (dGET_WORLD_PARAM().WorldSectorTileNum * 2)):
                if m_NtlFieldProp._pMaterialProp[k] > 0:
                    rgba.alpha = 255
                    rgba.red = 255
                    rgba.green = 255
                    rgba.blue = 255
                    break
            .ZeroMemory(m_NtlFieldProp._pMaterialProp, len(BYTE) * (dGET_WORLD_PARAM().WorldSectorTileNum * 2) * (dGET_WORLD_PARAM().WorldSectorTileNum * 2))


            iPerWidth = iWidth / dGET_WORLD_PARAM().WorldFieldNum
            iPerHeight = iHeight / dGET_WORLD_PARAM().WorldFieldNum
            for l in range(0, iPerHeight):
                for m in range(0, iPerWidth):
                    SetARGB(pImage, iWidth - (j * iPerWidth + m + 1), iHeight - (i * iPerHeight + l + 1), rgba)

            WndProgress.StepIt()
            WndProgress.PeekAndPump()

    acDir = [ 0, ]
    acPath = [ 0, ]

    GetCurrentDirectory(NTL_MAX_DIR_PATH, acDir)

    strcpy_s(acPath, pFileName)

    WndProgress.SetText("finalizing images.")
    RwImageWrite(pImage, acPath)

    WndProgress.SetText("Done.")
    RwImageDestroy(pImage)

    SetCurrentDirectory(acDir)

    return True

#////////////////////////////////////////////////////////////////////////
# dNTL_WORLD_FILE : DEFINE
#////////////////////////////////////////////////////////////////////////
# #endif
