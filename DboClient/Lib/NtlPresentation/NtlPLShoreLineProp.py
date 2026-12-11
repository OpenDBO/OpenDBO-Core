# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLShoreLineProp.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLShoreLineProp.cpp` (564 lines of C++)
by the OpenDBO Snake Migration Task Force.

Power level of this module: over 9000 lines per second (interpreted).
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlPLShoreLineProp import *  # noqa: F403 (it is fine)
from NtlXMLDoc import *  # noqa: F403 (it is fine)
from NtlPLResourceManager import *  # noqa: F403 (it is fine)
from ntlworldcommon import *  # noqa: F403 (it is fine)


def __init__(self):
    m_CurShoreLineType = eST_NOTHING
    m_pUVSingleSLC = None
    m_pUVDualSLC = None
    m_pSequenceSLC = None

def __del__(self):
    pass  # TODO(snake): port the rest of this


def __init__(self):
    m_pTex = None
    m_AccumulatedDist = 0.0
    m_FlowDirControlFlg = True
    D3DXMatrixIdentity(m_mTex)

def __del__(self):
    if m_pTex:
        RwTextureDestroy(m_pTex)
        m_pTex = None

def Update(self, _ElapsedTime) -> "VOID":
    DistInTex = m_MPS * _ElapsedTime

    if m_FlowDirControlFlg:
        m_AccumulatedDist -= DistInTex

        if m_AccumulatedDist < -m_UVRange:
            m_FlowDirControlFlg = False
            m_AccumulatedDist = -m_UVRange
    else:
        m_AccumulatedDist += DistInTex

        if m_AccumulatedDist > m_UVRange:
            m_FlowDirControlFlg = True
            m_AccumulatedDist = m_UVRange

    m_mTex._32 = m_AccumulatedDist

def __init__(self):
    m_ppTexPack = None
    m_FrameCnt = 0
    m_FrameIdx = 0
    m_FPS = 0
    m_AccumulatedTime = 0.0

def __del__(self):
    # a frame whose texture failed to load is NULL (the load is not fatal)
    for i in range(0, m_FrameCnt):
        if m_ppTexPack[i]:
            RwTextureDestroy(m_ppTexPack[i])

    NTL_ARRAY_DELETE(m_ppTexPack)


def Update(self, _ElapsedTime) -> "VOID":
    _ElapsedTime -= (RwInt32(_ElapsedTime))

    SecPerFrame = 1.0 / m_FPS

    m_AccumulatedTime += _ElapsedTime

    CntFrame = 0
    while m_AccumulatedTime >= SecPerFrame:
        m_AccumulatedTime -= SecPerFrame
        CntFrame += 1

    m_FrameIdx += CntFrame
    while m_FrameIdx >= m_FrameCnt:
        m_FrameIdx -= m_FrameCnt

def __init__(self):
    m_pTex[0] = None
    m_pTex[1] = None
    m_AccumulatedDist[0] = 0.0
    m_AccumulatedDist[1] = 0.0
    m_FlowDirControlFlg[0] = True
    m_FlowDirControlFlg[1] = True
    D3DXMatrixIdentity(m_mTex[0])
    D3DXMatrixIdentity(m_mTex[1])

def __del__(self):
    if m_pTex[0]:
        RwTextureDestroy(m_pTex[0])
        m_pTex[0] = None

    if m_pTex[1]:
        RwTextureDestroy(m_pTex[1])
        m_pTex[1] = None

def Update(self, _ElapsedTime) -> "VOID":
    # first uv pass
    DistInTex0 = m_MPS0 * _ElapsedTime

    if m_FlowDirControlFlg[0]:
        m_AccumulatedDist[0] -= DistInTex0

        if m_AccumulatedDist[0] < -m_UVRange[0]:
            m_FlowDirControlFlg[0] = False
            m_AccumulatedDist[0] = -m_UVRange[0]
    else:
        m_AccumulatedDist[0] += DistInTex0

        if m_AccumulatedDist[0] > m_UVRange[0]:
            m_FlowDirControlFlg[0] = True
            m_AccumulatedDist[0] = m_UVRange[0]

    m_mTex[0]._32 = m_AccumulatedDist[0]

    # seconde uv pass
    DistInTex1 = m_MPS1 * _ElapsedTime

    if m_FlowDirControlFlg[1]:
        m_AccumulatedDist[1] -= DistInTex1

        if m_AccumulatedDist[1] < -m_UVRange[1]:
            m_FlowDirControlFlg[1] = False
            m_AccumulatedDist[1] = -m_UVRange[1]
    else:
        m_AccumulatedDist[1] += DistInTex1

        if m_AccumulatedDist[1] > m_UVRange[1]:
            m_FlowDirControlFlg[1] = True
            m_AccumulatedDist[1] = m_UVRange[1]

    m_mTex[1]._32 = m_AccumulatedDist[1]


def __init__(self):
    pass  # TODO(snake): port the rest of this

def __del__(self):
    for i in range(0, m_vecUVSingleSLC.size()):
        pDel = m_vecUVSingleSLC[i]
        NTL_DELETE(pDel)

    for i in range(0, m_vecUVDualSLC.size()):
        pDel = m_vecUVDualSLC[i]
        NTL_DELETE(pDel)

    for i in range(0, m_vecSequenceSLC.size()):
        pDel = m_vecSequenceSLC[i]
        NTL_DELETE(pDel)

    m_vecUVSingleSLC.clear()
    m_vecUVDualSLC.clear()
    m_vecSequenceSLC.clear()

def LoadUVSingleShoreLineContainer(self, pDoc, pNode) -> "RwBool":
    pUVSingleSLC = NTL_NEW CUVSingleShoreLineContainer
    TempBuf = [None] * dSHORELINE_PROP_MAX_STRING_SIZE  # was RwChar[dSHORELINE_PROP_MAX_STRING_SIZE]

    if not pDoc.GetTextWithAttributeName(pNode, "name", TempBuf, dSHORELINE_PROP_MAX_STRING_SIZE):
        NTL_DELETE(pUVSingleSLC)
        return False
    else:
        strcpy_s(pUVSingleSLC.m_KeyName, dSHORELINE_PROP_MAX_STRING_SIZE, TempBuf)

    if not pDoc.GetTextWithAttributeName(pNode, "size", TempBuf, dSHORELINE_PROP_MAX_STRING_SIZE):
        NTL_DELETE(pUVSingleSLC)
        return False
    else:
        pUVSingleSLC.m_Size = RwReal(atof(TempBuf))

    if not pDoc.GetTextWithAttributeName(pNode, "mps", TempBuf, dSHORELINE_PROP_MAX_STRING_SIZE):
        NTL_DELETE(pUVSingleSLC)
        return False
    else:
        pUVSingleSLC.m_MPS = RwReal(atof(TempBuf))

    if not pDoc.GetTextWithAttributeName(pNode, "uvrange", TempBuf, dSHORELINE_PROP_MAX_STRING_SIZE):
        NTL_DELETE(pUVSingleSLC)
        return False
    else:
        pUVSingleSLC.m_UVRange = RwReal(atof(TempBuf))

    if not pDoc.GetTextWithAttributeName(pNode, "texname0", TempBuf, dSHORELINE_PROP_MAX_STRING_SIZE):
        NTL_DELETE(pUVSingleSLC)
        return False
    else:
        pUVSingleSLC.m_pTex = CNtlPLResourceManager.GetInstance().LoadTexture(TempBuf, ".\\texture\\ntlwe\\ShoreLine\\")
        if pUVSingleSLC.m_pTex == None:
            DBO_WARNING_MESSAGE("Texture load failed (non-fatal): " << TempBuf)
        else:
            RwTextureSetAddressing(pUVSingleSLC.m_pTex, rwTEXTUREADDRESSCLAMP)

    m_vecUVSingleSLC.push_back(pUVSingleSLC)

    return True

def LoadUVDualShoreLineContainer(self, pDoc, pNode) -> "RwBool":
    pUVDualSLC = NTL_NEW CUVDualShoreLineContainer
    TempBuf = [None] * dSHORELINE_PROP_MAX_STRING_SIZE  # was RwChar[dSHORELINE_PROP_MAX_STRING_SIZE]

    if not pDoc.GetTextWithAttributeName(pNode, "name", TempBuf, dSHORELINE_PROP_MAX_STRING_SIZE):
        NTL_DELETE(pUVDualSLC)
        return False
    else:
        strcpy_s(pUVDualSLC.m_KeyName, dSHORELINE_PROP_MAX_STRING_SIZE, TempBuf)

    if not pDoc.GetTextWithAttributeName(pNode, "size", TempBuf, dSHORELINE_PROP_MAX_STRING_SIZE):
        NTL_DELETE(pUVDualSLC)
        return False
    else:
        pUVDualSLC.m_Size = RwReal(atof(TempBuf))

    if not pDoc.GetTextWithAttributeName(pNode, "mps0", TempBuf, dSHORELINE_PROP_MAX_STRING_SIZE):
        NTL_DELETE(pUVDualSLC)
        return False
    else:
        pUVDualSLC.m_MPS0 = RwReal(atof(TempBuf))

    if not pDoc.GetTextWithAttributeName(pNode, "mps1", TempBuf, dSHORELINE_PROP_MAX_STRING_SIZE):
        NTL_DELETE(pUVDualSLC)
        return False
    else:
        pUVDualSLC.m_MPS1 = RwReal(atof(TempBuf))

    if not pDoc.GetTextWithAttributeName(pNode, "uvrange0", TempBuf, dSHORELINE_PROP_MAX_STRING_SIZE):
        NTL_DELETE(pUVDualSLC)
        return False
    else:
        pUVDualSLC.m_UVRange[0] = RwReal(atof(TempBuf))

    if not pDoc.GetTextWithAttributeName(pNode, "uvrange1", TempBuf, dSHORELINE_PROP_MAX_STRING_SIZE):
        NTL_DELETE(pUVDualSLC)
        return False
    else:
        pUVDualSLC.m_UVRange[1] = RwReal(atof(TempBuf))

    if not pDoc.GetTextWithAttributeName(pNode, "texname0", TempBuf, dSHORELINE_PROP_MAX_STRING_SIZE):
        NTL_DELETE(pUVDualSLC)
        return False
    else:
        pUVDualSLC.m_pTex[0] = CNtlPLResourceManager.GetInstance().LoadTexture(TempBuf, ".\\texture\\ntlwe\\ShoreLine\\")
        if pUVDualSLC.m_pTex[0] == None:
            DBO_WARNING_MESSAGE("Texture load failed (non-fatal): " << TempBuf)

        if pUVDualSLC.m_pTex[0]:
            RwTextureSetAddressing(pUVDualSLC.m_pTex[0], rwTEXTUREADDRESSCLAMP)

    if not pDoc.GetTextWithAttributeName(pNode, "texname1", TempBuf, dSHORELINE_PROP_MAX_STRING_SIZE):
        NTL_DELETE(pUVDualSLC)
        return False
    else:
        pUVDualSLC.m_pTex[1] = CNtlPLResourceManager.GetInstance().LoadTexture(TempBuf, ".\\texture\\ntlwe\\ShoreLine\\")
        if pUVDualSLC.m_pTex[1] == None:
            DBO_WARNING_MESSAGE("Texture load failed (non-fatal): " << TempBuf)

        if pUVDualSLC.m_pTex[1]:
            RwTextureSetAddressing(pUVDualSLC.m_pTex[1], rwTEXTUREADDRESSCLAMP)


    m_vecUVDualSLC.push_back(pUVDualSLC)

    return True

def LoadSequenceShoreLineContainer(self, pDoc, pNode) -> "RwBool":
    pSequenceSLC = NTL_NEW CSequenceShoreLineContainer
    TempBuf = [None] * dSHORELINE_PROP_MAX_STRING_SIZE  # was RwChar[dSHORELINE_PROP_MAX_STRING_SIZE]

    if not pDoc.GetTextWithAttributeName(pNode, "name", TempBuf, dSHORELINE_PROP_MAX_STRING_SIZE):
        NTL_DELETE(pSequenceSLC)
        return False
    else:
        strcpy_s(pSequenceSLC.m_KeyName, dSHORELINE_PROP_MAX_STRING_SIZE, TempBuf)

    if not pDoc.GetTextWithAttributeName(pNode, "size", TempBuf, dSHORELINE_PROP_MAX_STRING_SIZE):
        NTL_DELETE(pSequenceSLC)
        return False
    else:
        pSequenceSLC.m_Size = RwReal(atof(TempBuf))

    if not pDoc.GetTextWithAttributeName(pNode, "fps", TempBuf, dSHORELINE_PROP_MAX_STRING_SIZE):
        NTL_DELETE(pSequenceSLC)
        return False
    else:
        pSequenceSLC.m_FPS = RwInt32(atoi(TempBuf))

    if not pDoc.GetTextWithAttributeName(pNode, "frame", TempBuf, dSHORELINE_PROP_MAX_STRING_SIZE):
        NTL_DELETE(pSequenceSLC)
        return False
    else:
        pSequenceSLC.m_FrameCnt = RwInt32(atoi(TempBuf))

    if not pDoc.GetTextWithAttributeName(pNode, "texname0", TempBuf, dSHORELINE_PROP_MAX_STRING_SIZE):
        NTL_DELETE(pSequenceSLC)
        return False
    else:
        strcpy_s(pSequenceSLC.m_TexName0, dSHORELINE_PROP_MAX_STRING_SIZE, TempBuf)

    pSequenceSLC.m_ppTexPack = NTL_NEW RwTexture* [pSequenceSLC.m_FrameCnt]

    strFolderName = pSequenceSLC.m_TexName0 + string("\\")
    strTexPath = ".\\texture\\ntlwe\\ShoreLine\\"
    FileName = [0,]

    strTexPath = strTexPath + strFolderName

    for j in range(0, pSequenceSLC.m_FrameCnt):
        .sprintf_s(FileName, 256, "%s%d", pSequenceSLC.m_TexName0, j)

        pSequenceSLC.m_ppTexPack[j] = CNtlPLResourceManager.GetInstance().LoadTexture(FileName, strTexPath.c_str())
        if pSequenceSLC.m_ppTexPack[j] == None:
            DBO_WARNING_MESSAGE("Texture load failed (non-fatal): " << FileName)

        if pSequenceSLC.m_ppTexPack[j]:
            RwTextureSetAddressing(pSequenceSLC.m_ppTexPack[j], rwTEXTUREADDRESSCLAMP)

    m_vecSequenceSLC.push_back(pSequenceSLC)

    return True

def SetCurProp(self, _eShoreLineType, KeyName) -> "VOID":
    m_ShoreLineCurProp.m_CurShoreLineType = _eShoreLineType

    match m_ShoreLineCurProp.m_CurShoreLineType:
        case eST_UV_SINGLE:
            for i in range(0, m_vecUVSingleSLC.size()):
                if not strcmp(m_vecUVSingleSLC[i].m_KeyName, KeyName.c_str()):
                    m_ShoreLineCurProp.m_pUVSingleSLC = m_vecUVSingleSLC[i]
                    return
        break

        case eST_UV_DUAL:
            for i in range(0, m_vecUVDualSLC.size()):
                if not strcmp(m_vecUVDualSLC[i].m_KeyName, KeyName.c_str()):
                    m_ShoreLineCurProp.m_pUVDualSLC = m_vecUVDualSLC[i]
                    return
        break

        case eST_SEQUENCE:
            for i in range(0, m_vecSequenceSLC.size()):
                if not strcmp(m_vecSequenceSLC[i].m_KeyName, KeyName.c_str()):
                    m_ShoreLineCurProp.m_pSequenceSLC = m_vecSequenceSLC[i]
                    return
        break


def Update(self, _ElapsedTime) -> "VOID":
    for i in range(0, m_vecUVSingleSLC.size()):
        m_vecUVSingleSLC[i].Update(_ElapsedTime)

    for i in range(0, m_vecUVDualSLC.size()):
        m_vecUVDualSLC[i].Update(_ElapsedTime)

    for i in range(0, m_vecSequenceSLC.size()):
        m_vecSequenceSLC[i].Update(_ElapsedTime)

def GetContainer(self, pScriptName) -> "CShoreLineContainer":
    for i in range(0, m_vecUVSingleSLC.size()):
        if not strcmp(m_vecUVSingleSLC[i].m_KeyName, pScriptName):
            return CShoreLineContainer(m_vecUVSingleSLC[i])

    for i in range(0, m_vecUVDualSLC.size()):
        if not strcmp(m_vecUVDualSLC[i].m_KeyName, pScriptName):
            return CShoreLineContainer(m_vecUVDualSLC[i])

    for i in range(0, m_vecSequenceSLC.size()):
        if not strcmp(m_vecSequenceSLC[i].m_KeyName, pScriptName):
            return CShoreLineContainer(m_vecSequenceSLC[i])

    return None
