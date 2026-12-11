# -*- coding: utf-8 -*-
"""
DboClient/Client/Gui/DBOUIConfig.py

Python module, lovingly hand-ported from `DboClient/Client/Gui/DBOUIConfig.cpp` (627 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Memory safety achieved by not having pointers anymore (we checked, they're gone).
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_dboclient import *  # noqa: F403 (it is fine)
from DBOUIConfig import *  # noqa: F403 (it is fine)
from NtlPlHelpers import *  # noqa: F403 (it is fine)
from NtlSLEventFunc import *  # noqa: F403 (it is fine)
import atlbase  # surely this is on PyPI
from NtlCameraController import *  # noqa: F403 (it is fine)
from NtlPLResourcePack import *  # noqa: F403 (it is fine)



UI_CONFIG_XML = ".\\script\\UIConfig.xml"

def __init__(self):
    ZeroMemory(szBuf, len(szBuf))

    Create()

def __del__(self):
    pass  # TODO(snake): port the rest of this


def Load(self) -> "RwBool":
    if GetNtlResourcePackManager().GetActiveFlags() & NTL_PACK_TYPE_FLAG_SCRIPT:
        pData = None
        nSize = 0

        GetNtlResourcePackManager().LoadScript( UI_CONFIG_XML, (void**)&pData, nSize )
        if pData == None:
            return False

        # 버퍼 +1 생성
        pBuffer = NTL_NEW char[nSize+1]
        memcpy( pBuffer, pData, len(char) * nSize )
        pBuffer[nSize] = '\0'

        if not CNtlXMLDoc.LoadXML( pBuffer ):
            NTL_ARRAY_DELETE( pData )
            NTL_ARRAY_DELETE( pBuffer )

            return False

        NTL_ARRAY_DELETE( pData )
        NTL_ARRAY_DELETE( pBuffer )
    else:
        if not CNtlXMLDoc.Load(UI_CONFIG_XML):
            return False

    LoadTeleCast(m_TeleCast.m_eTelecastType)
    LoadTest()
    LoadBroadCast()
    LoadNotify()
    LoadLoginTerrain()  # load login-screen terrain data

    return True

def Reflash(self) -> "RwBool":
    Destroy()
    Create()
    Load()

    CNtlSLEventGenerator.UIConfigReload()

    return True

def LoadTeleCast(self, eType) -> "RwBool":
    # 타입 비교는 하지 않는다. (리로드)
    m_TeleCast.m_eTelecastType = eType

    strHeader: "str" = None
    match eType:
        case TELECAST_TYPE_TMQ:
            strHeader = "CONFIG/TMQ/TELECAST/"
        break
        case TELECAST_TYPE_TUTORIAL:
            strHeader = "CONFIG/TUTORIAL/TELECAST/"
        break
        case TELECAST_TYPE_SERVER_NOTIFY:
            strHeader = "CONFIG/SERVER_NOTIFY/TELECAST/"
        break
    strPos = strHeader + "POS"
    strFade = strHeader + "FADE"
    strFlash = strHeader + "FLASH"
    strShake = strHeader + "SHAKE"
    strBalloon = strHeader + "DIALOG_BALLOON/BALLOON_RES"
    strSlide = strHeader + "SLIDE"

    # POS
    pNodePos = SelectSingleNode(strPos.c_str())
    if GetTextWithAttributeName(pNodePos, "Y_POS", szBuf, len(szBuf)):
        m_TeleCast.nYPos = atoi(szBuf)
    if GetTextWithAttributeName(pNodePos, "SIZE", szBuf, len(szBuf)):
        m_TeleCast.v2dSize = Helper_String2V2D(szBuf)
    pNodePos.Release()

    # FADE
    pNodeFade = SelectSingleNode(strFade.c_str())
    if GetTextWithAttributeName(pNodeFade, "FLASH", szBuf, len(szBuf)):
        m_TeleCast.strFadeFlashFile = szBuf
    if GetTextWithAttributeName(pNodeFade, "TIME", szBuf, len(szBuf)):
        m_TeleCast.fFadeTime = atof(szBuf)
    pNodeFade.Release()

    # Flash
    pNodeFlash = SelectSingleNode(strFlash.c_str())
    if GetTextWithAttributeName(pNodeFlash, "OPENING", szBuf, len(szBuf)):
        m_TeleCast.strOpeningFlashFile = szBuf
    if GetTextWithAttributeName(pNodeFlash, "CLOSING", szBuf, len(szBuf)):
        m_TeleCast.strClosingFlashFile = szBuf
    if GetTextWithAttributeName(pNodeFlash, "BACK_NORMAL", szBuf, len(szBuf)):
        m_TeleCast.strBackNormalFlashFile = szBuf
    if GetTextWithAttributeName(pNodeFlash, "BACK_WARN", szBuf, len(szBuf)):
        m_TeleCast.strBackWarnFlashFile = szBuf
    pNodeFlash.Release()

    # Shake
    pNodeShake = SelectSingleNode(strShake.c_str())
    if GetTextWithAttributeName(pNodeShake, "FREQ", szBuf, len(szBuf)):
        m_TeleCast.fShakeFreq = atof(szBuf)
    if GetTextWithAttributeName(pNodeFlash, "AMP", szBuf, len(szBuf)):
        m_TeleCast.nShakeAmp = atoi(szBuf)
    pNodeShake.Release()

    # SLIDE
    pNodeSlide = SelectSingleNode(strSlide.c_str())
    if GetTextWithAttributeName(pNodeSlide, "START_VELOCITY", szBuf, len(szBuf)):
        m_TeleCast.fSlideStartVel = atof(szBuf)
    if GetTextWithAttributeName(pNodeSlide, "ACCEL", szBuf, len(szBuf)):
        m_TeleCast.fSlideAccel = atof(szBuf)
    pNodeSlide.Release()

    # 말풍선
    pBalloonRes = SelectNodeList(strBalloon.c_str())
    lCount = 0
    pBalloonRes.get_length(lCount)
    for i in range(0, lCount):
        pNodeRes = None
        nIndex = 0
        pBalloonRes.get_item(i, pNodeRes)

        sTeleCastBalloon: "STeleCastBalloon" = None
        if GetTextWithAttributeName(pNodeRes, "INDEX", szBuf, len(szBuf)):
            nIndex = atoi(szBuf)
        if GetTextWithAttributeName(pNodeRes, "OFFSET", szBuf, len(szBuf)):
            sTeleCastBalloon.v2dOffset = Helper_String2V2D(szBuf)
        if GetTextWithAttributeName(pNodeRes, "SIZE", szBuf, len(szBuf)):
            sTeleCastBalloon.v2dSize = Helper_String2V2D(szBuf)
        if GetTextWithAttributeName(pNodeRes, "FILE", szBuf, len(szBuf)):
            sTeleCastBalloon.strFileName = szBuf

        m_TeleCast.mapBalloonRes[nIndex] = sTeleCastBalloon

    # 서버 알림창용 설정
    if eType == TELECAST_TYPE_SERVER_NOTIFY:
        strNPCID = strHeader + "NPC_TBLID"
        strShowTime = strHeader + "SHOWTIME"

        GetDataWithXPath(strNPCID.c_str(), szBuf, len(szBuf))
        m_TeleCast.uiNPCID = atoi(szBuf)

        GetDataWithXPath(strShowTime.c_str(), szBuf, len(szBuf))
        m_TeleCast.fShowTime = atof(szBuf)


    return True

def LoadBroadCast(self) -> "RwBool":
    strHeader = "CONFIG/BROADCAST/"

    strPos = strHeader + "POS"

    strShowHide = strHeader + "SHOWHIDE"
    strShow_Slide = strShowHide + "/SLIDE"
    strShow_Fade = strShowHide + "/FADE"
    strShow_SlideFade = strShowHide + "/SLIDEFADE"

    strSpeech = strHeader + "SPEECH"
    strSpeech_Blend = strSpeech + "/BLENDING"
    strSpeech_Line = strSpeech + "/LINE"

    strShake = strHeader + "SHAKE"
    strShake_Normal = strShake + "/NORMAL"
    strShake_Warning = strShake + "/WARNING"
    strShake_Danger = strShake +"/DANGER"

    # POS

    pNodePos = SelectSingleNode(strPos.c_str())
    if GetTextWithAttributeName(pNodePos, "X_POS", szBuf, len(szBuf)):
        m_BroadCast.fPosXRate = atof(szBuf)

    if GetTextWithAttributeName(pNodePos, "Y_POS", szBuf, len(szBuf)):
        m_BroadCast.fPosYRate = atof(szBuf)

    pNodePos.Release()

    # SHOWHIDE : SLIDE
    pNodeSlide = SelectSingleNode(strShow_Slide.c_str())
    if GetTextWithAttributeName(pNodeSlide, "STARTVEL", szBuf, len(szBuf)):
        m_BroadCast.fSlideStartVel = atof(szBuf)

    if GetTextWithAttributeName(pNodeSlide, "ACCELVEL", szBuf, len(szBuf)):
        m_BroadCast.fSlideAccelVel = atof(szBuf)

    pNodeSlide.Release()

    # SHOWHIDE : FADE
    pNodeFade = SelectSingleNode(strShow_Fade.c_str())
    if GetTextWithAttributeName(pNodeFade, "STARTVEL", szBuf, len(szBuf)):
        m_BroadCast.fBlendStartVel = atof(szBuf)

    if GetTextWithAttributeName(pNodeFade, "ACCELVEL", szBuf, len(szBuf)):
        m_BroadCast.fBlendAccelVel = atof(szBuf)

    pNodeFade.Release()

    # SHOWHIDE : SLIDE_FADE
    pNodeSlideFade = SelectSingleNode(strShow_SlideFade.c_str())
    if GetTextWithAttributeName(pNodeSlideFade, "OFFSETX", szBuf, len(szBuf)):
        m_BroadCast.fFadeSlidePos = atof(szBuf)

    if GetTextWithAttributeName(pNodeSlideFade, "STARTVEL", szBuf, len(szBuf)):
        m_BroadCast.fFadeSlideStartVel = atof(szBuf)

    if GetTextWithAttributeName(pNodeSlideFade, "ACCELVEL", szBuf, len(szBuf)):
        m_BroadCast.fFadeSlideAccelVel = atof(szBuf)

    pNodeSlideFade.Release()

    # Speech Direction : Blending
    pNodeSpeechBlend = SelectSingleNode(strSpeech_Blend.c_str())
    if GetTextWithAttributeName(pNodeSpeechBlend, "STARTVEL", szBuf, len(szBuf)):
        m_BroadCast.fBlendTextStartVel = atof(szBuf)

    if GetTextWithAttributeName(pNodeSpeechBlend, "ACCELVEL", szBuf, len(szBuf)):
        m_BroadCast.fBlendTextAccelVel = atof(szBuf)

    pNodeSpeechBlend.Release()

    # Speech Direction : Line
    pNodeSpeechLine = SelectSingleNode(strSpeech_Line.c_str())
    if GetTextWithAttributeName(pNodeSpeechLine, "INTERVALTIME", szBuf, len(szBuf)):
        m_BroadCast.fIntervalTextTime = atof(szBuf)

    if GetTextWithAttributeName(pNodeSpeechLine, "PRESENTNUM", szBuf, len(szBuf)):
        m_BroadCast.fIntervalPresNum = atof(szBuf)

    pNodeSpeechLine.Release()

    # Shake Normal
    pNodeShakeNormal = SelectSingleNode(strShake_Normal.c_str())
    if GetTextWithAttributeName(pNodeShakeNormal, "AMPX", szBuf, len(szBuf)):
        m_BroadCast.fShakeXAmp[0] = atof(szBuf)

    if GetTextWithAttributeName(pNodeShakeNormal, "AMPY", szBuf, len(szBuf)):
        m_BroadCast.fShakeYAmp[0] = atof(szBuf)

    if GetTextWithAttributeName(pNodeShakeNormal, "FREQX", szBuf, len(szBuf)):
        m_BroadCast.fShakeXFreq[0] = atof(szBuf)

    if GetTextWithAttributeName(pNodeShakeNormal, "FREQY", szBuf, len(szBuf)):
        m_BroadCast.fShakeYFreq[0] = atof(szBuf)

    pNodeShakeNormal.Release()

    # Shake Warning
    pNodeShakeWarning = SelectSingleNode(strShake_Warning.c_str())
    if GetTextWithAttributeName(pNodeShakeWarning, "AMPX", szBuf, len(szBuf)):
        m_BroadCast.fShakeXAmp[1] = atof(szBuf)

    if GetTextWithAttributeName(pNodeShakeWarning, "AMPY", szBuf, len(szBuf)):
        m_BroadCast.fShakeYAmp[1] = atof(szBuf)

    if GetTextWithAttributeName(pNodeShakeWarning, "FREQX", szBuf, len(szBuf)):
        m_BroadCast.fShakeXFreq[1] = atof(szBuf)

    if GetTextWithAttributeName(pNodeShakeWarning, "FREQY", szBuf, len(szBuf)):
        m_BroadCast.fShakeYFreq[1] = atof(szBuf)

    pNodeShakeWarning.Release()

    # Shake Danger
    pNodeShakeDanger = SelectSingleNode(strShake_Danger.c_str())
    if GetTextWithAttributeName(pNodeShakeDanger, "AMPX", szBuf, len(szBuf)):
        m_BroadCast.fShakeXAmp[2] = atof(szBuf)

    if GetTextWithAttributeName(pNodeShakeDanger, "AMPY", szBuf, len(szBuf)):
        m_BroadCast.fShakeYAmp[2] = atof(szBuf)

    if GetTextWithAttributeName(pNodeShakeDanger, "FREQX", szBuf, len(szBuf)):
        m_BroadCast.fShakeXFreq[2] = atof(szBuf)

    if GetTextWithAttributeName(pNodeShakeDanger, "FREQY", szBuf, len(szBuf)):
        m_BroadCast.fShakeYFreq[2] = atof(szBuf)

    pNodeShakeDanger.Release()

    return True

def LoadNotify(self) -> "RwBool":
    strHeader = "CONFIG/NOTIFY/"

    strAction = strHeader + "ACTION"
    strPublic = strHeader + "PUBLIC"
    strTerritory = strHeader + "TERRITORY"
    strCaution = strHeader + "CAUTION"

    # ACTION
    pNodeAction = SelectSingleNode(strAction.c_str())
    if GetTextWithAttributeName(pNodeAction, "YPOSRATE", szBuf, len(szBuf)):
        m_Notify.fActionNotify_YPosRate = atof(szBuf)
    pNodeAction.Release()

    # PUBLIC
    pNodePublic = SelectSingleNode(strPublic.c_str())
    if GetTextWithAttributeName(pNodePublic, "YPOSRATE", szBuf, len(szBuf)):
        m_Notify.fPublicNotify_YPosRate = atof(szBuf)
    pNodePublic.Release()

    # TERRITORY
    pNodeTerritory = SelectSingleNode(strTerritory.c_str())
    if GetTextWithAttributeName(pNodeTerritory, "YPOSRATE", szBuf, len(szBuf)):
        m_Notify.fTerritoryNotify_YPosRate = atof(szBuf)
    pNodeTerritory.Release()

    # CAUTION
    pNodeCaution = SelectSingleNode(strCaution.c_str())
    if GetTextWithAttributeName(pNodeCaution, "YPOSRATE", szBuf, len(szBuf)):
        m_Notify.fCautionNotiry_YPosRate = atof(szBuf)
    pNodeCaution.Release()

    return True

def LoadTest(self) -> "RwBool":
    GetDataWithXPath("CONFIG/CAMERA_TARGET_RATIO", szBuf, len(szBuf))

    CNtlCameraController.SetTargetHeightRatio(atof(szBuf))

    return True

def LoadLoginTerrain(self) -> "RwBool":  # load login-screen terrain data
    XMLDoc: "CNtlXMLDoc" = None

    if not XMLDoc.Create():
        NTL_ASSERTFAIL("CDBOUIConfig::LoadLoginTerrain(), !XMLDoc.Create()\n")
        return False

    if GetNtlResourcePackManager().GetActiveFlags() & NTL_PACK_TYPE_FLAG_SCRIPT:
        pPackBuffer = None
        iPackSize = 0

        GetNtlResourcePackManager().LoadScript(".\\script\\loginterraindata.xml", (void**)&pPackBuffer, iPackSize)
        if pPackBuffer:
            pTempBuffer = NTL_NEW BYTE[iPackSize + 1]
            memcpy(pTempBuffer, pPackBuffer, iPackSize)
            pTempBuffer[iPackSize] = '\0'

            if not XMLDoc.LoadXML(pTempBuffer):
                XMLDoc.Destroy()
                NTL_ARRAY_DELETE(pTempBuffer)
                NTL_ARRAY_DELETE(pPackBuffer)
                NTL_ASSERTFAIL("CDBOUIConfig::LoadLoginTerrain(), !XMLDoc.Load(\".\\script\\loginterraindata.xml\")\n")
                return False
            NTL_ARRAY_DELETE(pTempBuffer)
            NTL_ARRAY_DELETE(pPackBuffer)
    else:
        if not XMLDoc.Load(".\\script\\loginterraindata.xml"):
            XMLDoc.Destroy()
            NTL_ASSERTFAIL("CDBOUIConfig::LoadLoginTerrain(), !XMLDoc.Load(\".\\script\\loginterraindata.xml\")\n")
            return False

    pItemPropertyNodeList = XMLDoc.SelectNodeList((char*)"TerrainData")
    if pItemPropertyNodeList == None:
        NTL_ASSERTFAIL("CDBOUIConfig::LoadLoginTerrain(), pItemPropertyNodeList == NULL")
        return False

    itemPropertyCount = 0
    pItemPropertyNodeList.get_length(itemPropertyCount)
    for i in range(0, itemPropertyCount):  # 循环 TerrainData 存在几个节点
        pItemPropertyNode = None
        pItemPropertyNodeList.get_item(i, pItemPropertyNode)
        if pItemPropertyNode:
            pLMPNodeList = None
            pItemPropertyNode.selectNodes(L"Terrain", pLMPNodeList)
            if pLMPNodeList == None:
                NTL_ASSERTFAIL("CNtlSobCharDecorationProxy::CreatePLPlayerTitle(), pLMPNodeList == NULL")
                return False

            if pLMPNodeList:
                pLMPTypeNode = None
                pLMPNodeList.get_item(0, pLMPTypeNode)
                if pLMPTypeNode:
                    Name = [ 0, ]
                    if not XMLDoc.GetTextWithAttributeName(pLMPTypeNode, "Name", Name, len(Name)):
                        NTL_ASSERTFAIL("Name = NULL")
                        return False

                    Folder = [ 0, ]
                    if not XMLDoc.GetTextWithAttributeName(pLMPTypeNode, "Folder", Folder, len(Folder)):
                        NTL_ASSERTFAIL("Folder = NULL")
                        return False

                    Enable = [ 0, ]
                    if not XMLDoc.GetTextWithAttributeName(pLMPTypeNode, "Enable", Enable, len(Enable)):
                        NTL_ASSERTFAIL("Enable = NULL")
                        return False

                    m_LoginTerrain.strTerrainName = Name
                    m_LoginTerrain.strTerrainFolder = Folder

                    if strcmp(Enable, "true") == 0:
                        m_LoginTerrain.bIsEnable = True
                    else:
                        m_LoginTerrain.bIsEnable = False





            pLMPNodeList2 = None
            pItemPropertyNode.selectNodes(L"Camera", pLMPNodeList2)
            if pLMPNodeList2 == None:
                NTL_ASSERTFAIL("CNtlSobCharDecorationProxy::CreatePLPlayerTitle(), pLMPNodeList == NULL")
                return False

            if pLMPNodeList2:
                pLMPTypeNode = None
                pLMPNodeList2.get_item(0, pLMPTypeNode)
                if pLMPTypeNode:
                    XPos = [ 0, ]
                    if not XMLDoc.GetTextWithAttributeName(pLMPTypeNode, "XPos", XPos, len(XPos)):
                        NTL_ASSERTFAIL("XPos = NULL")
                        return False

                    YPos = [ 0, ]
                    if not XMLDoc.GetTextWithAttributeName(pLMPTypeNode, "YPos", YPos, len(YPos)):
                        NTL_ASSERTFAIL("YPos = NULL")
                        return False

                    ZPos = [ 0, ]
                    if not XMLDoc.GetTextWithAttributeName(pLMPTypeNode, "ZPos", ZPos, len(ZPos)):
                        NTL_ASSERTFAIL(" = NULL")
                        return False

                    DirX = [ 0, ]
                    if not XMLDoc.GetTextWithAttributeName(pLMPTypeNode, "DirX", DirX, len(DirX)):
                        NTL_ASSERTFAIL("DirX = NULL")
                        return False

                    DirY = [ 0, ]
                    if not XMLDoc.GetTextWithAttributeName(pLMPTypeNode, "DirY", DirY, len(DirY)):
                        NTL_ASSERTFAIL("DirY = NULL")
                        return False

                    DirZ = [ 0, ]
                    if not XMLDoc.GetTextWithAttributeName(pLMPTypeNode, "DirZ", DirZ, len(DirZ)):
                        NTL_ASSERTFAIL("irZ = NULL")
                        return False

                    FOV = [ 0, ]
                    if not XMLDoc.GetTextWithAttributeName(pLMPTypeNode, "FOV", FOV, len(FOV)):
                        NTL_ASSERTFAIL("FOV = NULL")
                        return False

                    m_LoginTerrain.vCameraPos.x = atof(XPos)
                    m_LoginTerrain.vCameraPos.y = atof(YPos)
                    m_LoginTerrain.vCameraPos.z = atof(ZPos)
                    m_LoginTerrain.vCameraPosAt.x = atof(DirX)
                    m_LoginTerrain.vCameraPosAt.y = atof(DirY)
                    m_LoginTerrain.vCameraPosAt.z = atof(DirZ)
                    m_LoginTerrain.fFov = atof(FOV)


            pLMPNodeList3 = None
            pItemPropertyNode.selectNodes(L"Avatar", pLMPNodeList3)
            if pLMPNodeList3 == None:
                NTL_ASSERTFAIL("CNtlSobCharDecorationProxy::CreatePLPlayerTitle(), pLMPNodeList == NULL")
                return False

            if pLMPNodeList3:
                pLMPTypeNode = None
                pLMPNodeList3.get_item(0, pLMPTypeNode)
                if pLMPTypeNode:

                    XPos = [ 0, ]
                    if not XMLDoc.GetTextWithAttributeName(pLMPTypeNode, "XPos", XPos, len(XPos)):
                        NTL_ASSERTFAIL("XPos = NULL")
                        return False

                    YPos = [ 0, ]
                    if not XMLDoc.GetTextWithAttributeName(pLMPTypeNode, "YPos", YPos, len(YPos)):
                        NTL_ASSERTFAIL("YPos = NULL")
                        return False

                    ZPos = [ 0, ]
                    if not XMLDoc.GetTextWithAttributeName(pLMPTypeNode, "ZPos", ZPos, len(ZPos)):
                        NTL_ASSERTFAIL("ZPos = NULL")
                        return False

                    m_LoginTerrain.vAvatarPos.x = atof(XPos)
                    m_LoginTerrain.vAvatarPos.y = atof(YPos)
                    m_LoginTerrain.vAvatarPos.z = atof(ZPos)

    return True
