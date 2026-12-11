# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlPresentation/NtlPLPlayerName.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlPresentation/NtlPLPlayerName.cpp` (1177 lines of C++)
by the OpenDBO Snake Migration Task Force.

Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlpresentation import *  # noqa: F403 (it is fine)
from NtlPLPlayerName import *  # noqa: F403 (it is fine)
from NtlDebug import *  # noqa: F403 (it is fine)
from NtlPLEntityFreeList import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)
from gui_precomp import *  # noqa: F403 (it is fine)
from guicore_precomp import *  # noqa: F403 (it is fine)
from gui_font import *  # noqa: F403 (it is fine)
from gui_fontmanager import *  # noqa: F403 (it is fine)
from gui_texture import *  # noqa: F403 (it is fine)
from gui_texturemanager import *  # noqa: F403 (it is fine)
from ntlworldcommon import *  # noqa: F403 (it is fine)
from NtlPLEvent import *  # noqa: F403 (it is fine)
from NtlPLEventGenerator import *  # noqa: F403 (it is fine)

from gui import *

dPLAYER_NAME_CREATE_TEXTURE_OFFSET = 10

#
# \brief Constructions
def __init__(self):
    m_bCameraCullIn = False
    m_fCullDist = PLAYERNAME_DIST
    m_pFont = None
    m_pGuildFont = None
    m_pTitleFont = None
    m_pTexture = None
    m_pEmblemTexture = None
    m_pNickTexture = None
    m_byAlpha = 255
    m_byFlag = dNTL_PL_FLAG_NAME
    m_bNameVisible = True

    m_posNameSize.SetPos( 0, 0 )
    m_posGuildNameSize.SetPos( 0, 0 )
    m_posNickNameSize.SetPos( 0, 0 )
    m_posTitleNameSize.SetPos(0, 0)

    # World Position 초기화
    CNtlMath.MathRwV3dAssign(m_v3WorldPosition, 0.0, 0.0, 0.0)

    SetLayer(PLENTITY_LAYER_PLAYERNAME)
    SetClassType(PLENTITY_PLAYER_NAME)
    SetFlags(NTL_PLEFLAG_FRUSTUMOUT_NOTUPDATE | NTL_PLEFLAG_NOT_ADD_WORLD | NTL_PLEFLAG_NOT_PROPERTY_USED | NTL_PLEFLAG_ATTACH)

    AllVertexInit()
    VertexAssign()

#
# \brief Destructions
def __del__(self):
    pass  # TODO(snake): port the rest of this

#
# \brief Create
# \param pParam		(SPLEntityCreateParam*) Entity의 Create 파라메터 구조체
# \return 성공여부
def Create(self, pParam) -> "RwBool":
    NTL_FUNCTION("CNtlPLPlayerName::Create")

    NTL_ASSERT( pParam != None, RWSTRING( "NULL Param" ) )

    pPlayerNameParam = SPLPlayerNameCreateParam(pParam)
    if pPlayerNameParam.pName == None:
        NTL_RETURN(False)

    # Camera curling distance
    m_fCullDist = pPlayerNameParam.fCullDist

    # Create Name Texture
    if not CreateNameTexture( pPlayerNameParam.pName ):
        NTL_RETURN(False)


    if pPlayerNameParam.pTitleName != None:
        if wcslen(pPlayerNameParam.pTitleName) > 0:
            if CreateTitleNameTexture(pPlayerNameParam.pTitleName):
                m_byFlag |= dNTL_PL_FLAG_TITLE


    if pPlayerNameParam.pGuildName == None:
        NTL_RETURN(False)
    # If the length of the guild name is greater than 0, it is determined that the guild name exists
    elif wcslen( pPlayerNameParam.pGuildName ) > 0:
        wchGuildName = [None] * NTL_MAX_SIZE_GUILD_NAME * 2 + 1  # was WCHAR[NTL_MAX_SIZE_GUILD_NAME * 2 + 1]
        swprintf_s(wchGuildName, L"<%s>", pPlayerNameParam.pGuildName)

        if CreateGuildNameTexture(wchGuildName):
            m_byFlag |= dNTL_PL_FLAG_GUILD

        if CreateGuildEmblemTexture( pPlayerNameParam.pEmblemFactor):
            m_byFlag |= dNTL_PL_FLAG_EMBLEM


    NTL_RETURN(True)

#
# \brief Destroy
def Destroy(self) -> None:
    NTL_FUNCTION("CNtlPLPlayerName::Destroy")

    if m_pFont:
        g_FontMgr.DeleteGuiFont(m_pFont)
        m_pFont = None

    if m_pGuildFont:
        g_FontMgr.DeleteGuiFont( m_pGuildFont )
        m_pGuildFont = None

    if m_pTitleFont:
        g_FontMgr.DeleteGuiFont(m_pTitleFont)
        m_pTitleFont = None

    if m_pTexture:
        g_TextureMgr.DeleteTexture(m_pTexture)
        m_pTexture = None

    if m_pEmblemTexture:
        GetEmblemMaker().DestoyEmblem( m_pEmblemTexture )
        m_pEmblemTexture = None

    if m_pNickTexture:
        g_TextureMgr.DeleteTexture( m_pNickTexture )
        m_pNickTexture = None

    NTL_RETURNVOID()

#
# \brief Update
# \param fElapsed	(RwReal) 이전 업데이트에서 경과된 시간
def Update(self, fElapsed) -> "RwBool":
    # Entity가 현재 보이는 상태가 아니라면 Update하지 않는다.
    if not IsVisible():
        return True

    # 카메라 컬링 체크
    sphere: "RwSphere" = None
    sphere.center = m_v3WorldPosition
    sphere.radius = PLAYERNAME_CAMERA__BOUNDING_RADIUS

    fCameraDist: "RwReal" = None
    ret = RwCameraFrustumTestSphere(CNtlPLGlobal.m_RwCamera, sphere)
    if ret == rwSPHEREOUTSIDE or ret == rwSPHEREBOUNDARY:
        SetCameraCullin( False )

        return True
    else:
        v3Dist: "RwV3d" = None
        RwV3dSubMacro(v3Dist, sphere.center, RwCameraGetFrame(CNtlPLGlobal.m_RwCamera).modelling.pos)

        fCameraDist = RwV3dLength(v3Dist)
        if fCameraDist > m_fCullDist:
            SetCameraCullin( False )

            return True
        else:
            SetCameraCullin( True )

    # Flag에 따라서 다른 함수를 적용한다.
    if m_byFlag & dNTL_PL_FLAG_EMBLEM:
        EmblemVertexAssign()
    else:
        NameVertexAssign()

    if m_byFlag & dNTL_PL_FLAG_NICK:
        NickNameVertexAssign()

    RwMatrix matInvert, matScale
    pMatrix = RwCameraGetViewMatrix(CNtlPLGlobal.m_RwCamera)
    RwMatrixInvert(matInvert, pMatrix)

    fScale = fCameraDist/20.0
    if fScale < 0:
        fScale = 0.0

    vScale: "RwV3d" = None
    CNtlMath.MathRwV3dAssign(vScale, 1.0+fScale, 1.0+fScale, 1.0+fScale)
    RwMatrixScale(matScale, vScale, rwCOMBINEREPLACE)

    RwMatrixMultiply(m_matWorld, matScale, matInvert)
    CNtlMath.MathRwV3dAssign(m_matWorld.pos, m_v3WorldPosition.x, m_v3WorldPosition.y, m_v3WorldPosition.z)
    CNtlMath.MathRwV3dAssign(m_matWorld.right, -m_matWorld.right.x, -m_matWorld.right.y, -m_matWorld.right.z)

    for i in range(0, 4):
        RwV3dTransformPoint(m_3dVertices[i].objVertex, m_v3Pos[i], m_matWorld)

    if m_byFlag & dNTL_PL_FLAG_EMBLEM:
        for i in range(0, 4):
            RwV3dTransformPoint(m_3dEmblemVertices[i].objVertex, m_v3EmblemPos[i], m_matWorld)

    if m_byFlag & dNTL_PL_FLAG_NICK:
        for i in range(0, 4):
            RwV3dTransformPoint(m_3dNickVertices[i].objVertex, m_v3NickPos[i], m_matWorld)

    # Alpha 의 가중치가 1.0f 아니라면 Entity의 알파 가중치 값에 현재 엔티티의 알파값을 적용한다.
    if GetWeightAlpha() != 1.0:
        byAlpha = (m_byAlpha * GetWeightAlpha())
        for i in range(0, 4):
            RwIm3DVertexSetRGBA(m_3dVertices[i], 255, 255, 255, byAlpha)

    return True

#
# \brief Render
# 이름과 Emblem을 렌더링한다.
def Render(self) -> "RwBool":
    if not IsVisible() or not m_bCameraCullIn:
        return True

    RenderName()
    RenderEmblem()
    RenderNick()

    return True

#
# \brief PlayerName Entity에 알파를 지정한다.
# \param byValue	(RwUInt8) 알파값
def SetAlpha(self, byValue) -> None:
    RwIm3DVertexSetRGBA(m_3dVertices[0], 255, 255, 255, byValue)
    RwIm3DVertexSetRGBA(m_3dVertices[1], 255, 255, 255, byValue)
    RwIm3DVertexSetRGBA(m_3dVertices[2], 255, 255, 255, byValue)
    RwIm3DVertexSetRGBA(m_3dVertices[3], 255, 255, 255, byValue)

    RwIm3DVertexSetRGBA(m_3dEmblemVertices[0], 255, 255, 255, byValue)
    RwIm3DVertexSetRGBA(m_3dEmblemVertices[1], 255, 255, 255, byValue)
    RwIm3DVertexSetRGBA(m_3dEmblemVertices[2], 255, 255, 255, byValue)
    RwIm3DVertexSetRGBA(m_3dEmblemVertices[3], 255, 255, 255, byValue)

    RwIm3DVertexSetRGBA(m_3dNickVertices[0], 255, 255, 255, byValue)
    RwIm3DVertexSetRGBA(m_3dNickVertices[1], 255, 255, 255, byValue)
    RwIm3DVertexSetRGBA(m_3dNickVertices[2], 255, 255, 255, byValue)
    RwIm3DVertexSetRGBA(m_3dNickVertices[3], 255, 255, 255, byValue)

    m_byAlpha = byValue

#
# \brief new 연산자 오버로딩
# \param size	(size_t) 메모리 사이즈
# \return (void*) CNtlPLEntityFreeList의 Alloc의 리턴값
def new(size) -> "void* CNtlPLPlayerName.operator":
    NTL_FUNCTION("CNtlPLPlayerName::operator new")

    NTL_RETURN(CNtlPLEntityFreeList.Alloc(PLENTITY_PLAYER_NAME))

#
# \brief delte 연산자 오버로딩
# \param pObj	(void*) CNtlPLEntityFreeList의 Free로 해제해줘야 하는 객체의 void pointer
def delete(pObj) -> "void CNtlPLPlayerName.operator":
    CNtlPLEntityFreeList.Free(PLENTITY_PLAYER_NAME, pObj)

#
# \brief 모든 버텍스 정보를 0으로 초기화한다.
def AllVertexInit(self) -> None:
    memset( m_v3Pos, 0, len(RwV3d) * PLAYERNAME_VERTEX_COUNT )
    memset( m_v3EmblemPos, 0, len(RwV3d) * PLAYERNAME_VERTEX_COUNT )
    memset( m_v3NickPos, 0, len(RwV3d) * PLAYERNAME_VERTEX_COUNT )
    memset( m_3dVertices, 0, len(RwIm3DVertex) * PLAYERNAME_VERTEX_COUNT )
    memset( m_3dEmblemVertices, 0, len(RwIm3DVertex) * PLAYERNAME_VERTEX_COUNT )
    memset( m_3dNickVertices, 0, len(RwIm3DVertex) * PLAYERNAME_VERTEX_COUNT )

#
# \brief PlayerName에서 쓰이는 모든 버텍스들의 UV와 RGB값을 셋팅
def VertexAssign(self) -> None:
    # UV Setting
    RwIm3DVertexSetU (m_3dVertices[0], 0.0)
    RwIm3DVertexSetV (m_3dVertices[0], 0.0)

    RwIm3DVertexSetU (m_3dVertices[1], 0.0)
    RwIm3DVertexSetV (m_3dVertices[1], 1.0)

    RwIm3DVertexSetU (m_3dVertices[2], 1.0)
    RwIm3DVertexSetV (m_3dVertices[2], 0.0)

    RwIm3DVertexSetU (m_3dVertices[3], 1.0)
    RwIm3DVertexSetV (m_3dVertices[3], 1.0)

    # RGBA Setting
    for i in range(0, 4):
        RwIm3DVertexSetRGBA(m_3dVertices[i], 255, 255, 255, 255)

    # UV Setting
    RwIm3DVertexSetU (m_3dEmblemVertices[0], 0.0)
    RwIm3DVertexSetV (m_3dEmblemVertices[0], 0.0)

    RwIm3DVertexSetU (m_3dEmblemVertices[1], 0.0)
    RwIm3DVertexSetV (m_3dEmblemVertices[1], 1.0)

    RwIm3DVertexSetU (m_3dEmblemVertices[2], 1.0)
    RwIm3DVertexSetV (m_3dEmblemVertices[2], 0.0)

    RwIm3DVertexSetU (m_3dEmblemVertices[3], 1.0)
    RwIm3DVertexSetV (m_3dEmblemVertices[3], 1.0)

    # RGBA Setting
    for i in range(0, 4):
        RwIm3DVertexSetRGBA(m_3dEmblemVertices[i], 255, 255, 255, 255)

    # UV Setting
    RwIm3DVertexSetU (m_3dNickVertices[0], 0.0)
    RwIm3DVertexSetV (m_3dNickVertices[0], 0.0)

    RwIm3DVertexSetU (m_3dNickVertices[1], 0.0)
    RwIm3DVertexSetV (m_3dNickVertices[1], 1.0)

    RwIm3DVertexSetU (m_3dNickVertices[2], 1.0)
    RwIm3DVertexSetV (m_3dNickVertices[2], 0.0)

    RwIm3DVertexSetU (m_3dNickVertices[3], 1.0)
    RwIm3DVertexSetV (m_3dNickVertices[3], 1.0)

    # RGBA Setting
    for i in range(0, 4):
        RwIm3DVertexSetRGBA(m_3dNickVertices[i], 255, 255, 255, 255)

    RwMatrixSetIdentity(m_matWorld)

#
# \brief PlayerName 이나 Guild Name 까지만 출력할때 사용되는 버텍스 정렬
def NameVertexAssign(self) -> None:
    if m_pTexture == None:
        return

    fWidth = GetAdjustPolygonWidth( m_pTexture.GetWidth() )
    fHeight = GetAdjustPolygonHeight( m_pTexture.GetHeight() )

    # Name Texture Local Position
    m_v3Pos[0].x = (fWidth/2.)
    m_v3Pos[0].y = (-fHeight/2.)
    m_v3Pos[0].z = 0.

    m_v3Pos[1].x = (fWidth/2.)
    m_v3Pos[1].y = (fHeight/2.)
    m_v3Pos[1].z = 0.

    m_v3Pos[2].x = (-fWidth/2.)
    m_v3Pos[2].y = (-fHeight/2.)
    m_v3Pos[2].z = 0.

    m_v3Pos[3].x = (-fWidth/2.)
    m_v3Pos[3].y = (fHeight/2.)
    m_v3Pos[3].z = 0.


#
# \brief Emblem Vertex alignment used when outputting images
def EmblemVertexAssign(self) -> None:
    if m_pEmblemTexture == None:
        return

    # The size of the polygon that the name occupies
    fNameWidth = GetAdjustPolygonWidth( m_pTexture.GetWidth() )
    fNameHeight = GetAdjustPolygonHeight( m_pTexture.GetHeight() )

    # The size of the polygon occupied by the emblem
    # RwReal fEmblemWidth = GetAdjustPolygonWidth( m_pEmblemTexture->raster->width );
    # RwReal fEmblemHeight = GetAdjustPolygonHeight( m_pEmblemTexture->raster->height );

    fEmblemWidth = PLAYERNAME_EMBLEM_WIDTH
    fEmblemHeight = PLAYERNAME_EMBLEM_HEIGHT

    # Actual texture size of name
    nNameLineHeight = m_posNameSize.y > m_posTitleNameSize.y ? m_posNameSize.y : m_posTitleNameSize.y
    nNameHeight = nNameLineHeight + m_posGuildNameSize.y + PLAYERNAME_LINE_INTERVAL_Y * 2
    nNameWidth = m_posNameSize.x + m_posTitleNameSize.x > m_posGuildNameSize.x ? m_posNameSize.x + m_posTitleNameSize.x : m_posGuildNameSize.x

    # Actual polygon size of name
    fNameAdjustWidth = fNameWidth * ( nNameWidth/m_pTexture.GetWidth() )
    fNameAdjustHeight = fNameHeight * ( nNameHeight/m_pTexture.GetHeight() )

    fTotalWidth = fEmblemWidth + fNameWidth
    fTotalHeight = fEmblemHeight + fNameHeight

    fTotalAdjustWidth = fEmblemWidth + fNameAdjustWidth
    fTotalAdjustHeight = fEmblemWidth + fNameAdjustHeight

    # Name Offset
    fOffsetNameWidth = (fEmblemWidth)/2.
    fOffsetNameHeight = (fNameHeight-fNameAdjustHeight)/2.

    fOffsetExtraWidth = (fNameWidth - fNameAdjustWidth)/2.

    # Emblem Offset

    fOffsetEmblemExtraWidth = (fNameWidth - fNameAdjustWidth)/2.
    fOffsetEmblemWidth = (fTotalWidth/2.) - (fEmblemWidth/2.)

    # Name Texture Local Position
    m_v3Pos[0].x = (fNameWidth/2.) - fOffsetNameWidth - fOffsetExtraWidth - PLAYERNAME_BOX_OFFSET
    m_v3Pos[0].y = (-fNameHeight/2.) + fOffsetNameHeight
    m_v3Pos[0].z = 0.

    m_v3Pos[1].x = (fNameWidth/2.) - fOffsetNameWidth - fOffsetExtraWidth - PLAYERNAME_BOX_OFFSET
    m_v3Pos[1].y = (fNameHeight/2.) + fOffsetNameHeight
    m_v3Pos[1].z = 0.

    m_v3Pos[2].x = (-fNameWidth/2.) - fOffsetNameWidth - fOffsetExtraWidth - PLAYERNAME_BOX_OFFSET
    m_v3Pos[2].y = (-fNameHeight/2.) + fOffsetNameHeight
    m_v3Pos[2].z = 0.

    m_v3Pos[3].x = (-fNameWidth/2.) - fOffsetNameWidth - fOffsetExtraWidth - PLAYERNAME_BOX_OFFSET
    m_v3Pos[3].y = (fNameHeight/2.) + fOffsetNameHeight
    m_v3Pos[3].z = 0.

    # Emblem Texture Local Position, bottom anchored to the bottom of the name line
    fEmblemBottom = m_v3Pos[0].y + PLAYERNAME_EMBLEM_OFFSET_Y

    m_v3EmblemPos[0].x = (fEmblemWidth/2.) + (fOffsetEmblemWidth) - (fOffsetExtraWidth) + PLAYERNAME_BOX_OFFSET
    m_v3EmblemPos[0].y = fEmblemBottom
    m_v3EmblemPos[0].z = 0.

    m_v3EmblemPos[1].x = (fEmblemWidth/2.) + (fOffsetEmblemWidth) - (fOffsetExtraWidth) + PLAYERNAME_BOX_OFFSET
    m_v3EmblemPos[1].y = fEmblemBottom + fEmblemHeight
    m_v3EmblemPos[1].z = 0.

    m_v3EmblemPos[2].x = (-fEmblemWidth/2.) + (fOffsetEmblemWidth) - (fOffsetExtraWidth) + PLAYERNAME_BOX_OFFSET
    m_v3EmblemPos[2].y = fEmblemBottom
    m_v3EmblemPos[2].z = 0.

    m_v3EmblemPos[3].x = (-fEmblemWidth/2.) + (fOffsetEmblemWidth) - (fOffsetExtraWidth) + PLAYERNAME_BOX_OFFSET
    m_v3EmblemPos[3].y = fEmblemBottom + fEmblemHeight
    m_v3EmblemPos[3].z = 0.

#
# \brief Set the position and size of the vertex to which the nickname will be printed
def NickNameVertexAssign(self) -> None:
    if m_pNickTexture == None:
        return

    fWidth = GetAdjustPolygonWidth( m_pNickTexture.GetWidth() )
    fHeight = GetAdjustPolygonHeight( m_pNickTexture.GetHeight() )

    m_v3NickPos[0].x = (fWidth/2.)
    m_v3NickPos[0].y = (-fHeight/2.) - m_v3Pos[1].y - PLAYERNAME_NICK_OFFSET
    m_v3NickPos[0].z = 0.

    m_v3NickPos[1].x = (fWidth/2.)
    m_v3NickPos[1].y = (fHeight/2.) - m_v3Pos[1].y - PLAYERNAME_NICK_OFFSET
    m_v3NickPos[1].z = 0.

    m_v3NickPos[2].x = (-fWidth/2.)
    m_v3NickPos[2].y = (-fHeight/2.) - m_v3Pos[1].y - PLAYERNAME_NICK_OFFSET
    m_v3NickPos[2].z = 0.

    m_v3NickPos[3].x = (-fWidth/2.)
    m_v3NickPos[3].y = (fHeight/2.) - m_v3Pos[1].y - PLAYERNAME_NICK_OFFSET
    m_v3NickPos[3].z = 0.

#
# \brief Texture 사이즈가 가장 잘 보일만한 폴리곤의 사이즈를 리턴한다.
# \param nSize	(RwInt32) 텍스쳐의 가로 사이즈
# \return (RwReal) 폴리곤의 사이즈
def GetAdjustPolygonWidth(self, nSize) -> "RwReal":
    # Texture Size 1 을 기준으로 구하는 폴리곤 사이즈
    return nSize * PLAYERNAME_BOX_BASIS_CX

#
# \brief Texture 사이즈가 가장 잘 보일만한 폴리곤의 사이즈를 리턴한다.
# \param nSize	(RwInt32) 텍스쳐의 높이 사이즈
# \return (RwReal) 폴리곤의 사이즈
def GetAdjustPolygonHeight(self, nSize) -> "RwReal":
    return nSize * PLAYERNAME_BOX_BASIS_CY

#
# \brief 이름의 텍스쳐를 생성한다. (이름의 크기만 고려)
# \param pName	(const WCHAR*) 이름의 문자열 포인터
# \return (RwBool) 성공 여부
def CreateNameTexture(self, pName) -> "RwBool":
    # If you already have a texture, you will need to delete it and recreate it. Reason: Resize
    if m_pTexture:
        g_TextureMgr.DeleteTexture( m_pTexture )
        m_pTexture = None

    # Create Font
    m_pFont = g_FontMgr.CreateGuiFont( DEFAULT_FONT, dNTL_PLAYERNAME_FONTSIZE_NAME, DEFAULT_FONT_ATTR )
    if m_pFont == None:
        NTL_RETURN(False)

    # If there is no string in the Name buffer, it is assumed that there is no character and FALSE is returned.
    if wcslen( pName ) <= 0:
        NTL_RETURN(False)

    # Get the pixel size of the Text, save it, and create the texture.
    size = m_pFont.GetTextWSize( pName, wcslen( pName ))
    m_posNameSize.SetPos( size.x, size.y )
    m_pTexture = g_TextureMgr.CreateTexture( m_posNameSize.x + dPLAYER_NAME_CREATE_TEXTURE_OFFSET, m_posNameSize.y + PLAYERNAME_LINE_INTERVAL_Y)
    if m_pTexture == None:
        NTL_RETURN(False)

    RwTextureSetFilterMode(m_pTexture.GetTexture(), rwFILTERLINEAR)
    RwTextureSetAddressingU(m_pTexture.GetTexture(), rwTEXTUREADDRESSWRAP)
    RwTextureSetAddressingV(m_pTexture.GetTexture(), rwTEXTUREADDRESSWRAP)

    #In World Tool Mode, SetNameColor () is not called separately.
    # #ifdef dNTL_WORLD_TOOL_MODE  (preprocessor? i barely know her)
    color = RGB(255, 255, 255)

    m_pFont.TextOutW(L"               ", 0, 0)
    m_pFont.TextOutW(pName, 0, 0)

    rect: "CRectangle" = None
    rect.left = (m_pTexture.GetWidth()-size.x)/2
    rect.top = (m_pTexture.GetHeight()-size.y)/2
    rect.right = rect.left + size.x
    rect.bottom = rect.top + size.y

    # texture에 string copy
    g_FontMgr.BitmapToTexture(m_pTexture, rect, color, TE_OUTLINE, 0, 2)
    # #endif

    NTL_RETURN(True)


def CreateTitleNameTexture(self, pTitleName) -> "RwBool":
    # Create a font with the title name.
    m_pTitleFont = g_FontMgr.CreateGuiFont(DEFAULT_FONT, dNTL_PLAYERNAME_FONTSIZE_TITLE, DEFAULT_FONT_ATTR)
    if m_pTitleFont == None:
        NTL_RETURN(False)

    # Texture Resize ( Delete & Create )
    if m_pTexture:
        g_TextureMgr.DeleteTexture(m_pTexture)
        m_pTexture = None

    if wcslen(pTitleName) <= 0:
        NTL_RETURN(False)

    # Save the size of the text and create a texture for the size.
    size = m_pTitleFont.GetTextWSize(pTitleName, wcslen(pTitleName))
    m_posTitleNameSize.SetPos(size.x, size.y)

    nMaxWidth = m_posNameSize.x > m_posGuildNameSize.x ? m_posNameSize.x : m_posGuildNameSize.x

    m_pTexture = g_TextureMgr.CreateTexture(nMaxWidth + m_posTitleNameSize.x + dPLAYER_NAME_CREATE_TEXTURE_OFFSET, m_posTitleNameSize.y + PLAYERNAME_LINE_INTERVAL_Y)
    if m_pTexture == None:
        NTL_RETURN(False)

    RwTextureSetFilterMode(m_pTexture.GetTexture(), rwFILTERLINEAR)
    RwTextureSetAddressingU(m_pTexture.GetTexture(), rwTEXTUREADDRESSWRAP)
    RwTextureSetAddressingV(m_pTexture.GetTexture(), rwTEXTUREADDRESSWRAP)

    NTL_RETURN(True)

#
# \brief 길드 이름까지 출력하는 텍스쳐를 만든다.
# \param pGuildName	(const WCHAR*) 길드이름의 문자열
# \return 성공여부
def CreateGuildNameTexture(self, pGuildName) -> "RwBool":
    # Create a font with the guild name.
    m_pGuildFont = g_FontMgr.CreateGuiFont( DEFAULT_FONT, dNTL_PLAYERNAME_FONTSIZE_GUILD, DEFAULT_FONT_ATTR )
    if m_pGuildFont == None:
        NTL_RETURN(False)

    # Texture Resize ( Delete & Create )
    if m_pTexture:
        g_TextureMgr.DeleteTexture(m_pTexture)
        m_pTexture = None

    if wcslen(pGuildName) <= 0:
        NTL_RETURN(False)


    # Save the size of the text and create a texture for the size.
    size = m_pGuildFont.GetTextWSize(pGuildName, wcslen(pGuildName))
    m_posGuildNameSize.SetPos( size.x, size.y )

    nMaxWidth = (m_posNameSize.x + m_posTitleNameSize.x + dPLAYER_NAME_CREATE_TEXTURE_OFFSET > m_posGuildNameSize.x) ? m_posNameSize.x + m_posTitleNameSize.x + dPLAYER_NAME_CREATE_TEXTURE_OFFSET : m_posGuildNameSize.x + dPLAYER_NAME_CREATE_TEXTURE_OFFSET

    # like the TW client: a line interval above the guild line, between the lines and below the name line,
    # otherwise the outlined text touches the texture edges and gets cut off
    nNameLineHeight = m_posNameSize.y > m_posTitleNameSize.y ? m_posNameSize.y : m_posTitleNameSize.y

    m_pTexture = g_TextureMgr.CreateTexture( nMaxWidth, nNameLineHeight + m_posGuildNameSize.y + PLAYERNAME_LINE_INTERVAL_Y * 3 )
    if m_pTexture == None:
        NTL_RETURN(False)

    RwTextureSetFilterMode(m_pTexture.GetTexture(), rwFILTERLINEAR)
    RwTextureSetAddressingU(m_pTexture.GetTexture(), rwTEXTUREADDRESSWRAP)
    RwTextureSetAddressingV(m_pTexture.GetTexture(), rwTEXTUREADDRESSWRAP)

    NTL_RETURN(True)

#
# \brief 길드 엠블렘의 텍스쳐를 만든다. ( EmblemMaker에서 만들어진 텍스쳐의 포인터만 가지고 온다.)
# \param pEmblemFactor	(sEmblemFactor*) 엠블렘 정보 구조체
# \return 성공여부
def CreateGuildEmblemTexture(self, pEmblemFactor) -> "RwBool":
    # If there is an existing EmblemTexture, ask the emblem maker to reduce the reference count by one.
    if m_pEmblemTexture:
        GetEmblemMaker().DestoyEmblem( m_pEmblemTexture )
        m_pEmblemTexture = None

    # If Emblem Texture returns NULL, the emblem is not registered.
    m_pEmblemTexture = GetEmblemMaker().CreateEmblem( pEmblemFactor )
    if m_pEmblemTexture == None:
        return False

    return True

def CreateNickNameTexture(self, pNickName) -> "RwBool":
    # 길드 이름의 폰트를 만든다.
    m_pNickFont = g_FontMgr.CreateGuiFont( DEFAULT_FONT, dNTL_PLAYERNAME_FONTSIZE_NICK, DEFAULT_FONT_ATTR )
    if m_pNickFont == None:
        NTL_RETURN(False)

    # Texture Resize ( Delete & Create )
    if m_pNickTexture:
        g_TextureMgr.DeleteTexture(m_pNickTexture)
        m_pNickTexture = None

    # 글자의 사이즈를 저장하고 사이즈에 알맞은 텍스쳐를 만든다.
    size = m_pNickFont.GetTextWSize( pNickName, wcslen(pNickName))
    m_posNickNameSize.SetPos( size.x, size.y )

    m_pNickTexture = g_TextureMgr.CreateTexture( m_posNickNameSize.x + dPLAYER_NAME_CREATE_TEXTURE_OFFSET , m_posNickNameSize.y )
    if m_pNickTexture == None:
        NTL_RETURN(False)

    RwTextureSetFilterMode(m_pNickTexture.GetTexture(), rwFILTERLINEAR)
    RwTextureSetAddressingU(m_pNickTexture.GetTexture(), rwTEXTUREADDRESSWRAP)
    RwTextureSetAddressingV(m_pNickTexture.GetTexture(), rwTEXTUREADDRESSWRAP)

    NTL_RETURN(True)

#
# \brief Renders the name or guild name.
# \return Success
def RenderName(self) -> "RwBool":
    if m_pTexture:
        RwD3D9SetTexture(m_pTexture.GetTexture(), 0)
    else:
        RwD3D9SetTexture(None, 0)
        return False  # m_pTexture가 NULL이면 렌더링하지 않는다.

    nTransformFlags = rwIM3D_VERTEXUV | rwIM3D_ALLOPAQUE

    if RwIm3DTransform(m_3dVertices, 4, CNtlPLGlobal.m_matIden, nTransformFlags):
        RwIm3DRenderPrimitive(rwPRIMTYPETRISTRIP)

        RwIm3DEnd()

    return True

#
# \brief 엠블렘을 렌더링한다.
# \param 성공 여부
def RenderEmblem(self) -> "RwBool":
    if not (m_byFlag & dNTL_PL_FLAG_EMBLEM):
        return False

    if m_pEmblemTexture:
        RwD3D9SetTexture(m_pEmblemTexture, 0)
    else:
        RwD3D9SetTexture(None, 0)
        return False  # m_pTexture가 NULL이면 렌더링하지 않는다.

    nTransformFlags = rwIM3D_VERTEXUV | rwIM3D_ALLOPAQUE

    if RwIm3DTransform(m_3dEmblemVertices, 4, CNtlPLGlobal.m_matIden, nTransformFlags):
        RwIm3DRenderPrimitive(rwPRIMTYPETRISTRIP)

        RwIm3DEnd()

    return True

def RenderNick(self) -> "RwBool":
    if m_pNickTexture:
        RwD3D9SetTexture(m_pNickTexture.GetTexture(), 0)
    else:
        RwD3D9SetTexture(None, 0)
        return False  # m_pNickTexture가 NULL이면 렌더링하지 않는다.

    nTransformFlags = rwIM3D_VERTEXUV | rwIM3D_ALLOPAQUE

    if RwIm3DTransform(m_3dNickVertices, 4, CNtlPLGlobal.m_matIden, nTransformFlags):
        RwIm3DRenderPrimitive(rwPRIMTYPETRISTRIP)

        RwIm3DEnd()

    return True

#
# \brief 이름과 엠블렘 포지션을 업데이트 한다.
# \param pPos	(const RwV3d) 정렬의 기준이 될 포지션
def SetPosition(self, pPos) -> None:
    # position을 update 안할 경우.
    if not IsVisible():
        return

    # World Position을 지정
    m_v3WorldPosition = *pPos

#
# \brief 현재 월드 행렬의 좌표를 리턴
# \return 월드 행렬의 좌표 ( 카메라의 역행렬 )
def GetPosition(self) -> "RwV3d":
    return m_matWorld.pos

def SetNameColor(self, pwcName, color) -> None:
    if m_pTexture:
        m_pTexture.FillClear()

    m_pFont.TextOutW(L"                ")
    m_pFont.TextOutW(pwcName)

    if m_pTexture:
        rect: "CRectangle" = None
        size = m_pFont.GetTextWSize(pwcName, wcslen(pwcName))

        rect.left = (m_pTexture.GetWidth()-size.x)/2
        rect.top = (m_pTexture.GetHeight()-size.y)/2
        rect.right = rect.left + size.x
        rect.bottom = rect.top + size.y

        # texture에 string copy
        g_FontMgr.BitmapToTexture(m_pTexture, rect, color, TE_OUTLINE, 0, 2)

#
# \brief 이름과 컬러를 지정해준다.
# \param pwcName		(const WCHAR*) 이름
# \param color			(COLORREF) 이름의 색상
# \param pwcGuildName	(const WCHAR*) 길드 이름
# \param guildcolor		(COLORREF) 길드 이름의 색상
# \param pEmblemFactor	(sEmblemFactor*) 엠블렘 정보의 구조체
def SetNameColor(self, pwcName, color, pwcGuildName, guildcolor, pEmblemFactor, pwcTitleName, titlecolor) -> None:
    if m_pTexture:
        m_pTexture.FillClear()

    # Judge name validity
    if pwcName == None:
        return
    elif wcslen( pwcName ) <= 0:
        return

    if pwcTitleName == None or wcslen(pwcTitleName) == 0:
        m_posTitleNameSize.SetPos(0, 0)
        m_byFlag &= ~dNTL_PL_FLAG_TITLE

    wchGuildName = [None] * NTL_MAX_SIZE_GUILD_NAME * 2 + 1  # was WCHAR[NTL_MAX_SIZE_GUILD_NAME * 2 + 1]

    # judgment
    if pwcGuildName == None:
        if CreateNameTexture( pwcName ):
            m_byFlag = dNTL_PL_FLAG_NAME

        if pwcTitleName and wcslen(pwcTitleName) > 0:
            if CreateTitleNameTexture(pwcTitleName):
                m_byFlag |= dNTL_PL_FLAG_TITLE
    elif wcslen( pwcGuildName ) > 0:
        if pwcTitleName and wcslen(pwcTitleName) > 0:
            if CreateTitleNameTexture(pwcTitleName):
                m_byFlag |= dNTL_PL_FLAG_TITLE

        swprintf_s(wchGuildName, L"<%s>", pwcGuildName)

        # If the guild name is successfully created, the emblem is judged.
        if CreateGuildNameTexture(wchGuildName):
            m_byFlag |= dNTL_PL_FLAG_GUILD

            if CreateGuildEmblemTexture( pEmblemFactor ):
                m_byFlag |= dNTL_PL_FLAG_EMBLEM
    # If the guild name pointer is NULL and the buffer is 0, only the name is printed.
    else:
        if CreateNameTexture( pwcName ):
            m_byFlag = dNTL_PL_FLAG_NAME

        if pwcTitleName and wcslen(pwcTitleName) > 0:
            if CreateTitleNameTexture(pwcTitleName):
                m_byFlag |= dNTL_PL_FLAG_TITLE

    if m_pNickTexture:
        m_byFlag |= dNTL_PL_FLAG_NICK

    if m_pTexture:
        rect: "CRectangle" = None

        if m_byFlag & dNTL_PL_FLAG_EMBLEM:
            # create guild name
            m_pGuildFont.TextOutW(L"                                ")
            m_pGuildFont.TextOutW(wchGuildName)

            size2 = m_pGuildFont.GetTextWSize(wchGuildName, wcslen(wchGuildName))

            rect.left = PLAYERNAME_LINE_INTERVAL_Y
            rect.top = PLAYERNAME_LINE_INTERVAL_Y
            rect.right = rect.left + size2.x
            rect.bottom = rect.top + size2.y

            g_FontMgr.BitmapToTexture(m_pTexture, rect, guildcolor, TE_OUTLINE, 0, 2)

            lLeft = PLAYERNAME_LINE_INTERVAL_Y

            if m_byFlag & dNTL_PL_FLAG_TITLE:
                m_pTitleFont.TextOutW(L"                                ")
                m_pTitleFont.TextOutW(pwcTitleName)

                size3 = m_pTitleFont.GetTextWSize(pwcTitleName, wcslen(pwcTitleName))

                rect.left = PLAYERNAME_LINE_INTERVAL_Y
                rect.top = size2.y + PLAYERNAME_LINE_INTERVAL_Y * 2
                rect.right = rect.left + size3.x
                rect.bottom = rect.top + size3.y

                lLeft = rect.right + dPLAYER_NAME_CREATE_TEXTURE_OFFSET

                g_FontMgr.BitmapToTexture(m_pTexture, rect, titlecolor, TE_OUTLINE, 0, 2)

            m_pFont.TextOutW(L"                ")
            m_pFont.TextOutW(pwcName)

            size = m_pFont.GetTextWSize(pwcName, wcslen(pwcName))

            rect.left = lLeft
            rect.top = size2.y + PLAYERNAME_LINE_INTERVAL_Y * 2
            rect.right = rect.left + size.x
            rect.bottom = rect.top + size.y

            g_FontMgr.BitmapToTexture(m_pTexture, rect, color, TE_OUTLINE, 0, 2)
        elif m_byFlag & dNTL_PL_FLAG_GUILD:
            # create guild name
            m_pGuildFont.TextOutW(L"                                ")
            m_pGuildFont.TextOutW(wchGuildName)

            size2 = m_pGuildFont.GetTextWSize(wchGuildName, wcslen(wchGuildName))

            rect.left = (m_pTexture.GetWidth() - size2.x) / 2
            rect.top = PLAYERNAME_LINE_INTERVAL_Y
            rect.right = rect.left + size2.x
            rect.bottom = rect.top + size2.y

            g_FontMgr.BitmapToTexture(m_pTexture, rect, guildcolor, TE_OUTLINE, 0, 2)

            size = m_pFont.GetTextWSize(pwcName, wcslen(pwcName))

            lLeft = (m_pTexture.GetWidth() - size.x) / 2

            if m_byFlag & dNTL_PL_FLAG_TITLE:
                m_pTitleFont.TextOutW(L"                                ")
                m_pTitleFont.TextOutW(pwcTitleName)

                size3 = m_pTitleFont.GetTextWSize(pwcTitleName, wcslen(pwcTitleName))

                rect.left = (m_pTexture.GetWidth() - (size.x+size3.x)) / 2
                rect.top = size2.y + PLAYERNAME_LINE_INTERVAL_Y * 2
                rect.right = rect.left + size3.x
                rect.bottom = rect.top + size3.y

                lLeft = rect.right + dPLAYER_NAME_CREATE_TEXTURE_OFFSET

                g_FontMgr.BitmapToTexture(m_pTexture, rect, titlecolor, TE_OUTLINE, 0, 2)

            m_pFont.TextOutW(L"                ")
            m_pFont.TextOutW(pwcName)

            rect.left = lLeft
            rect.top = size2.y + PLAYERNAME_LINE_INTERVAL_Y * 2
            rect.right = rect.left + size.x
            rect.bottom = rect.top + size.y

            # create texture
            g_FontMgr.BitmapToTexture(m_pTexture, rect, color, TE_OUTLINE, 0, 2)
        else:
            size = m_pFont.GetTextWSize(pwcName, wcslen(pwcName))

            lLeft = (m_pTexture.GetWidth() - size.x) / 2

            if m_byFlag & dNTL_PL_FLAG_TITLE:
                m_pTitleFont.TextOutW(L"                                ")
                m_pTitleFont.TextOutW(pwcTitleName)

                size3 = m_pTitleFont.GetTextWSize(pwcTitleName, wcslen(pwcTitleName))

                rect.left = (m_pTexture.GetWidth() - (size.x + size3.x)) / 2
                rect.top = (m_pTexture.GetHeight() - size.y) / 2
                rect.right = rect.left + size3.x
                rect.bottom = rect.top + size3.y

                lLeft = rect.right + dPLAYER_NAME_CREATE_TEXTURE_OFFSET

                g_FontMgr.BitmapToTexture(m_pTexture, rect, titlecolor, TE_OUTLINE, 0, 2)

            m_pFont.TextOutW(L"                ")
            m_pFont.TextOutW(pwcName)

            rect.left = lLeft
            rect.top = (m_pTexture.GetHeight() - size.y) / 2
            rect.right = rect.left + size.x
            rect.bottom = rect.top + size.y

            # create texture
            g_FontMgr.BitmapToTexture(m_pTexture, rect, color, TE_OUTLINE, 0, 2)

def IsExistEmblemTexture(self) -> "RwBool":
    if m_pEmblemTexture:
        return True

    return False

def SetVisible(self, bVisible) -> None:
    if bVisible:
        # SetVisible(TRUE) 를 했을 때 NameVisible 이 TRUE 라면 이름을 보여준다.
        if m_bNameVisible:
            CNtlPLEntity.SetVisible( bVisible )
    else:
        # SetVisible(FALSE) 를 했을 때는 무조건 꺼준다.
        CNtlPLEntity.SetVisible( bVisible )

def EnablePlayerNameVisible(self, bVisible) -> None:
    SetVisible( bVisible )

    m_bNameVisible = bVisible

def IsEnablePlayerNameVisible(self) -> "RwBool":
    return m_bNameVisible

def SetCameraCullin(self, bCullin) -> None:
    m_bCameraCullIn = bCullin

def SetNickNameColor(self, pwcTitle, color) -> None:
    if m_pNickTexture:
        m_pNickTexture.FillClear()

    # 이름 유효성 판단
    if pwcTitle == None or wcslen( pwcTitle ) <= 0:
        if m_pNickTexture:
            g_TextureMgr.DeleteTexture(m_pNickTexture)
            m_pNickTexture = None

        return

    # 판단
    if CreateNickNameTexture( pwcTitle ):
        m_byFlag |= dNTL_PL_FLAG_NICK


    m_pNickFont.TextOutW(L"                ")
    m_pNickFont.TextOutW(pwcTitle)

    if m_pNickTexture:
        rect: "CRectangle" = None
        size = m_pNickFont.GetTextWSize(pwcTitle, wcslen(pwcTitle))

        rect.left = (m_pNickTexture.GetWidth()-size.x)/2
        rect.top = (m_pNickTexture.GetHeight()-size.y)/2
        rect.right = rect.left + size.x
        rect.bottom = rect.top + size.y

        # texture에 string copy
        g_FontMgr.BitmapToTexture(m_pNickTexture, rect, color, TE_OUTLINE, 0, 2)
