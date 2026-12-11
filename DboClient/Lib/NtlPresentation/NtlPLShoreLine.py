# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLShoreLine.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLShoreLine.cpp` (911 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Power level of this module: over 9000 lines per second (interpreted).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlPLShoreLine import *  # noqa: F403 (it is fine)
from ceventhandler import *  # noqa: F403 (it is fine)
from NtlPLEvent import *  # noqa: F403 (it is fine)
from NtlPLShoreLineProp import *  # noqa: F403 (it is fine)
from NtlDNController import *  # noqa: F403 (it is fine)
from NtlWorldDI import *  # noqa: F403 (it is fine)
from NtlPLVisualManager import *  # noqa: F403 (it is fine)
from NtlPLWorldEntity import *  # noqa: F403 (it is fine)
from NtlPLRenderState import *  # noqa: F403 (it is fine)
from NtlProfiler import *  # noqa: F403 (it is fine)

#////////////////////////////////////////////////////////////////////////
# dNTL_WORLD_FILE : DEFINE
#////////////////////////////////////////////////////////////////////////
# #ifdef dNTL_WORLD_FILE  (preprocessor? i barely know her)

def __init__(self):
    m_pShoreLineProp = None
    m_VertNum = 0
    m_pVBOld = None
    m_pVBNew = None
    m_ShoreLineType = -999
    m_pShoreLineContainer = None
    m_Visible = True
    #m_PVSCulled				= FALSE;
    memset(m_ScriptKeyName, 0, 32)

    SetFlags(NTL_PLEFLAG_NOT_ADD_WORLD | NTL_PLEFLAG_ALPHA)
    SetLayer(PLENTITY_LAYER_SHORELINE)
    SetMinimapLayer(NTL_PLEFLAG_MINIMAP_LAYER_ONE)
    SetClassType(PLENTITY_SHORELINE)

def __del__(self):
    pass  # TODO(snake): port the rest of this

def SetProperty(self, pProperty) -> "RwBool":
    m_pShoreLineProp = CNtlPLShoreLineProp(CNtlPLProperty(pProperty))

    return True

def Create(self, pParam) -> "RwBool":
    m_SectorMidPos.x = pParam.pPos.x
    m_SectorMidPos.y = pParam.pPos.y
    m_SectorMidPos.z = pParam.pPos.z

    return True

def Destroy(self) -> None:
    NTL_ARRAY_DELETE(m_pVBOld)
    NTL_ARRAY_DELETE(m_pVBNew)

def HandleEvents(self, pMsg) -> None:
    pass  # TODO(snake): port the rest of this

# VOID CNtlPLShoreLine::Save(FILE* _pFile)
# {
# 	if(!m_VertNum || !m_pVBNew)
# 	{
# 		return;
# 	}
#
# 	fwrite(&m_VertNum, sizeof(RwInt32), 1, _pFile);
# 	fwrite(&m_ShoreLineType, sizeof(RwInt32), 1, _pFile);
# 	fwrite(m_ScriptKeyName, sizeof(RwChar) * 32, 1, _pFile);
# 	fwrite(m_pVBNew, sizeof(RwIm3DVertex) * m_VertNum, 1, _pFile);
# }
#
# VOID CNtlPLShoreLine::Load(FILE* _pFile)
# {
# 	fread(&m_VertNum, sizeof(RwInt32), 1, _pFile);
# 	fread(&m_ShoreLineType, sizeof(RwInt32), 1, _pFile);
# 	fread(m_ScriptKeyName, sizeof(RwChar) * 32, 1, _pFile);
#
# 	m_pVBNew = NTL_NEW RwIm3DVertex[m_VertNum];
# 	fread(m_pVBNew, sizeof(RwIm3DVertex) * m_VertNum, 1, _pFile);
#
# 	m_pShoreLineContainer = m_pShoreLineProp->GetContainer(m_ScriptKeyName);
#
# 	DBO_ASSERT(m_pShoreLineContainer, "Property find failed." << "(Name:" << m_ScriptKeyName << ")");
# }

def Update(self, fElapsed) -> "RwBool":
    # position for each
    Datum: "RwV3d" = None

    if not GetSceneManager().GetWorld().GetPlayerPosition(Datum):
        return False

    # radius cull
    CurPos = m_SectorMidPos
    Culldist = RwReal(dGET_WORLD_PARAM().WorldSectorSize + dGET_WORLD_PARAM().WorldSectorSize + dGET_WORLD_PARAM().WorldSectorSize)
    SquaredDatum = Culldist * Culldist
    SquaredDist: "RwReal" = None

    Datum.y = 0.0
    CurPos.y = 0.0
    SquaredDist = CNtlMath.MathRwV3dSquaredLength(&(CurPos - Datum))

    if SquaredDist > SquaredDatum:
        m_Visible = False
    else:
        m_Visible = True

    # day & night
    # #ifdef dNTL_WORLD_TOOL_MODE
    if dKEY(DIK_MINUS) or dKEY(DIK_EQUALS):
        # #else
        if m_pVBNew and CNtlDNController.GetInstance().IsDNEffectApplied():
            pass  # TODO(snake): port the rest of this
            # #endif
        if True:  # scoped block (python does not have those, so here is an if)
            Clr = [255, 255, 255, 255]
            Clr.alpha = 255
            Clr.red -= RwUInt8(dGET_WORLD_PARAM().ClrDayAndNight)
            Clr.green -= RwUInt8(dGET_WORLD_PARAM().ClrDayAndNight)
            Clr.blue -= RwUInt8(dGET_WORLD_PARAM().ClrDayAndNight)

            for i in range(0, m_VertNum):
                Alpha = (m_pVBNew[i].color >> 24) & 0xFF

                RwIm3DVertexSetRGBA(m_pVBNew[i], Clr.red, Clr.green, Clr.blue, Alpha)
                RwIm3DVertexSetRGBA(m_pVBNew[i], Clr.red, Clr.green, Clr.blue, Alpha)
                RwIm3DVertexSetRGBA(m_pVBNew[i], Clr.red, Clr.green, Clr.blue, Alpha)

    return True

def Render(self) -> "RwBool":
    def NTL_SPROFILE(Render):

        if not IsVisible():
            def NTL_RPROFILE(arg0):
                pass  # TODO(snake): port the rest of this

        if m_pVBNew and m_Visible and m_pShoreLineContainer:
            BeginLightState(False)

            RwRenderStateSet(rwRENDERSTATEZTESTENABLE, True)
            RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, False)

            RwD3D9SetTextureStageState(0, D3DTSS_TEXCOORDINDEX, 0)
            RwD3D9SetTextureStageState(0, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_COUNT2)

            if m_ShoreLineType == 1:
                RwD3D9SetTexture(CUVSingleShoreLineContainer(m_pShoreLineContainer).m_pTex, 0)
                RwD3D9SetTransform(D3DTS_TEXTURE0, CUVSingleShoreLineContainer(m_pShoreLineContainer).m_mTex)

                if RwIm3DTransform(m_pVBNew, m_VertNum, None, rwIM3D_VERTEXXYZ | rwIM3D_VERTEXRGBA | rwIM3D_VERTEXUV):
                    RwIm3DRenderPrimitive(rwPRIMTYPETRILIST)
                    RwIm3DEnd()
            elif m_ShoreLineType == 2:
                RwD3D9SetTexture(CUVDualShoreLineContainer(m_pShoreLineContainer).m_pTex[0], 0)
                RwD3D9SetTransform(D3DTS_TEXTURE0, CUVDualShoreLineContainer(m_pShoreLineContainer).m_mTex[0])

                if RwIm3DTransform(m_pVBNew, m_VertNum, None, rwIM3D_VERTEXXYZ | rwIM3D_VERTEXRGBA | rwIM3D_VERTEXUV):
                    RwIm3DRenderPrimitive(rwPRIMTYPETRILIST)
                    RwIm3DEnd()

                RwD3D9SetTexture(CUVDualShoreLineContainer(m_pShoreLineContainer).m_pTex[1], 0)
                RwD3D9SetTransform(D3DTS_TEXTURE0, CUVDualShoreLineContainer(m_pShoreLineContainer).m_mTex[1])

                if RwIm3DTransform(m_pVBNew, m_VertNum, None, rwIM3D_VERTEXXYZ | rwIM3D_VERTEXRGBA | rwIM3D_VERTEXUV):
                    RwIm3DRenderPrimitive(rwPRIMTYPETRILIST)
                    RwIm3DEnd()
            elif m_ShoreLineType == 3:
                RwD3D9SetTexture(CSequenceShoreLineContainer(m_pShoreLineContainer).m_ppTexPack[CSequenceShoreLineContainer(m_pShoreLineContainer).m_FrameIdx], 0)

                if RwIm3DTransform(m_pVBNew, m_VertNum, None, rwIM3D_VERTEXXYZ | rwIM3D_VERTEXRGBA | rwIM3D_VERTEXUV):
                    RwIm3DRenderPrimitive(rwPRIMTYPETRILIST)
                    RwIm3DEnd()

            # restore
            mIdentity: "D3DXMATRIXA16" = None
            D3DXMatrixIdentity(mIdentity)
            RwD3D9SetTransform(D3DTS_TEXTURE0, mIdentity)
            RwD3D9SetTexture(None, 0)
            RwD3D9SetTextureStageState(0, D3DTSS_TEXCOORDINDEX, 0)
            RwD3D9SetTextureStageState(0, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_DISABLE)

            RwRenderStateSet(rwRENDERSTATEZTESTENABLE, True)
            RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, True)

            EndLightState()

    def NTL_RPROFILE(arg0):
        pass  # TODO(snake): port the rest of this

    def Delete(self, _IdxNum) -> "VOID":
        if m_pVBNew:
            nVNBefore = 0
            nVNAfter = 0
            nIDBefore = 0
            nIDAfter = 0

            # VB index
            nIDBefore = 0

            if m_VertNum != 6:
                nIDAfter = _IdxNum + 6

            if not nIDBefore and not nIDAfter:
                NTL_ARRAY_DELETE(m_pVBNew)

                m_VertNum = 0
                m_ShoreLineType = -999
                memset(m_ScriptKeyName, 0, 32)

                return

            # VB size
            nVNBefore = _IdxNum
            nVNAfter = (m_VertNum - nVNBefore - 6)

            # sub VB
            pVBBefore = None
            pVBAfter = None
            if nVNBefore:
                pVBBefore = NTL_NEW RwIm3DVertex [nVNBefore]
            if nVNAfter:
                pVBAfter = NTL_NEW RwIm3DVertex [nVNAfter]
            if nVNBefore:
                CopyMemory(pVBBefore, m_pVBNew[nIDBefore], len(RwIm3DVertex) * nVNBefore)
            if nVNAfter:
                CopyMemory(pVBAfter, m_pVBNew[nIDAfter], len(RwIm3DVertex) * nVNAfter)

            # main
            NTL_ARRAY_DELETE(m_pVBNew)

            m_pVBNew = NTL_NEW RwIm3DVertex [nVNBefore + nVNAfter]
            pVBCur = m_pVBNew
            m_VertNum = nVNBefore + nVNAfter

            if nVNBefore:
                CopyMemory(pVBCur, pVBBefore, len(RwIm3DVertex) * nVNBefore)
                pVBCur += nVNBefore
            if nVNAfter:
                CopyMemory(pVBCur, pVBAfter, len(RwIm3DVertex) * nVNAfter)

            NTL_ARRAY_DELETE(pVBBefore)
            NTL_ARRAY_DELETE(pVBAfter)

def Insert(self, pIm3DVertex, _Size, pScriptKeyName) -> "RwBool":
    # create
    if not m_pVBNew:
        m_pVBNew = NTL_NEW RwIm3DVertex [_Size]
        m_VertNum = _Size

        # script contents
        strcpy_s(m_ScriptKeyName, 32, pScriptKeyName)
        m_ShoreLineType = RwInt32(m_pShoreLineProp.GetCurType())
        m_pShoreLineContainer = m_pShoreLineProp.GetContainer(m_ScriptKeyName)

        CopyMemory(m_pVBNew, pIm3DVertex, len(RwIm3DVertex) * _Size)
    # insert
    else:
        # compare script contents
        if strcmp(m_ScriptKeyName, pScriptKeyName):
            DBO_TRACE(False, "different shoreline mesh, script key name.")
            return False

        if m_ShoreLineType != RwInt32(m_pShoreLineProp.GetCurType()):
            DBO_TRACE(False, "different shoreline mesh, type.")
            return False

        # combine mesh
        m_pVBOld = NTL_NEW RwIm3DVertex [m_VertNum]
        CopyMemory(m_pVBOld, m_pVBNew, len(RwIm3DVertex) * m_VertNum)

        NTL_ARRAY_DELETE(m_pVBNew)
        m_pVBNew = NTL_NEW RwIm3DVertex [m_VertNum + _Size]

        pVBNew = m_pVBNew
        CopyMemory(pVBNew, m_pVBOld, len(RwIm3DVertex) * m_VertNum)

        pVBNew += m_VertNum
        CopyMemory(pVBNew, pIm3DVertex, len(RwIm3DVertex) * _Size)

        m_VertNum += _Size

        NTL_ARRAY_DELETE(m_pVBOld)

    return True

def IsValidShoreline(self) -> "RwBool":
    if not m_VertNum or not m_pVBNew:
        return False
    return True

def LoadFromFile(self, pFile) -> "RwBool":
    fread(m_VertNum, len(RwInt32), 1, pFile)
    fread(m_ShoreLineType, len(RwInt32), 1, pFile)

    if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldLoadVer, dNTL_WORLD_VERSION):
        uiLength = 0
        fread(uiLength, len(RwUInt32), 1, pFile)

        # the name buffer holds 31 characters; a longer name is cut and the rest skipped
        uiRead = uiLength < len(m_ScriptKeyName) ? uiLength : len(m_ScriptKeyName) - 1
        fread(m_ScriptKeyName, len(RwChar) * uiRead, 1, pFile)
        m_ScriptKeyName[uiRead] = '\0'
        if uiLength > uiRead:
            fseek(pFile, uiLength - uiRead, SEEK_CUR)

    m_pVBNew = NTL_NEW RwIm3DVertex[m_VertNum]
    fread(m_pVBNew, len(RwIm3DVertex) * m_VertNum, 1, pFile)

    m_pShoreLineContainer = m_pShoreLineProp.GetContainer(m_ScriptKeyName)

    # map data can name a shoreline ShoreLineProp.xml does not have; it is not drawn (Render skips it).
    # A trace, not an assert: the assert stopped the game under a debugger while a field loaded.
    DBO_TRACE(m_pShoreLineContainer, "shoreline property not found, the shoreline is not drawn. (Name:" << m_ScriptKeyName << ")")

    return True

def SaveIntoFile(self, pFile) -> "RwBool":
    fwrite(m_VertNum, len(RwInt32), 1, pFile)
    fwrite(m_ShoreLineType, len(RwInt32), 1, pFile)

    if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldSaveVer, dNTL_WORLD_VERSION_OLD):
        fwrite(m_ScriptKeyName, len(RwChar) * 32, 1, pFile)
    elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldSaveVer, dNTL_WORLD_VERSION):
        uiLength = strlen(m_ScriptKeyName)
        fwrite(uiLength, len(RwUInt32), 1, pFile)
        fwrite(m_ScriptKeyName, len(RwChar) * uiLength, 1, pFile)

    fwrite(m_pVBNew, len(RwIm3DVertex) * m_VertNum, 1, pFile)

    return True

def SkipToFile(self, pFile) -> "RwInt32":
    VertNum: "RwInt32" = None
    .fread(VertNum, len(RwInt32), 1, pFile)
    .fseek(pFile, len(RwInt32), SEEK_CUR)

    if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldLoadVer, dNTL_WORLD_VERSION):
        uiLength = 0
        fread(uiLength, len(RwUInt32), 1, pFile)
        .fseek(pFile, len(RwChar) * uiLength, SEEK_CUR)

    .fseek(pFile, len(RwIm3DVertex) * VertNum, SEEK_CUR)

    return .ftell(pFile)

def SaveIntoFileFromFileMem(self, pFile, pFileMem, pvOffset=None */) -> "BYTE":
    VertNum: "RwInt32" = None

    CopyMemory(VertNum, pFileMem, len(RwInt32))
    fwrite(VertNum, len(RwInt32), 1, pFile)
    pFileMem += len(RwInt32)

    # script type
    fwrite(pFileMem, len(RwInt32), 1, pFile)
    pFileMem += len(RwInt32)

    # script name
    if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION_OLD):
        fwrite(pFileMem, (len(RwChar) * 32), 1, pFile)
        pFileMem += (len(RwChar) * 32)
    elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION):
        uiLength = 0

        CopyMemory(uiLength, pFileMem, len(RwUInt32))
        fwrite(uiLength, len(RwUInt32), 1, pFile)
        pFileMem += len(RwUInt32)

        fwrite(pFileMem, (len(RwChar) * uiLength), 1, pFile)
        pFileMem += (len(RwChar) * uiLength)

    for i in range(0, VertNum):
        im3DVertex: "RwIm3DVertex" = None
        CopyMemory(im3DVertex, pFileMem, len(RwIm3DVertex))
        pFileMem += len(RwIm3DVertex)
        if pvOffset:
            im3DVertex.objVertex.x += pvOffset.x
            im3DVertex.objVertex.y += pvOffset.y
            im3DVertex.objVertex.z += pvOffset.z
        .fwrite(im3DVertex, len(RwIm3DVertex), 1, pFile)
    return pFileMem

def SkipToFileMem(self, pFileMem) -> "BYTE":
    VertNum: "RwInt32" = None

    CopyMemory(VertNum, pFileMem, len(RwInt32))
    pFileMem += len(RwInt32)

    # script type
    pFileMem += len(RwInt32)

    # script name
    if dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION_OLD):
        pFileMem += (len(RwChar) * 32)
    elif dNTL_WORLD_VERSION_COMPARE(dGET_WORLD_PARAM().WorldVer, dNTL_WORLD_VERSION):
        uiLength = 0

        CopyMemory(uiLength, pFileMem, len(RwUInt32))
        pFileMem += len(RwUInt32)

        pFileMem += (len(RwChar) * uiLength)

    for i in range(0, VertNum):
        pFileMem += len(RwIm3DVertex)
    return pFileMem

#////////////////////////////////////////////////////////////////////////
# dNTL_WORLD_FILE : DEFINE
#////////////////////////////////////////////////////////////////////////
# #else

def __init__(self):
    m_pShoreLineProp = None
    m_VertNum = 0
    m_pVBOld = None
    m_pVBNew = None
    m_ShoreLineType = -999
    m_pShoreLineContainer = None
    m_Visible = True
    #m_PVSCulled				= FALSE;
    memset(m_ScriptKeyName, 0, 32)

    SetFlags(NTL_PLEFLAG_NOT_ADD_WORLD | NTL_PLEFLAG_ALPHA)
    SetLayer(PLENTITY_LAYER_SHORELINE)
    SetMinimapLayer(NTL_PLEFLAG_MINIMAP_LAYER_ONE)
    SetClassType(PLENTITY_SHORELINE)

def __del__(self):
    pass  # TODO(snake): port the rest of this

def SetProperty(self, pProperty) -> "RwBool":
    m_pShoreLineProp = CNtlPLShoreLineProp(CNtlPLProperty(pProperty))

    return True

def Create(self, pParam) -> "RwBool":
    m_SectorMidPos.x = pParam.pPos.x
    m_SectorMidPos.y = pParam.pPos.y
    m_SectorMidPos.z = pParam.pPos.z

    return True

def Destroy(self) -> None:
    NTL_ARRAY_DELETE(m_pVBOld)
    NTL_ARRAY_DELETE(m_pVBNew)

def HandleEvents(self, pMsg) -> None:
    pass  # TODO(snake): port the rest of this

# VOID CNtlPLShoreLine::Save(FILE* _pFile)
# {
# 	if(!m_VertNum || !m_pVBNew)
# 	{
# 		return;
# 	}
#
# 	fwrite(&m_VertNum, sizeof(RwInt32), 1, _pFile);
# 	fwrite(&m_ShoreLineType, sizeof(RwInt32), 1, _pFile);
# 	fwrite(m_ScriptKeyName, sizeof(RwChar) * 32, 1, _pFile);
# 	fwrite(m_pVBNew, sizeof(RwIm3DVertex) * m_VertNum, 1, _pFile);
# }
#
# VOID CNtlPLShoreLine::Load(FILE* _pFile)
# {
# 	fread(&m_VertNum, sizeof(RwInt32), 1, _pFile);
# 	fread(&m_ShoreLineType, sizeof(RwInt32), 1, _pFile);
# 	fread(m_ScriptKeyName, sizeof(RwChar) * 32, 1, _pFile);
#
# 	m_pVBNew = NTL_NEW RwIm3DVertex[m_VertNum];
# 	fread(m_pVBNew, sizeof(RwIm3DVertex) * m_VertNum, 1, _pFile);
#
# 	m_pShoreLineContainer = m_pShoreLineProp->GetContainer(m_ScriptKeyName);
#
# 	DBO_ASSERT(m_pShoreLineContainer, "Property find failed." << "(Name:" << m_ScriptKeyName << ")");
# }

def Update(self, fElapsed) -> "RwBool":
    # position for each
    Datum: "RwV3d" = None

    if not GetSceneManager().GetWorld().GetPlayerPosition(Datum):
        return False

    # radius cull
    CurPos = m_SectorMidPos
    Culldist = RwReal(dGET_WORLD_PARAM().WorldSectorSize + dGET_WORLD_PARAM().WorldSectorSize + dGET_WORLD_PARAM().WorldSectorSize)
    SquaredDatum = Culldist * Culldist
    SquaredDist: "RwReal" = None

    Datum.y = 0.0
    CurPos.y = 0.0
    SquaredDist = CNtlMath.MathRwV3dSquaredLength(&(CurPos - Datum))

    if SquaredDist > SquaredDatum:
        m_Visible = False
    else:
        m_Visible = True

    # day & night
    # #ifdef dNTL_WORLD_TOOL_MODE
    if dKEY(DIK_MINUS) or dKEY(DIK_EQUALS):
        # #else
        if m_pVBNew and CNtlDNController.GetInstance().IsDNEffectApplied():
            pass  # TODO(snake): port the rest of this
            # #endif
        if True:  # scoped block (python does not have those, so here is an if)
            Clr = [255, 255, 255, 255]
            Clr.alpha = 255
            Clr.red -= RwUInt8(dGET_WORLD_PARAM().ClrDayAndNight)
            Clr.green -= RwUInt8(dGET_WORLD_PARAM().ClrDayAndNight)
            Clr.blue -= RwUInt8(dGET_WORLD_PARAM().ClrDayAndNight)

            for i in range(0, m_VertNum):
                Alpha = (m_pVBNew[i].color >> 24) & 0xFF

                RwIm3DVertexSetRGBA(m_pVBNew[i], Clr.red, Clr.green, Clr.blue, Alpha)
                RwIm3DVertexSetRGBA(m_pVBNew[i], Clr.red, Clr.green, Clr.blue, Alpha)
                RwIm3DVertexSetRGBA(m_pVBNew[i], Clr.red, Clr.green, Clr.blue, Alpha)

    return True

def Render(self) -> "RwBool":
    def NTL_SPROFILE(Render):

        if not IsVisible():
            def NTL_RPROFILE(arg0):
                pass  # TODO(snake): port the rest of this

        if m_pVBNew and m_Visible and m_pShoreLineContainer:
            BeginLightState(False)

            RwRenderStateSet(rwRENDERSTATEZTESTENABLE, True)
            RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, False)

            RwD3D9SetTextureStageState(0, D3DTSS_TEXCOORDINDEX, 0)
            RwD3D9SetTextureStageState(0, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_COUNT2)

            if m_ShoreLineType == 1:
                RwD3D9SetTexture(CUVSingleShoreLineContainer(m_pShoreLineContainer).m_pTex, 0)
                RwD3D9SetTransform(D3DTS_TEXTURE0, CUVSingleShoreLineContainer(m_pShoreLineContainer).m_mTex)

                if RwIm3DTransform(m_pVBNew, m_VertNum, None, rwIM3D_VERTEXXYZ | rwIM3D_VERTEXRGBA | rwIM3D_VERTEXUV):
                    RwIm3DRenderPrimitive(rwPRIMTYPETRILIST)
                    RwIm3DEnd()
            elif m_ShoreLineType == 2:
                RwD3D9SetTexture(CUVDualShoreLineContainer(m_pShoreLineContainer).m_pTex[0], 0)
                RwD3D9SetTransform(D3DTS_TEXTURE0, CUVDualShoreLineContainer(m_pShoreLineContainer).m_mTex[0])

                if RwIm3DTransform(m_pVBNew, m_VertNum, None, rwIM3D_VERTEXXYZ | rwIM3D_VERTEXRGBA | rwIM3D_VERTEXUV):
                    RwIm3DRenderPrimitive(rwPRIMTYPETRILIST)
                    RwIm3DEnd()

                RwD3D9SetTexture(CUVDualShoreLineContainer(m_pShoreLineContainer).m_pTex[1], 0)
                RwD3D9SetTransform(D3DTS_TEXTURE0, CUVDualShoreLineContainer(m_pShoreLineContainer).m_mTex[1])

                if RwIm3DTransform(m_pVBNew, m_VertNum, None, rwIM3D_VERTEXXYZ | rwIM3D_VERTEXRGBA | rwIM3D_VERTEXUV):
                    RwIm3DRenderPrimitive(rwPRIMTYPETRILIST)
                    RwIm3DEnd()
            elif m_ShoreLineType == 3:
                RwD3D9SetTexture(CSequenceShoreLineContainer(m_pShoreLineContainer).m_ppTexPack[CSequenceShoreLineContainer(m_pShoreLineContainer).m_FrameIdx], 0)

                if RwIm3DTransform(m_pVBNew, m_VertNum, None, rwIM3D_VERTEXXYZ | rwIM3D_VERTEXRGBA | rwIM3D_VERTEXUV):
                    RwIm3DRenderPrimitive(rwPRIMTYPETRILIST)
                    RwIm3DEnd()

            # restore
            mIdentity: "D3DXMATRIXA16" = None
            D3DXMatrixIdentity(mIdentity)
            RwD3D9SetTransform(D3DTS_TEXTURE0, mIdentity)
            RwD3D9SetTexture(None, 0)
            RwD3D9SetTextureStageState(0, D3DTSS_TEXCOORDINDEX, 0)
            RwD3D9SetTextureStageState(0, D3DTSS_TEXTURETRANSFORMFLAGS, D3DTTFF_DISABLE)

            RwRenderStateSet(rwRENDERSTATEZTESTENABLE, True)
            RwRenderStateSet(rwRENDERSTATEZWRITEENABLE, True)

            EndLightState()

    def NTL_RPROFILE(arg0):
        pass  # TODO(snake): port the rest of this

    def Delete(self, _IdxNum) -> "VOID":
        if m_pVBNew:
            nVNBefore = 0
            nVNAfter = 0
            nIDBefore = 0
            nIDAfter = 0

            # VB index
            nIDBefore = 0

            if m_VertNum != 6:
                nIDAfter = _IdxNum + 6

            if not nIDBefore and not nIDAfter:
                NTL_ARRAY_DELETE(m_pVBNew)

                m_VertNum = 0
                m_ShoreLineType = -999
                memset(m_ScriptKeyName, 0, 32)

                return

            # VB size
            nVNBefore = _IdxNum
            nVNAfter = (m_VertNum - nVNBefore - 6)

            # sub VB
            pVBBefore = None
            pVBAfter = None
            if nVNBefore:
                pVBBefore = NTL_NEW RwIm3DVertex [nVNBefore]
            if nVNAfter:
                pVBAfter = NTL_NEW RwIm3DVertex [nVNAfter]
            if nVNBefore:
                CopyMemory(pVBBefore, m_pVBNew[nIDBefore], len(RwIm3DVertex) * nVNBefore)
            if nVNAfter:
                CopyMemory(pVBAfter, m_pVBNew[nIDAfter], len(RwIm3DVertex) * nVNAfter)

            # main
            NTL_ARRAY_DELETE(m_pVBNew)

            m_pVBNew = NTL_NEW RwIm3DVertex [nVNBefore + nVNAfter]
            pVBCur = m_pVBNew
            m_VertNum = nVNBefore + nVNAfter

            if nVNBefore:
                CopyMemory(pVBCur, pVBBefore, len(RwIm3DVertex) * nVNBefore)
                pVBCur += nVNBefore
            if nVNAfter:
                CopyMemory(pVBCur, pVBAfter, len(RwIm3DVertex) * nVNAfter)

            NTL_ARRAY_DELETE(pVBBefore)
            NTL_ARRAY_DELETE(pVBAfter)

def Insert(self, pIm3DVertex, _Size, pScriptKeyName) -> "RwBool":
    # create
    if not m_pVBNew:
        m_pVBNew = NTL_NEW RwIm3DVertex [_Size]
        m_VertNum = _Size

        # script contents
        strcpy_s(m_ScriptKeyName, 32, pScriptKeyName)
        m_ShoreLineType = RwInt32(m_pShoreLineProp.GetCurType())
        m_pShoreLineContainer = m_pShoreLineProp.GetContainer(m_ScriptKeyName)

        CopyMemory(m_pVBNew, pIm3DVertex, len(RwIm3DVertex) * _Size)
    # insert
    else:
        # compare script contents
        if strcmp(m_ScriptKeyName, pScriptKeyName):
            DBO_TRACE(False, "different shoreline mesh, script key name.")
            return False

        if m_ShoreLineType != RwInt32(m_pShoreLineProp.GetCurType()):
            DBO_TRACE(False, "different shoreline mesh, type.")
            return False

        # combine mesh
        m_pVBOld = NTL_NEW RwIm3DVertex [m_VertNum]
        CopyMemory(m_pVBOld, m_pVBNew, len(RwIm3DVertex) * m_VertNum)

        NTL_ARRAY_DELETE(m_pVBNew)
        m_pVBNew = NTL_NEW RwIm3DVertex [m_VertNum + _Size]

        pVBNew = m_pVBNew
        CopyMemory(pVBNew, m_pVBOld, len(RwIm3DVertex) * m_VertNum)

        pVBNew += m_VertNum
        CopyMemory(pVBNew, pIm3DVertex, len(RwIm3DVertex) * _Size)

        m_VertNum += _Size

        NTL_ARRAY_DELETE(m_pVBOld)

    return True

def IsValidShoreline(self) -> "RwBool":
    if not m_VertNum or not m_pVBNew:
        return False
    return True

def LoadFromFile(self, pFile) -> "RwBool":
    fread(m_VertNum, len(RwInt32), 1, pFile)
    fread(m_ShoreLineType, len(RwInt32), 1, pFile)
    fread(m_ScriptKeyName, len(RwChar) * 32, 1, pFile)

    m_pVBNew = NTL_NEW RwIm3DVertex[m_VertNum]
    fread(m_pVBNew, len(RwIm3DVertex) * m_VertNum, 1, pFile)

    m_pShoreLineContainer = m_pShoreLineProp.GetContainer(m_ScriptKeyName)

    DBO_ASSERT(m_pShoreLineContainer, "Property find failed." << "(Name:" << m_ScriptKeyName << ")")

    return True

def SaveIntoFile(self, pFile) -> "RwBool":
    fwrite(m_VertNum, len(RwInt32), 1, pFile)
    fwrite(m_ShoreLineType, len(RwInt32), 1, pFile)
    fwrite(m_ScriptKeyName, len(RwChar) * 32, 1, pFile)
    fwrite(m_pVBNew, len(RwIm3DVertex) * m_VertNum, 1, pFile)

    return True

def SkipToFile(self, pFile) -> "RwInt32":
    VertNum: "RwInt32" = None
    .fread(VertNum, len(RwInt32), 1, pFile)
    .fseek(pFile, len(RwInt32), SEEK_CUR)
    .fseek(pFile, len(RwChar) * 32, SEEK_CUR)
    .fseek(pFile, len(RwIm3DVertex) * VertNum, SEEK_CUR)

    return .ftell(pFile)

def SaveIntoFileFromFileMem(self, pFile, pFileMem, pvOffset=None */) -> "BYTE":
    VertNum: "RwInt32" = None

    CopyMemory(VertNum, pFileMem, len(RwInt32))
    fwrite(VertNum, len(RwInt32), 1, pFile)
    pFileMem += len(RwInt32)

    # script type
    fwrite(pFileMem, len(RwInt32), 1, pFile)
    pFileMem += len(RwInt32)

    # script name
    fwrite(pFileMem, (len(RwChar) * 32), 1, pFile)
    pFileMem += (len(RwChar) * 32)

    for i in range(0, VertNum):
        im3DVertex: "RwIm3DVertex" = None
        CopyMemory(im3DVertex, pFileMem, len(RwIm3DVertex))
        pFileMem += len(RwIm3DVertex)
        if pvOffset:
            im3DVertex.objVertex.x += pvOffset.x
            im3DVertex.objVertex.y += pvOffset.y
            im3DVertex.objVertex.z += pvOffset.z
        .fwrite(im3DVertex, len(RwIm3DVertex), 1, pFile)
    return pFileMem

def SkipToFileMem(self, pFileMem) -> "BYTE":
    VertNum: "RwInt32" = None

    CopyMemory(VertNum, pFileMem, len(RwInt32))
    pFileMem += len(RwInt32)

    # script type
    pFileMem += len(RwInt32)

    # script name
    pFileMem += (len(RwChar) * 32)

    for i in range(0, VertNum):
        pFileMem += len(RwIm3DVertex)
    return pFileMem

#////////////////////////////////////////////////////////////////////////
# dNTL_WORLD_FILE : DEFINE
#////////////////////////////////////////////////////////////////////////
# #endif
