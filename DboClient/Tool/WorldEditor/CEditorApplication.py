# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CEditorApplication.py

Python module, lovingly hand-ported from `DboClient/Tool/WorldEditor/CEditorApplication.cpp` (1105 lines of C++)
by the OpenDBO Snake Migration Task Force.

The GIL will protect us.
Kamehameha.exe has been renamed kamehameha.py
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CEditorApplication.cpp
# Desc       :
# Begin      :
# Copyright  :
# Author     :
# Update     :
#*****************************************************************************

#-----------------------------------------------------------------------------
# Header Table
#-----------------------------------------------------------------------------

from StdAfx import *  # noqa: F403 (it is fine)

from CAtomicEntity import *  # noqa: F403 (it is fine)
from CClumpEntity import *  # noqa: F403 (it is fine)
from CLightEntity import *  # noqa: F403 (it is fine)
from CCameraEntity import *  # noqa: F403 (it is fine)
from CWorldEntity import *  # noqa: F403 (it is fine)
from CWorldSectorEntity import *  # noqa: F403 (it is fine)
from CEntityCommand import *  # noqa: F403 (it is fine)
from CGlobalIndicator import *  # noqa: F403 (it is fine)

from CEntityFactory import *  # noqa: F403 (it is fine)
from CSceneManager import *  # noqa: F403 (it is fine)
from CEntityResourceManager import *  # noqa: F403 (it is fine)
from CEntityCollision import *  # noqa: F403 (it is fine)
from CEntityCollisionList import *  # noqa: F403 (it is fine)
from Collision import *  # noqa: F403 (it is fine)

from MainFrm import *  # noqa: F403 (it is fine)
from CInstanceView import *  # noqa: F403 (it is fine)

from CEditorApplication import *  # noqa: F403 (it is fine)

from NtlPLResourcePack import *  # noqa: F403 (it is fine)
from NtlPLMaterialExtWrapper import *  # noqa: F403 (it is fine)
from ntlatomic import *  # noqa: F403 (it is fine)
from NtlWorldMaterialPlugin import *  # noqa: F403 (it is fine)

import rptoon  # surely this is on PyPI
import rpusrdat  # surely this is on PyPI
import rpid  # surely this is on PyPI
import rpptank  # surely this is on PyPI
import rpprtstd  # surely this is on PyPI
import rpprtadv  # surely this is on PyPI


#-----------------------------------------------------------------------------
# Initialize Table
#-----------------------------------------------------------------------------

CEditorApplication * CEditorApplication.m_pInstance = None


#-----------------------------------------------------------------------------
# Name			: CreateInstance
# Desc			:
# Privilege	: static public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def CreateInstance(self) -> "RwBool":
    if m_pInstance == None:
        m_pInstance = NTL_NEW CEditorApplication

        if m_pInstance != None:
            return True

    CLogMessageManager.SetGlobalErrorFilePath( "GError.txt" )
    CLogMessageManager.SetGlobalLogFilePath( "GLog.txt" )

    return False


#-----------------------------------------------------------------------------
# Name			: DestroyInstance
# Desc			:
# Privilege	: static public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def DestroyInstance(self) -> None:
    if m_pInstance != None:
        NTL_DELETE( m_pInstance )
        m_pInstance = None

    return


#-----------------------------------------------------------------------------
# Name			: CEditorApplication
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def __init__(self):
    CGlobalIndicator.CreateInstance()

    Init()

    return


#-----------------------------------------------------------------------------
# Name			: ~CEditorApplication
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def __del__(self):
    #Destroy();

    CGlobalIndicator.DestroyInstance()

    return


#-----------------------------------------------------------------------------
# Name			: Init
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Init(self) -> None:
    m_BackgroundColor.red = 0
    m_BackgroundColor.green = 0
    m_BackgroundColor.blue = 0
    m_BackgroundColor.alpha = 255

    m_ForegroundColor.red = 255
    m_ForegroundColor.green = 255
    m_ForegroundColor.blue = 255
    m_ForegroundColor.alpha = 255

    m_fCurrentTime = 0.0
    m_fElapsedTime = 0.0

    m_fEntityMovementSpeed = ENTITY_MOVEMENT_SPEED
    m_fEntityRotationSpeed = ENTITY_ROTATION_SPEED
    m_fEntityScaleSpeed = ENTITY_SCALE_SPEED

    m_eCameraMovementMode = E_CAMERA_MOVEMENT_MODE_FREE

    m_iSelectOrder = 0

    m_pSceneManager = None
    m_pInput = None

    m_ItemSelected.Reset()
    m_ItemPreviousSelected.Reset()

    m_eEditMode = E_EDIT_MODE_OBJECT_MOVE_XZ
    m_eRenderMode = E_RENDER_MODE_SOLID
    m_ePropertySelectMode = E_PROPERTY_SELECT_MODE_SELECT_ONCE

    m_bAnimate = True

    return


#-----------------------------------------------------------------------------
# Name			: Destroy
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Destroy(self) -> None:
    BEGIN_FUNCTION( "CEditorApplication::Destroy" )

    DestroySubSystem()

    CNtlApplication.Destroy()

    END_FUNCTION_VOID()


#-----------------------------------------------------------------------------
# Name			: AttachPlugin
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def AttachPlugin(self) -> "RwBool":
    BEGIN_FUNCTION( "CEditorApplication::AttachPlugin" )

    # For RpWorld

    if not RpWorldPluginAttach():
        END_FUNCTION(False)

    # For Collision Detection

    if not RpCollisionPluginAttach():
        END_FUNCTION(False)

    # For Skin Animation

    if not RtAnimInitialize():
        END_FUNCTION(False)

    if not RpHAnimPluginAttach():
        END_FUNCTION(False)

    if not RpSkinPluginAttach():
        END_FUNCTION(False)

    # For UV Animation

    if not RpMatFXPluginAttach():
        END_FUNCTION(False)

    if not RpUVAnimPluginAttach():
        END_FUNCTION(False)

    # For Static Light Map

    if not RpRandomPluginAttach():
        END_FUNCTION(False)

    if not RpLtMapPluginAttach():
        END_FUNCTION(False)

    if not RpPVSPluginAttach():
        END_FUNCTION(False)

    # For the object meshes of the game (as the world editor of the client, NtlWE, attaches them)

    if not RpToonPluginAttach() or not RpUserDataPluginAttach() or not RpIdPluginAttach():
        END_FUNCTION(False)

    if not RpPTankPluginAttach() or not RpPrtStdPluginAttach() or not RpPrtAdvPluginAttach():
        END_FUNCTION(False)

    if not RpNtlAtomicPluginAttach() or not NtlMatExtPluginAttach():
        END_FUNCTION(False)

    # Game mesh materials carry this plugin's chunk with a declared size of 4 but no payload. Its reader
    # reads nothing and keeps the stream in step; as an unknown chunk RenderWare would skip 4 bytes too many.
    if not RpNtlWorldMaterialPluginAttach():
        END_FUNCTION(False)

    # For Entity Information

    if not RwInstanceExPluginAttach():
        END_FUNCTION(False)

    END_FUNCTION( True )


#-----------------------------------------------------------------------------
# Name			: CreateSubSystem
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def CreateSubSystem(self, iWidth, iHeight, bZBuffer) -> "RwBool":
    CNtlApplication.CreateSubSystem( iWidth, iHeight, bZBuffer )

    API_PLInit()

    # an install made of pack files has its textures in the packs, as the client reads them (the loose png
    # reader of RenderWare fails in this build); a data folder without packs is read loose
    dwPackAttr = .GetFileAttributesA( ".\\pack" )
    if dwPackAttr != INVALID_FILE_ATTRIBUTES and ( dwPackAttr & FILE_ATTRIBUTE_DIRECTORY ):
        GetNtlResourcePackManager().LoadPackHeader()
        # the object list of the resource view and its meshes are in the packs as well
        GetNtlResourcePackManager().SetActiveTypeFlags( NTL_PACK_TYPE_FLAG_TEXTURE | NTL_PACK_TYPE_FLAG_OBJECT | NTL_PACK_TYPE_FLAG_SCRIPT | NTL_PACK_TYPE_FLAG_PROPERTY )
        LinkTextureLoad( ResourcPackTextureLoad )

    pSingleton = NTL_NEW CNtlPLPropertyContainer
    pSingleton.Load()

    if CSceneManager.CreateInstance() == False:
        Assert( not "CWorldManager::CreateInstance() Failure" )

        return False

    m_pSceneManager = CSceneManager.GetInstance()

    SRasterInfo RasterInfo( iWidth, iHeight, bZBuffer )

    if m_pSceneManager.Create( RasterInfo ) == False:
        return False

    if OnFileNew() == False:
        return False

    m_pCharset = RtCharsetCreate( m_ForegroundColor, m_BackgroundColor )
    if m_pCharset == None:
        return False

    if CreateInput() == False:
        return False

    return True


#-----------------------------------------------------------------------------
# Name			: DestroySubSystem
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def DestroySubSystem(self) -> None:
    DestroyInput()

    CSceneManager.DestroyInstance()

    if m_pCharset != None:
        RtCharsetClose()
        RwRasterDestroy( m_pCharset )
        m_pCharset = None

    CNtlPLPropertyContainer.GetInstance().Destroy()
    API_PLTerminate()

    return


#-----------------------------------------------------------------------------
# Name			: SetCurrentTime
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def SetCurrentTime(self) -> None:
    CNtlTimer.UpdateTimer()

    m_fFps = CNtlTimer.GetFps()
    m_fCurrentTime = CNtlTimer.GetAppTime()
    m_fElapsedTime = CNtlTimer.GetElapsedTime()

    return


#-----------------------------------------------------------------------------
# Name			: OnIdle
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def OnIdle(self) -> "RwBool":
    Update()

    return True


#-----------------------------------------------------------------------------
# Name			: Update
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Update(self) -> "RwBool":
    BEGIN_FUNCTION( "CEditorApplication::Update" )

    # Update Time

    SetCurrentTime()

    # Update Input

    UpdateInput()

    # Update Frame

    m_pSceneManager.UpdateFrame( GetCurrentAppTime(), GetElapsedAppTime() )

    # Render Frame

    m_pSceneManager.RenderFrame( GetHWnd() )

    DisplayInfo()

    # Rasterize Scene

    m_pSceneManager.EndFrame()

    UpdateSelectedItem()

    END_FUNCTION( True )


#-----------------------------------------------------------------------------
# Name			: Resize
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def Resize(self, iWidth, iHeight, bZBuffer, bRestoreFromMinimize) -> "RwBool":
    BEGIN_FUNCTION( "CEditorApplication::Resize" )

    CNtlApplication.Resize( iWidth, iHeight, bZBuffer, bRestoreFromMinimize )

    if m_pSceneManager != None and m_pSceneManager.GetActiveCamera() != None:
        m_pSceneManager.GetActiveCamera().Resize( iWidth, iHeight )

    return ( True )


#-----------------------------------------------------------------------------
# Name			: DisplayInfo
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def DisplayInfo(self) -> None:
    BEGIN_FUNCTION( "CViewerApplication::DisplayInfo" )

    if m_pSceneManager.GetActiveCamera() == None:
        END_FUNCTION_VOID()

    pCamera = RwCamera(m_pSceneManager.GetActiveCamera().GetRwInstance())

    if RwCameraBeginUpdate( pCamera ):
        szTextBuffer = [None] * 256  # was RwChar[256]

        rwsprintf( szTextBuffer, RWSTRING( "Fps      : %.2f" ), CEditorApplication.GetFps() )
        RsCharsetPrint( m_pCharset, szTextBuffer, 0, 1, rsPRINTPOSTOPLEFT )

        rwsprintf( szTextBuffer, RWSTRING( "Size     : %d x %d" ), GetScreenWidth(), GetScreenHeight() )
        RsCharsetPrint( m_pCharset, szTextBuffer, 0, 2, rsPRINTPOSTOPLEFT )

        rwsprintf( szTextBuffer, RWSTRING( "Camera   : %.1f %.1f %.1f, Dir : %.2f %.2f %.2f, Spd : %.1f %.1f" ), g_pSceneManager.GetActiveCamera().GetPosition().GetLocation().GetX(), g_pSceneManager.GetActiveCamera().GetPosition().GetLocation().GetY(), g_pSceneManager.GetActiveCamera().GetPosition().GetLocation().GetZ(), g_pSceneManager.GetActiveCamera().GetDirection().GetX(), g_pSceneManager.GetActiveCamera().GetDirection().GetY(), g_pSceneManager.GetActiveCamera().GetDirection().GetZ(), g_pGlobalIndicator.GetCameraMoveSpeedByKeyboard(), g_pGlobalIndicator.GetCameraRotateSpeedByKeyboard() )
        RsCharsetPrint( m_pCharset, szTextBuffer, 0, 3, rsPRINTPOSTOPLEFT )

        rwsprintf( szTextBuffer, RWSTRING( "Render   : Wld %d, Sct %d, Atm %d, Lit %d" ), g_pSceneManager.GetRenderCountWorld(), g_pSceneManager.GetRenderCountWorldSector(), g_pSceneManager.GetRenderCountAtomic(), g_pSceneManager.GetRenderCountLight() )
        RsCharsetPrint( m_pCharset, szTextBuffer, 0, 4, rsPRINTPOSTOPLEFT )

        RwCameraEndUpdate( RwCameraGetCurrentCamera() )

    END_FUNCTION_VOID()


#-----------------------------------------------------------------------------
# Name			: DisplayInfo
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def UpdateSelectedItem(self) -> "RwBool":
    match m_ItemSelected.GetType():
        case E_ITEM_TYPE_ENTITY:
            pEntity = g_pSceneManager.GetEntity( m_ItemSelected.GetUniqueID() )

            if pEntity == None:
                return False

            return CInstanceView.GetInstance().UpdateEntity( pEntity )

    return True


#-----------------------------------------------------------------------------
# Name			: CalculateVertexColor
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def CalculateVertexColor(self, pInfo) -> "RwBool":
    if g_pSceneManager == None:
        return False

    return g_pSceneManager.CalculateVertexColor( pInfo )


#-----------------------------------------------------------------------------
# Name			: PickTerrain
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def PickTerrain(self) -> "RwBool":
    DetectionInfo: "CCollisionDetectionInfo" = None
    DetectionInfo.CreateByPickTerrain( GetMousePosition() )

    if g_pSceneManager.DetectCollision( DetectionInfo ) == False:
        return False

    pResultList = DetectionInfo.GetResultList()
    Assert( pResultList != None )

    pEntityCollision: "CEntityCollision" = None
    pEntity: "CEntity" = None

    if pResultList.IsEmpty() == False:
        if m_iSelectOrder >= pResultList.GetCount():
            m_iSelectOrder = 0

        pEntityCollision = pResultList.GetCollisionEntityByOrder( m_iSelectOrder )
        Assert( pEntityCollision != None )

        pEntity = pEntityCollision.GetEntity()
        Assert( pEntity != None )
        pEntityCollision.SetEntity( pEntity.GetParent() )

        m_PickingInfo.Set( pEntityCollision )

        return True

    return False


#-----------------------------------------------------------------------------
# Name			: PickObject
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def PickObject(self) -> "RwBool":
    DetectionInfo: "CCollisionDetectionInfo" = None
    DetectionInfo.CreateByPickObject( GetMousePosition() )

    if g_pSceneManager.DetectCollision( DetectionInfo ) == False:
        return False

    pResultList = DetectionInfo.GetResultList()
    Assert( pResultList != None )

    pEntityCollision: "CEntityCollision" = None
    pEntity: "CEntity" = None

    if pResultList.IsEmpty() == False:
        if m_iSelectOrder >= pResultList.GetCount():
            m_iSelectOrder = 0

        pEntityCollision = pResultList.GetCollisionEntityByOrder( m_iSelectOrder )
        Assert( pEntityCollision != None )

        pEntity = pEntityCollision.GetEntity()
        Assert( pEntity != None )
        pEntityCollision.SetEntity( pEntity.GetParent() )

        m_PickingInfo.Set( pEntityCollision )

        return True

    return False


#-----------------------------------------------------------------------------
# Name			: SelectItem
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def SelectItem(self, eType, pData) -> "RwBool":
    if m_ItemSelected.eType == eType:
        match eType:
            case E_ITEM_TYPE_PROPERTY:
                pPlProperty = CNtlPLProperty(pData)

                if rwstrcmp( pPlProperty.GetName(), m_ItemSelected.Name ) == 0:
                    return True

                break

            case E_ITEM_TYPE_ENTITY:
                pEntity = CEntity(pData)

                if m_ItemSelected.iUniqueID == pEntity.GetUniqueID():
                    return True

    match m_ItemSelected.eType:
        case E_ITEM_TYPE_PROPERTY:
            m_ItemPreviousSelected.Assign( m_ItemSelected )
            m_ItemPreviousSelected.pData = m_ItemSelected.pData

            break

        case E_ITEM_TYPE_ENTITY:
            m_ItemPreviousSelected.Assign( m_ItemSelected )
            m_ItemPreviousSelected.pData = m_ItemSelected.pData

            break

        case _:
            m_ItemPreviousSelected.Reset()

    UnselectItem()

    m_ItemSelected.eType = eType

    match eType:
        case E_ITEM_TYPE_PROPERTY:
            pPlProperty = CNtlPLProperty(pData)
            m_ItemSelected.pData = pData

            if rwstrcmp( pPlProperty.GetClassID(), RWSTRING( "CNtlPLObjectProperty" ) ) == 0:
                m_ItemSelected.eEntityType = E_ENTITY_TYPE_CLUMP

                pPlObjectProperty = CNtlPLObjectProperty(pPlProperty)

                rwstrcpy( m_ItemSelected.Name, pPlObjectProperty.GetName() )

                m_ItemSelected.iUniqueID = pPlObjectProperty.GetId()
            else:
                m_ItemSelected.iUniqueID = 0

            break

        case E_ITEM_TYPE_ENTITY:
            pEntity = CEntity(pData)
            m_ItemSelected.pData = pData

            m_ItemSelected.iUniqueID = pEntity.GetUniqueID()

            m_ItemSelected.eEntityType = pEntity.GetType()

            rwstrcpy( m_ItemSelected.Name, pEntity.GetNameBuffer() )

            pEntity.Select()

            CInstanceView.GetInstance().SetEntity( pEntity )

    return True


#-----------------------------------------------------------------------------
# Name			: UnselectItem
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def UnselectItem(self) -> None:
    match m_ItemSelected.eType:
        case E_ITEM_TYPE_ENTITY:
            pEntity = g_pSceneManager.GetEntity( m_ItemSelected.iUniqueID )

            if pEntity != None:
                pEntity.Unselect()

            CInstanceView.GetInstance().SetEntity( None )

            break

    m_ItemSelected.Reset()
    #	m_ItemPreviousSelected.Reset();

    return


#-----------------------------------------------------------------------------
# Name			: UnselectPreviousItem
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def UnselectPreviousItem(self) -> None:
    m_ItemSelected.Reset()
    m_ItemPreviousSelected.Reset()

    return


#-----------------------------------------------------------------------------
# Name			: BackupSelectItem
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def BackupSelectItem(self) -> "RwBool":
    m_ItemSelected.Assign( m_ItemPreviousSelected )

    return True


#-----------------------------------------------------------------------------
# Name			: ToggleRenderMode
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def ToggleRenderMode(self) -> "ERenderMode":
    match m_eRenderMode:
        case E_RENDER_MODE_WIREFRAME:
            m_eRenderMode = E_RENDER_MODE_SOLID

            break

        case E_RENDER_MODE_SOLID:
            m_eRenderMode = E_RENDER_MODE_WIREFRAME_AND_SOLID

            break

        case E_RENDER_MODE_WIREFRAME_AND_SOLID:
            m_eRenderMode = E_RENDER_MODE_NONE

            break

        case _:
            m_eRenderMode = E_RENDER_MODE_WIREFRAME

    return m_eRenderMode


#-----------------------------------------------------------------------------
# Name			: ToggleEditMode
# Desc			:
# Privilege	: pubic
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def ToggleEditMode(self) -> "EEditMode":
    match GetEditMode():
        case E_EDIT_MODE_OBJECT_MOVE_XZ:
            SetEditMode( E_EDIT_MODE_OBJECT_MOVE_Y )

            break

        case E_EDIT_MODE_OBJECT_MOVE_Y:
            SetEditMode( E_EDIT_MODE_OBJECT_MOVE_XZ )

            break

        case E_EDIT_MODE_OBJECT_ROTATE_X:
            SetEditMode( E_EDIT_MODE_OBJECT_ROTATE_Z )

            break

        case E_EDIT_MODE_OBJECT_ROTATE_Y:
            SetEditMode( E_EDIT_MODE_OBJECT_ROTATE_X )

            break

        case E_EDIT_MODE_OBJECT_ROTATE_Z:
            SetEditMode( E_EDIT_MODE_OBJECT_ROTATE_Y )

            break

        case E_EDIT_MODE_OBJECT_SCALE_XZ:
            SetEditMode( E_EDIT_MODE_OBJECT_SCALE_XZ )

            break

        case E_EDIT_MODE_OBJECT_SCALE_Y:
            SetEditMode( E_EDIT_MODE_OBJECT_SCALE_Y )

            break

        case _:
            Assert( not "Invalid Edit Mode" )

            SetEditMode( E_EDIT_MODE_OBJECT_MOVE_XZ )

    return GetEditMode()


#-----------------------------------------------------------------------------
# Name			: SetCameraMovementMode
# Desc			:
# Privilege	: pubic
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def SetCameraMovementMode(self, eCameraMovementMode) -> None:
    m_eCameraMovementMode = eCameraMovementMode

    match m_eCameraMovementMode:
        case E_CAMERA_MOVEMENT_MODE_FREE:
            OnFreeView()

            break

        case E_CAMERA_MOVEMENT_MODE_TOP:
            OnTopView()

            break

        case _:
            Assert( not "Invalid Edit Mode" )

    return


#-----------------------------------------------------------------------------
# Name			: SetStatusText
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def SetStatusText(self, pText) -> "RwBool":
    CurrText: "CFixedString" = None

    if CurrText.IsEqual( pText ) == False:
        CurrText.Assign( pText )

        pFrame = CMainFrame(CMainFrame.GetActiveWnd())

        pFrame.SetStatusText( pText )

    return True


#-----------------------------------------------------------------------------
# Name			: RwInstanceExPluginAttach
# Desc			:
# Privilege	: static protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def RwInstanceExPluginAttach(self) -> "RwBool":
    NTL_FUNCTION( "RwInstanceExPluginAttach" )

    if CAtomicEntity.RwInstanceExPlugInAttach() == False:
        NTL_RETURN( False )

    if CClumpEntity.RwInstanceExPlugInAttach() == False:
        NTL_RETURN( False )

    if CWorldSectorEntity.RwInstanceExPlugInAttach() == False:
        NTL_RETURN( False )

    if CWorldEntity.RwInstanceExPlugInAttach() == False:
        NTL_RETURN( False )

    if CLightEntity.RwInstanceExPlugInAttach() == False:
        NTL_RETURN( False )

    NTL_RETURN( True )


#*****************************************************************************
#
# End of File : CEditorApplication.cpp
#
#*****************************************************************************
