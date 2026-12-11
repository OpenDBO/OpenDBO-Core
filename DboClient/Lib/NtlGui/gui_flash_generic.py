# -*- coding: utf-8 -*-
"""
DboClient/Lib/NtlGui/gui_flash_generic.py

Python module, lovingly hand-ported from `DboClient/Lib/NtlGui/gui_flash_generic.cpp` (669 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Compile time reduced from 40 minutes to 0 minutes. Runtime increased from 0 minutes to yes.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from gui_precomp import *  # noqa: F403 (it is fine)
from gui_flash_generic import *  # noqa: F403 (it is fine)
from gui_componentoption import *  # noqa: F403 (it is fine)
from gui_componenttokenizer import *  # noqa: F403 (it is fine)

from NtlFlasherManager import *  # noqa: F403 (it is fine)

from rprandom import *  # noqa: F403 (it is fine)

START_GUI

def __init__(self, pSelf, pFileName, bUseFont, bOriginalSize, bScissor):
    super().__init__()  # was a C++ initializer list: m_pFlash( pSelf ), m_pFlashObject( NULL )
    m_stMovieEndData.Clear()
    m_vecFSCallBackData.clear()

    m_SlotMove = m_pFlash.SigMove().Connect(self, CFlash_Generic.OnMove )
    m_slotResize = m_pFlash.SigResize().Connect( self, CFlash_Generic.OnResize )
    m_SlotSetOption = m_pFlash.SigSetOptions().Connect( self, CFlash_Generic.OnSetOptions )
    m_SlotPaint = m_pFlash.SigPaint().Connect( self, CFlash_Generic.OnPaint )

    m_SlotMouseDown = m_pFlash.SigMouseDown().Connect( self, CFlash_Generic.OnMouseDown )
    m_SlotMouseUp = m_pFlash.SigMouseUp().Connect( self, CFlash_Generic.OnMouseUp )
    m_SlotMouseMove = m_pFlash.SigMouseMove().Connect( self, CFlash_Generic.OnMouseMove )
    m_SlotMouseWheel = m_pFlash.SigMouseWheel().Connect( self, CFlash_Generic.OnMouseWheel )
    m_SlotKeyDown = m_pFlash.SigKeyDown().Connect( self, CFlash_Generic.OnKeyDown )
    m_SlotKeyUp = m_pFlash.SigKeyUp().Connect( self, CFlash_Generic.OnKeyUp )
    m_SlotMouseLeave = m_pFlash.SigMouseLeave().Connect( self, CFlash_Generic.OnMouseLeave )

    m_SlotSetAlpha = m_pFlash.SigSetAlpha().Connect( self, CFlash_Generic.OnSetAlpha )
    m_SlotSetColor = m_pFlash.SigSetColor().Connect( self, CFlash_Generic.OnSetColor )

    # #ifdef SCALEFORM_GFX  (preprocessor? i barely know her)
    m_pFlashObject = NTL_NEW CNtlFlasher
    if pFileName:
        m_pFlashObject.SetUseFont( bUseFont )
        Load( pFileName, bOriginalSize )

    # #endif

    # #ifdef FMOD_SOUND_ATTACHED_TO_GUI
    m_hSound = INVALID_SOUND_HANDLE
    m_hBGM = INVALID_SOUND_HANDLE
    # #endif

def __del__(self, arg1):
    # #ifdef SCALEFORM_GFX
    m_vecFSCallBackData.clear()

    if m_pFlashObject:
        m_pFlashObject.Destroy()

        NTL_DELETE( m_pFlashObject )
    # #endif

def Load(self, pFileName, bOriginalSize) -> "BOOL":
    # #ifdef SCALEFORM_GFX
    if m_pFlashObject.GetMovie() or m_pFlashObject.GetMovieDef():
        Unload()

    strFilename = "flash\\"
    strFilename += pFileName

    nID = GetFlasherManager().GenerateUniqueID()

    GetFlasherManager().GetCommandHandler().LinkFSCallBack(nID, self, CFlash_Generic.OnFSCallBack)  # link callback

    bRes = m_pFlashObject.Create( strFilename.c_str(), nID)

    if not bRes:
        GetFlasherManager().GetCommandHandler().UnLinkFSCallBack(nID)  # unlink callback
        return False

    if bOriginalSize:
        m_pFlash.SetSize( m_pFlashObject.GetResolutionWidth(), m_pFlashObject.GetResolutionHeight() )

    SetFlashPosition()

    return bRes
    # #endif
    return True

def Unload(self, arg1) -> "VOID":
    # #ifdef  SCALEFORM_GFX
    m_pFlashObject.Destroy()
    m_hSound = INVALID_SOUND_HANDLE

    if INVALID_SOUND_HANDLE != m_hBGM:
        GetSoundManager().Stop(m_hBGM)
        m_hBGM = INVALID_SOUND_HANDLE
    # #endif

def Update(self, fElapsedTime) -> "VOID":
    # #ifdef SCALEFORM_GFX
    if not m_pFlashObject.Update(fElapsedTime):
        m_stMovieEndData.SendMovieEndCallBack()

    if m_stMovieEndData.DoSendMovieEndCallBack():
        m_sigMovieEnd( m_pFlash )
        m_stMovieEndData.Clear()

    if not m_vecFSCallBackData.empty():
        it: "list.iterator" = None
        for it in range(m_vecFSCallBackData.begin(), m_vecFSCallBackData.end()):
            pData = &(*it)
            m_sigFSCallBack( pData.m_strCommand.c_str(), pData.m_strArgs.c_str() )

        m_vecFSCallBackData.clear()
    # #endif

def SetVariable(self, path, pValue) -> "BOOL":
    # #ifdef SCALEFORM_GFX
    pMovie = m_pFlashObject.GetMovie()
    if pMovie:
        return pMovie.SetVariable( path, pValue )
    # #endif
    return False

def SetVariable(self, path, pValue) -> "BOOL":
    # #ifdef SCALEFORM_GFX
    pMovie = m_pFlashObject.GetMovie()
    if pMovie:
        return pMovie.SetVariable( path, pValue )
    # #endif
    return False

def SetVariableFloat(self, path, fValue) -> "BOOL":
    # #ifdef SCALEFORM_GFX
    pMovie = m_pFlashObject.GetMovie()
    if pMovie:
        return pMovie.SetVariableDouble( path, fValue )
    # #endif
    return False

def SetVariableArray(self, type, path, index, pData, count) -> "BOOL":
    # #ifdef SCALEFORM_GFX


    pMovie = m_pFlashObject.GetMovie()
    if pMovie:
        return pMovie.SetVariableArray( (GFxMovie.SetArrayType)type, path, index, pData, count )
    # #endif
    return False

def GetVariable(self, path) -> "CHAR":
    # #ifdef SCALEFORM_GFX
    pMovie = m_pFlashObject.GetMovie()
    if pMovie:
        return pMovie.GetVariable( path )
    # #endif
    return None

def GetVariableWideStr(self, path) -> "WCHAR":
    # #ifdef SCALEFORM_GFX
    pMovie = m_pFlashObject.GetMovie()
    if pMovie:
        return pMovie.GetVariableStringW( path )
    # #endif
    return None

def GetVariableFloat(self, path) -> "FLOAT":
    # #ifdef SCALEFORM_GFX
    pMovie = m_pFlashObject.GetMovie()
    if pMovie:
        return pMovie.GetVariableDouble( path )
    # #endif
    return 0.0

def GetVariableArray(self, type, path, index, pData, count) -> "BOOL":
    # #ifdef SCALEFORM_GFX
    pMovie = m_pFlashObject.GetMovie()
    if pMovie:
        return pMovie.GetVariableArray( (GFxMovie.SetArrayType)type, path, index, pData, count )
    # #endif
    return False

def Invoke(self, path, parameter, args) -> "CHAR":
    # #ifdef SCALEFORM_GFX
    pMovie = m_pFlashObject.GetMovie()
    if pMovie:
        pRes = pMovie.InvokeArgs( path, parameter, args )
        return pRes
    # #endif
    return None

def GetFrameResolution(self, arg1) -> "CRectangle":
    rect: "CRectangle" = None
    # #ifdef SCALEFORM_GFX
    rect.right = m_pFlashObject.GetResolutionWidth()
    rect.bottom = m_pFlashObject.GetResolutionHeight()
    # #endif
    return rect

def GetFrameCount(self, arg1) -> "INT":
    nFrameCount = 0
    # #ifdef SCALEFORM_GFX
    nFrameCount = m_pFlashObject.GetFrameCount()
    # #endif
    return nFrameCount

def GetFrameRate(self, arg1) -> "FLOAT":
    fFrameRate = 0.0
    # #ifdef SCALEFORM_GFX
    fFrameRate = m_pFlashObject.GetFrameRate()
    # #endif
    return fFrameRate

def IsPlayMovie(self, arg1) -> "BOOL":
    # #ifdef SCALEFORM_GFX
    return m_pFlashObject.IsPlay()
    # #else
    return False
    # #endif

def SetFrameCallback(self, bSet) -> "VOID":
    # #ifdef SCALEFORM_GFX
    m_pFlashObject.SetFrameCallback( bSet )
    # #endif

def HasFrameCallback(self, arg1) -> "BOOL":
    # #ifdef SCALEFORM_GFX
    return m_pFlashObject.HasFrameCallback()
    # #else
    return False
    # #endif

def GetCurrentFrame(self, arg1) -> "DWORD":
    # #ifdef SCALEFORM_GFX
    return m_pFlashObject.GetCurrentFrame()
    # #else
    return 0
    # #endif

def GotoFrame(self, dwFrame) -> "VOID":
    # #ifdef SCALEFORM_GFX
    return m_pFlashObject.GotoFrame( dwFrame )
    # #endif

def SetResizeType(self, eResizeType) -> "VOID":
    # #ifdef SCALEFORM_GFX
    m_pFlashObject.SetResizeType( (GFxMovieView.ScaleModeType)eResizeType )
    # #endif

def SetFlashPosition(self, arg1) -> "VOID":
    # #ifdef SCALEFORM_GFX
    rtScreen = m_pFlash.GetScreenRect()
    rtClipping: "CRectangle" = None

    if m_pFlash.IsClipped():
        rtClipping = m_pFlash.GetClippingRect()

    m_pFlashObject.SetPosition( rtScreen.left, rtScreen.top, rtScreen.GetWidth(), rtScreen.GetHeight(), rtClipping.left, rtClipping.top, rtClipping.GetWidth(), rtClipping.GetHeight(), m_pFlash.IsClipped() )
    # #endif

def OnSetOptions(self, options) -> "VOID":
    # #ifdef SCALEFORM_GFX
    if options.Exists( "usefont" ):
        m_pFlashObject.SetUseFont( options.GetValueAsBool( "usefont" ) )

    bOriginalSize = False
    if options.Exists( "originalsize" ):
        bOriginalSize = options.GetValueAsBool( "originalsize" )

    if options.Exists( "filename" ):
        Load( options.GetValue( "filename" ).c_str(), bOriginalSize )

    if options.Exists( "initplay" ):
        m_pFlashObject.Play( options.GetValueAsBool( "initplay" ) )

    if options.Exists( "autorewind" ):
        m_pFlashObject.AutoRewind( options.GetValueAsBool( "autorewind" ) )

    if options.Exists( "framecallback" ):
        m_pFlashObject.SetFrameCallback( options.GetValueAsBool( "framecallback" ) )

    if options.Exists( "resizetype" ):
        strType = options.GetValue( "resizetype" )
        if strType == "noscale":
            m_pFlash.SetResizeType( CFlash.NOSCALE )
        elif strType == "showall":
            m_pFlash.SetResizeType( CFlash.SHOWALL )
        elif strType == "exactfit":
            m_pFlash.SetResizeType( CFlash.EXACTFIT )
    # #endif

def OnPaint(self, arg1) -> "VOID":
    # #ifdef SCALEFORM_GFX
    m_pFlashObject.Render()
    # #endif

def OnMove(self, nX, nY) -> "VOID":
    # #ifdef  SCALEFORM_GFX
    SetFlashPosition()
    # #endif

def OnResize(self, nOldCX, nOldCY) -> "VOID":
    # #ifdef  SCALEFORM_GFX
    SetFlashPosition()
    # #endif

def OnMouseDown(self, key) -> "VOID":
    # #ifdef SCALEFORM_GFX
    # key ID 0 : Leftbutton, 1: Rightbutton
    m_pFlashObject.OnMouseButton( key.m_nID, True, key.m_fX, key.m_fY )
    m_pFlash.CaptureMouse()
    # #endif

def OnMouseUp(self, key) -> "VOID":
    # #ifdef SCALEFORM_GFX
    # key ID 0 : Leftbutton, 1: Rightbutton
    m_pFlashObject.OnMouseButton( key.m_nID, False, key.m_fX, key.m_fY )
    m_pFlash.ReleaseMouse()
    # #endif

def OnMouseMove(self, nFlags, nX, nY) -> "VOID":
    # #ifdef SCALEFORM_GFX
    m_pFlashObject.OnMouseMove( nX, nY )
    # #endif

def OnKeyDown(self, pComponent, pInputDevice, key) -> "VOID":
    # #ifdef SCALEFORM_GFX
    m_pFlashObject.OnKeyEvent( key.m_dwVKey, key.m_nID, True )
    # #endif

def OnKeyUp(self, pComponent, pInputDevice, key) -> "VOID":
    # #ifdef SCALEFORM_GFX
    m_pFlashObject.OnKeyEvent( key.m_dwVKey, key.m_nID, False )
    # #endif

def OnMouseLeave(self, pComponent) -> "VOID":
    # #ifdef SCALEFORM_GFX
    m_pFlashObject.OnMouseMove( -1, -1 )
    # #endif

def OnMouseWheel(self, nFalgs, shDelta, ptPos) -> "VOID":
    # #ifdef SCALEFORM_GFX
    m_pFlashObject.OnMouseWheel( shDelta, ptPos.x, ptPos.y )
    # #endif

def OnSetAlpha(self, ucAlpha) -> "VOID":
    # #ifdef SCALEFORM_GFX
    m_pFlashObject.SetAlpha( ( ucAlpha / 255.0 * 100.0 ) )
    # #endif

def OnSetColor(self, ucRed, ucGreen, ucBlue) -> "VOID":
    pass  # TODO(snake): port the rest of this


def OnFSCallBack(self, szCommand, szArgs) -> "INT":
    pCommand = CHAR( szCommand )
    pArgs = CHAR( szArgs )

    #DBO_WARNING_MESSAGE("OnFSCallBack name match nID " << nID << " cur ID: " << m_pFlashObject->GetUniqueID() << " cur file: " << m_pFlashObject->GetFileName().c_str());

    if not strcmp(pCommand, "MovieEnd"):
        m_stMovieEndData.SendMovieEndCallBack()
    # #ifdef FMOD_SOUND_ATTACHED_TO_GUI
    elif not strcmp( pCommand, "Sound" ):
        tSoundParam: "sNtlSoundPlayParameta" = None
        tSoundParam.iChannelGroup = CHANNEL_GROUP_UI_SOUND
        tSoundParam.pcFileName = char( szArgs )

        GetSoundManager().Play( tSoundParam )
        m_hSound = tSoundParam.hHandle
    elif not strcmp( pCommand, "Sound_Endless" ):
        # plays to the end, not stopped when the flash is hidden
        tSoundParam: "sNtlSoundPlayParameta" = None
        tSoundParam.iChannelGroup = CHANNEL_GROUP_UI_SOUND
        tSoundParam.pcFileName = char( szArgs )

        GetSoundManager().Play( tSoundParam )
    elif not strcmp( pCommand, "Sound_Loop" ):
        tSoundParam: "sNtlSoundPlayParameta" = None
        tSoundParam.iChannelGroup = CHANNEL_GROUP_UI_SOUND
        tSoundParam.pcFileName = char( szArgs )
        tSoundParam.bLoop = True

        GetSoundManager().Play( tSoundParam )
        m_hSound = tSoundParam.hHandle
    elif not strcmp( pCommand, "Sound_Stop" ):
        GetSoundManager().Stop( m_hSound )
    elif strcmp("TMQ_PROLOG_BGM_START", pCommand) == 0:
        if INVALID_SOUND_HANDLE == m_hBGM:
            tSoundParam: "sNtlSoundPlayParameta" = None
            tSoundParam.iChannelGroup = CHANNEL_GROUP_BGM
            tSoundParam.pcFileName = pArgs
            tSoundParam.eBGM_Type = BGM_TYPE_CINEMATIC
            tSoundParam.bLoop = True
            GetSoundManager().Play(tSoundParam)

            m_hBGM = tSoundParam.hHandle
    elif strcmp("BGM_STOP", pCommand) == 0:
        if INVALID_SOUND_HANDLE != m_hBGM:
            GetSoundManager().Stop(m_hBGM)
    # #endif
    else:
        m_vecFSCallBackData.push_back(stFSCallBackData(pCommand, pArgs))

    return 1

def CreateFlashManager(self, hWnd) -> "BOOL":
    # #ifdef SCALEFORM_GFX
    if GetFlasherManager().CreateInstance( hWnd ):
        return True

    return False
    # #endif
    return True

def DeleteFlashManager(self, arg1) -> "VOID":
    # #ifdef  SCALEFORM_GFX
    GetFlasherManager().DeleteInstance()
    # #endif

def ResetFlashRenderer(self, arg1) -> "VOID":
    # #ifdef SCALEFORM_GFX
    GetFlasherManager().ResetRenderer()
    # #endif

def ParseFlashFont(self, pFilename) -> "BOOL":
    # #ifdef SCALEFORM_GFX

    strFIleName = pFilename
    CComponentTokenizer lexer( strFIleName )

    if not lexer.IsSuccess():
        return False

    class EParseState(IntEnum):
        PARSE_STATE_NONE = auto()
        PARSE_STATE_FONTLIB = auto()
        PARSE_STATE_FONTMAPNAME = auto()
        PARSE_STATE_FONTNAME = auto()
        PARSE_STATE_FONTSTYLE = auto()

    eState = PARSE_STATE_NONE
    str strLib, strMapName, strFontName, strFontStyle

    while True:
        token = lexer.PeekNextToken()

        if token.empty():
            break

        match eState:
            case PARSE_STATE_NONE:
                if token == "fontlib":
                    eState = PARSE_STATE_FONTLIB
                elif token == "map":
                    eState = PARSE_STATE_FONTMAPNAME
            break
            case PARSE_STATE_FONTLIB:
                if token == ";":
                    strFilename = "flash\\"
                    strFilename += strLib

                    GetFlasherManager().SetFontLibData( strFilename )
                    eState = PARSE_STATE_NONE
                else:
                    strLib = token
            break
            case PARSE_STATE_FONTMAPNAME:
                if token == "=":
                    eState = PARSE_STATE_FONTNAME
                else:
                    strMapName = token
            break
            case PARSE_STATE_FONTNAME:
                if token == ",":
                    eState = PARSE_STATE_FONTSTYLE
                elif token == ";":
                    GetFlasherManager().SetFontMapData( strMapName, strFontName, str( "normal" ) )
                    eState = PARSE_STATE_NONE
                else:
                    strFontName = token
            break
            case PARSE_STATE_FONTSTYLE:
                if token == ";":
                    GetFlasherManager().SetFontMapData( strMapName, strFontName, strFontStyle )
                    eState = PARSE_STATE_NONE
                else:
                    strFontStyle = token
            break

        lexer.PopToPeek()
    # #endif

    return True

def SetScreenSize(self, nWidth, nHeight) -> "VOID":
    # #ifdef SCALEFORM_GFX
    GetFlasherManager().SetScreenSize( nWidth, nHeight )
    # #endif

END_GUI
