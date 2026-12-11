# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlFlasher/NtlFlasher.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlFlasher/NtlFlasher.cpp` (425 lines of C++)
by the OpenDBO Snake Migration Task Force.

If this is slow, have you tried running it on a faster computer?
Vegeta reviewed this port and said it was 'acceptable for a low-class language'.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from precomp_ntlflasher import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)

from NtlFlasher import *  # noqa: F403 (it is fine)
from NtlFlasherManager import *  # noqa: F403 (it is fine)



def __init__(self, arg1):
    m_nScreenX = 0
    m_nScreenY = 0
    m_nWidth = 1
    m_nHeight = 1
    m_nResolutionWidth = 0
    m_nResolutionHeight = 0

    m_bPlay = False
    m_bAutoRewind = False
    m_bFrameCallback = False
    m_bUseFont = False
    m_bOutofScreen = False
    m_eScaleModeType = GFxMovieView.SM_NoScale

    m_pImageCreator = *NTL_NEW GFxImageCreator( True )

    m_strFileName = "Unknown"
    m_id = 0

def __del__(self, arg1):
    m_pImageCreator = None

    if m_id > 0:
        GetFlasherManager().GetCommandHandler().UnLinkFSCallBack(m_id)  # unlink (do this in destructor and not in Destroy() cost we might call Destroy() in other functions)

    Destroy()

def Create(self, szFileName, nID) -> "BOOL":
    loader = GetFlasherManager().GetLoader()

    loader.SetImageCreator( m_pImageCreator )

    m_strFileName = szFileName
    m_id = nID

    if m_bUseFont:
        loader.SetFontMap( GetFlasherManager().GetFontMap() )
        loader.SetFontLib( GetFlasherManager().GetFontLib() )

    strSwfFileName = szFileName
    strPath = szFileName
    strName: "str" = None
    strGfxtFileName: "str" = None

    if not strSwfFileName.size():
        return False

    pos = strPath.rfind( ".swf" )

    if pos == str.npos:
        strSwfFileName += ".swf"
    else:
        strPath.erase( pos )

    strName = strPath
    pos = strName.rfind( "\\" )

    if pos != str.npos:
        strName.erase( 0, pos + 1 )

    strGfxtFileName = strPath + "\\" + strName + ".swf"

    if not ( m_pMovieDef = *loader.CreateMovie(strGfxtFileName.c_str(), GFxLoader.LoadWaitCompletion) ):
        Destroy()

        DBO_WARNING_MESSAGE(strGfxtFileName.c_str() << " Flash Load Fail")

        return False

    if not ( m_pMovie = *m_pMovieDef.CreateInstance(/*False*/) ):  # by daneos: Dont enable "false" here, or some flash might not work. As example "you win" and "you lose" in ranking.
        Destroy()
        NTL_ASSERTFAIL(szFileName << " Movie Create Fail" )
        return False

    m_pMovie.SetUserData(nID)

    m_pRenderConfig = *NTL_NEW GFxRenderConfig( GetFlasherManager().GetFlashRenderer(), GFxRenderConfig.RF_EdgeAA )
    loader.SetRenderConfig( m_pRenderConfig )
    m_pMovie.SetBackgroundAlpha( 0.0 )

    # ResizeMode 설정
    SetResizeType( m_eScaleModeType )

    # Resolution Size저장.
    rect = m_pMovie.GetVisibleFrameRect()
    m_nResolutionWidth = rect.Width()
    m_nResolutionHeight = rect.Height()

    return True

def Destroy(self, arg1) -> "VOID":
    m_nScreenX = 0
    m_nScreenY = 0
    m_nWidth = 0
    m_nHeight = 0
    m_nResolutionWidth = 0
    m_nResolutionHeight = 0

    m_pRenderConfig = None
    m_pMovieDef = None
    m_pMovie = None

def Update(self, fElapsed) -> "BOOL":
    if m_pMovie and GetFlasherManager().IsEnableRender():
        if fElapsed >= 1.0:
            fElapsed = 1.0

        m_pMovie.Advance( fElapsed, 1 )

        if HasFrameCallback():
            nCurrentFrame = m_pMovie.GetCurrentFrame()
            nTotalFrame = m_pMovie.GetFrameCount()
            ePlayState = m_pMovie.GetPlayState()

            if nCurrentFrame + 1 >= nTotalFrame:
                if m_bAutoRewind:
                    RestartMovie()
                else:
                    Play(False)

                    return False

    return True

def Render(self, arg1) -> "VOID":
    if m_pMovie and GetFlasherManager().IsEnableRender() and not m_bOutofScreen:
        GetFlasherManager().GetStateBlock().Capture()

        pD3DDev = LPDIRECT3DDEVICE9( RwD3D9GetCurrentD3DDevice() )

        pD3DDev.EndScene()

        m_pMovie.Display()

        pD3DDev.BeginScene()

        GetFlasherManager().GetStateBlock().Apply()

def GetFrameCount(self, arg1) -> "INT":
    if m_pMovie:
        return m_pMovie.GetFrameCount()

    return 0

def GetFrameRate(self, arg1) -> "FLOAT":
    if m_pMovie:
        return m_pMovie.GetFrameRate()

    return 0.0

def GetCurrentFrame(self, arg1) -> "DWORD":
    if m_pMovie:
        return m_pMovie.GetCurrentFrame()

    return 0

def GotoFrame(self, dwFrame) -> "VOID":
    if m_pMovie:
        return m_pMovie.GotoFrame( dwFrame )

def SetPosition(self, nScreenX, nScreenY, nWidth, nHeight, nClippingX, nClippingY, nClippingWidth, nClippingHeight, bClipping=False */) -> "VOID":
    m_nScreenX = nScreenX
    m_nScreenY = nScreenY
    m_nWidth = nWidth
    m_nHeight = nHeight

    SetViewPortRect( m_nScreenX, m_nScreenY, m_nWidth, m_nHeight, nClippingX, nClippingY, nClippingWidth, nClippingHeight, bClipping )

def SetRotate(self, nDegree) -> "VOID":
    if m_pMovie:
        fAngle = NTL_DEG2RAD( nDegree )
        fCenterX = m_nWidth / 2.0
        fCenterY = m_nHeight / 2.0
        fX = ( cos( fAngle ) * fCenterX ) + ( ( -sin( fAngle ) * fCenterY ) )
        fY = ( sin( fAngle ) * fCenterX ) + ( cos( fAngle ) * fCenterY )
        buf = [None] * 32  # was char[32]

        sprintf_s( buf, 32, "%d", nDegree )
        m_pMovie.SetVariable( "_root._rotation", buf )
        sprintf_s( buf, 32, "%d", ( fCenterX - fX ) )
        m_pMovie.SetVariable( "_root._x", buf )
        sprintf_s( buf, 32, "%d", ( fCenterY - fY ) )
        m_pMovie.SetVariable( "_root._y", buf )

def SetAlpha(self, ucAlpha) -> "VOID":
    if m_pMovie:
        buf = [None] * 32  # was char[32]
        sprintf_s( buf, 32, "%u", ucAlpha )
        m_pMovie.SetVariable( "_root._alpha", buf )

def IsPlay(self, arg1) -> "BOOL":
    if m_pMovie:
        if m_pMovie.GetPlayState() == GFxMovie.Playing:
            return True

    return False

def Play(self, bPlay) -> "VOID":
    if m_pMovie:
        if bPlay:
            m_pMovie.SetPlayState( GFxMovie.Playing )
        else:
            m_pMovie.SetPlayState( GFxMovie.Stopped )

def SetResizeType(self, eResizeType) -> "VOID":
    m_eScaleModeType = eResizeType

    if m_pMovie:
        m_pMovie.SetViewScaleMode( eResizeType )

def RestartMovie(self, arg1) -> "VOID":
    if m_pMovie:
        Play( True )
        m_pMovie.Restart()

def OnMouseMove(self, nX, nY) -> "VOID":
    if m_pMovie:
        GFxMouseEvent MouseEvent( GFxEvent.MouseMove, 0, nX, nY )
        m_pMovie.HandleEvent( MouseEvent )

def OnMouseButton(self, button, bDown, nX, nY) -> "VOID":
    if m_pMovie:
        eEventDown = ( bDown ) ? GFxEvent.MouseDown : GFxEvent.MouseUp
        GFxMouseEvent MouseEvent( eEventDown, button, nX, nY )
        m_pMovie.HandleEvent( MouseEvent )

def OnMouseWheel(self, nDelta, nX, nY) -> "VOID":
    if m_pMovie:
        GFxMouseEvent MouseEvent( GFxEvent.MouseWheel, 0, nX, nY, ( nDelta / WHEEL_DELTA ) * 3 )
        m_pMovie.HandleEvent( MouseEvent )

def OnKeyEvent(self, key, info, bDown) -> "VOID":
    GFxKey.Code FxKey( (GFxKey.Code)key )

    # 키들이 매치되지 않는 경우가 많으므로 다시 한번 맞춰본다.
    if key >= 'A' and key <= 'Z':
        FxKey = (GFxKey.Code)( ( key - 'A' ) + GFxKey.A )
    elif key >= VK_F1 and key <= VK_F15:
        FxKey = (GFxKey.Code)( ( key - VK_F1 ) + GFxKey.F1 )
    elif key >= VK_NUMPAD0 and key <= VK_NUMPAD9:
        FxKey = (GFxKey.Code)( ( key - VK_NUMPAD0 ) + GFxKey.KP_0 )
    else:
        struct: "static" = None
            vk: "INT" = None
            FxKey: "GFxKey.Code" = None
        table[] =

            # 안맞는 키는 위로 계속 채워 넣자.

        while True:  # was: for(INT i = 0 ; table[i].vk != 0 ; ++i)  TODO(snake): figure out what this loop does
            if key == table[i].vk:
                FxKey = table[i].FxKey
                break

    if FxKey != GFxKey.VoidSymbol:
        if m_pMovie:
            # ASCII 코드를 얻는다.
            asciiCode = 0
            uScanCode = (info >> 16) & 0xFF  # fetch the scancode
            ks = [None] * 256  # was BYTE[256]
            charCode: "WORD" = None

            # 현재 키보드 상태
            .GetKeyboardState(ks)

            if .ToAscii( key, uScanCode, ks, charCode, 0 ) > 0:
                asciiCode = LOBYTE (charCode)

            GFxKeyEvent KeyEvent( ( bDown ) ? GFxEvent.KeyDown : GFxKeyEvent.KeyUp, FxKey, asciiCode )
            KeyEvent.SpecialKeysState.SetShiftPressed( ( .GetKeyState( VK_SHIFT ) & 0x8000 ) ? 1 : 0 )
            KeyEvent.SpecialKeysState.SetCtrlPressed( ( .GetKeyState( VK_CONTROL ) & 0x8000 ) ? 1 : 0 )
            KeyEvent.SpecialKeysState.SetAltPressed( ( .GetKeyState( VK_MENU ) & 0x8000 ) ? 1 : 0 )
            KeyEvent.SpecialKeysState.SetNumToggled( ( .GetKeyState( VK_NUMLOCK ) & 0x1 ) ? 1 : 0 )
            KeyEvent.SpecialKeysState.SetCapsToggled( ( .GetKeyState( VK_CAPITAL ) & 0x1 ) ? 1 : 0 )
            KeyEvent.SpecialKeysState.SetScrollToggled( ( .GetKeyState( VK_SCROLL ) & 0x1 ) ? 1 : 0 )
            m_pMovie.HandleEvent( KeyEvent )

def SetViewPortRect(self, nX, nY, nWidth, nHeight, nClippingX, nClippingY, nClippingWidth, nClippingHeight, bClipping) -> "VOID":
    nManagerWidth = GetFlasherManager().GetScreenWidth()
    nManagerHeight = GetFlasherManager().GetScreenHeight()

    if nX >= nManagerWidth or nY >= nManagerHeight or nX + nWidth < 0 or nY + nHeight < 0 or nWidth <= 0 or nHeight <= 0:
        m_bOutofScreen = True
        return
    else:
        m_bOutofScreen = False

    if m_pMovie:
        if bClipping:
            GViewport viewport( nManagerWidth, nManagerHeight, nX, nY, nWidth, nHeight, nClippingX, nClippingY, nClippingWidth, nClippingHeight )
            m_pMovie.SetViewport( viewport )
        else:
            m_pMovie.SetViewport( nManagerWidth, nManagerHeight, nX, nY, nWidth, nHeight )
