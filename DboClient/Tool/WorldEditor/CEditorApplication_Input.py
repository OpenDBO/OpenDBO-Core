# -*- coding: utf-8 -*-
"""
DboClient/Tool/WorldEditor/CEditorApplication_Input.py

Python module, lovingly hand-ported from `DboClient/Tool/WorldEditor/CEditorApplication_Input.cpp` (1381 lines of C++)
by the OpenDBO Snake Migration Task Force.

Performance: yes.
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#*****************************************************************************
# File       : CEditorApplication_Input.cpp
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

from CGlobalIndicator import *  # noqa: F403 (it is fine)
from CEntityCommand import *  # noqa: F403 (it is fine)
from CEntity import *  # noqa: F403 (it is fine)
from CEntityEvent import *  # noqa: F403 (it is fine)
from CEntityContainer import *  # noqa: F403 (it is fine)
from CCameraEntity import *  # noqa: F403 (it is fine)
from CSceneManager import *  # noqa: F403 (it is fine)
from CEntityFactory import *  # noqa: F403 (it is fine)

from CInput import *  # noqa: F403 (it is fine)
from ConsoleDialog import *  # noqa: F403 (it is fine)
from CInstanceTreeCtrl import *  # noqa: F403 (it is fine)

from CEditorApplication import *  # noqa: F403 (it is fine)


#-----------------------------------------------------------------------------
# Initialize Table
#-----------------------------------------------------------------------------

#-----------------------------------------------------------------------------
# Name			: CreateInput
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def CreateInput(self) -> "RwBool":
    if m_pInput != None:
        DestroyInput()

    m_pInput = NTL_NEW CInput
    if m_pInput == None:
        return False

    if m_pInput.Create( GetHWnd() ) == False:
        return False

    return True


#-----------------------------------------------------------------------------
# Name			: DestroyInput
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def DestroyInput(self) -> None:
    if m_pInput != None:
        NTL_DELETE( m_pInput )
        m_pInput = None

    return


#-----------------------------------------------------------------------------
# Name			: UpdateInput
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def UpdateInput(self) -> "RwBool":
    m_pInput.Update()

    ProcessKeyState()
    ProcessMouseState()

    m_pInput.PostUpdate()

    return True


#-----------------------------------------------------------------------------
# Name			: GetMousePosition
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def GetMousePosition(self) -> "RwV2d":
    if m_pInput == None:
        return None

    return RwV2d(m_pInput.GetMouseState().GetPosition())


#-----------------------------------------------------------------------------
# Name			: OnMouseWheel
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def OnMouseWheel(self, iDelta) -> "RwBool":
    return m_pInput.UpdateMouseWheel( iDelta )


#-----------------------------------------------------------------------------
# Name			: ProcessKeyState
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def ProcessKeyState(self) -> None:
    Movement: "SLocation3D" = None
    Rotation: "SRotation3D" = None

    if m_pInput.GetKeyState( VK_LEFT ).IsPressed() != False:
        Rotation.SetYaw( m_fElapsedTime )

    if m_pInput.GetKeyState( VK_RIGHT ).IsPressed() != False:
        Rotation.SetYaw( -m_fElapsedTime )

    if m_pInput.GetKeyState( VK_UP ).IsPressed() != False:
        Rotation.SetPitch( m_fElapsedTime )

    if m_pInput.GetKeyState( VK_DOWN ).IsPressed() != False:
        Rotation.SetPitch( -m_fElapsedTime )

    if m_pInput.GetKeyState( VK_FORWARD ).IsPressed() != False:
        Movement.SetZ( m_fElapsedTime )

    if m_pInput.GetKeyState( VK_BACKWARD ).IsPressed() != False:
        Movement.SetZ( -m_fElapsedTime )

    if m_pInput.GetKeyState( VK_SLIDE_LEFT ).IsPressed() != False:
        Movement.SetX( m_fElapsedTime )

    if m_pInput.GetKeyState( VK_SLIDE_RIGHT ).IsPressed() != False:
        Movement.SetX( -m_fElapsedTime )

    UpdateCameraPosition( Movement, Rotation )

    if m_pInput.GetKeyState( VK_ADD ).IsPressed() != False:
        if g_pSceneManager.GetActiveCamera() != None:
            g_pGlobalIndicator.SetCameraMoveSpeedByKeyboard( Min( 1000.0, g_pGlobalIndicator.GetCameraMoveSpeedByKeyboard() * 1.01 ) )

    if m_pInput.GetKeyState( VK_SUBTRACT ).IsPressed() != False:
        if g_pSceneManager.GetActiveCamera() != None:
            g_pGlobalIndicator.SetCameraMoveSpeedByKeyboard( Max( 1.0, g_pGlobalIndicator.GetCameraMoveSpeedByKeyboard() * 0.99 ) )

    if m_pInput.GetKeyState( VK_MULTIPLY ).IsPressed() != False:
        if g_pSceneManager.GetActiveCamera() != None:
            g_pGlobalIndicator.SetCameraRotateSpeedByKeyboard( Min( 1000.0, g_pGlobalIndicator.GetCameraRotateSpeedByKeyboard() * 1.01 ) )

    if m_pInput.GetKeyState( VK_DIVIDE ).IsPressed() != False:
        if g_pSceneManager.GetActiveCamera() != None:
            g_pGlobalIndicator.SetCameraRotateSpeedByKeyboard( Max( 1.0, g_pGlobalIndicator.GetCameraRotateSpeedByKeyboard() * 0.99 ) )

    if m_pInput.GetKeyState( VK_F1 ).IsDown() != False:
        SEntityContainerProperty ResultListProperty( E_ENTITY_CONTAINER_TYPE_LIST, False )
        pLightList = g_pEntityFactory.CreateEntityContainer( ResultListProperty )

        SearchCondition: "SEntitySearchCondition" = None
        SearchCondition.SetTypeFilter( E_ENTITY_TYPE_FILTER_LIGHT )
        g_pSceneManager.SearchEntity( pLightList, SearchCondition )

        pEvent: "CEntityEvent" = None
        pEntity: "CEntity" = None

        for iIndex in range(0, pLightList.GetCount()):
            pEntity = pLightList.GetAt( iIndex )
            pEvent = NTL_NEW CEntityEvent

            pEvent.CreateFadeInOut( pEntity.GetUniqueID(), 0.1, GetCurrentAppTime() + 1.0, 3.0, 4.0, 3.0 )

            g_pSceneManager.InsertEvent( pEvent )

        g_pEntityFactory.DestroyEntityContainer( pLightList )

    if m_pInput.GetKeyState( VK_F2 ).IsDown() != False:
        OnCreateHeightMap( False )

    if m_pInput.GetKeyState( VK_F3 ).IsDown() != False:
        OnCreateHeightMap( True )

    if m_pInput.GetKeyState( VK_F4 ).IsDown() != False:
        CalculateVertexColor( None )

    if m_pInput.GetKeyState( VK_F5 ).IsDown() != False:
        ToggleAnimate()

        if IsAnimate() != False:
            m_pSceneManager.StartAnimation( 0.0 )
        else:
            m_pSceneManager.StopAnimation( 0.0 )

    if m_pInput.GetKeyState( VK_TAB ).IsDown() != False:
        if GetPropertySelectMode() == E_PROPERTY_SELECT_MODE_SELECT_ONCE:
            SetPropertySelectMode( E_PROPERTY_SELECT_MODE_SELECT_REMAIN )
        else:
            UnselectPreviousItem()

            SetPropertySelectMode( E_PROPERTY_SELECT_MODE_SELECT_ONCE )

    #
    # if( m_pInput->GetKeyState( VK_F8 )->IsDown() != FALSE )
    # {
    # ToggleRenderMode();
    # }
    if m_pInput.GetKeyState( VK_INSERT ).IsPressed() != False:
        match GetSelectedItem().eType:
            case E_ITEM_TYPE_NONE:
                case E_ITEM_TYPE_PROPERTY:
                    break

            case E_ITEM_TYPE_ENTITY:
                iUniqueID = GetSelectedItem().iUniqueID

                if iUniqueID == 0:
                    break

                pEntity = g_pSceneManager.GetEntity( iUniqueID )

                while pEntity != None and pEntity.GetCategory() == E_ENTITY_CATEGORY_INTERNAL:
                    pEntity = pEntity.GetParent()

                if pEntity == None:
                    break

                break

    if m_pInput.GetKeyState( VK_DELETE ).IsPressed() != False:
        match GetSelectedItem().eType:
            case E_ITEM_TYPE_NONE:
                case E_ITEM_TYPE_PROPERTY:
                    break

            case E_ITEM_TYPE_ENTITY:
                iUniqueID = GetSelectedItem().iUniqueID

                if iUniqueID == 0:
                    break

                pEntity = g_pSceneManager.GetEntity( iUniqueID )

                while pEntity != None and pEntity.GetCategory() == E_ENTITY_CATEGORY_INTERNAL:
                    pEntity = pEntity.GetParent()

                if pEntity == None:
                    break

                ExecuteDestroyEntityCommand()

                break

    if m_pInput.GetKeyState( VK_CONSOLE ).IsDown() != False:
        m_pInput.DisableAllKeyState()

        Dialog: "CConsoleDialog" = None

        iRet = Dialog.DoModal()

        if iRet == IDOK:
            pCommand = CEntityCommand.CreateCommand( RwChar(RwChar(Dialog.GetCommand())) )
            if pCommand != None:
                pCommand.Execute()
                CEntityCommand.DestroyCommand( pCommand )

        m_pInput.EnableAllKeyState()


#-----------------------------------------------------------------------------
# Name			: ProcessMouseState
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def ProcessMouseState(self) -> None:
    if m_pInput.IsCursorInClient():
        if m_pInput.GetKeyState( VK_LBUTTON ).IsDown() != False:
            OnLButtonDown()
        elif m_pInput.GetKeyState( VK_LBUTTON ).IsUp() != False:
            OnLButtonUp()
        elif m_pInput.GetKeyState( VK_LBUTTON ).IsPressed() != False:
            OnLButtonDrag()
        else:
            OnLButtonMove()

        # Right Button State

        if m_pInput.GetKeyState( VK_RBUTTON ).IsDown() != False:
            OnRButtonDown()
        elif m_pInput.GetKeyState( VK_RBUTTON ).IsUp() != False:
            OnRButtonUp()
        elif m_pInput.GetKeyState( VK_RBUTTON ).IsPressed() != False:
            OnRButtonDrag()
        else:
            OnRButtonMove()

    return


#-----------------------------------------------------------------------------
# Name			: OnLButtonDown
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

DOUBLE_CLICK_OFFSET = (1.0)
def OnLButtonDown(self) -> "RwBool":
    ScreenPosition: "RwV2d" = None
    m_pInput.GetMouseState().GetPosition( ScreenPosition )

    if ScreenPosition.x >= m_DownPositionLeft.x - DOUBLE_CLICK_OFFSET and ScreenPosition.x <= m_DownPositionLeft.x + DOUBLE_CLICK_OFFSET and ScreenPosition.y >= m_DownPositionLeft.y - DOUBLE_CLICK_OFFSET and ScreenPosition.y <= m_DownPositionLeft.y + DOUBLE_CLICK_OFFSET:
        fLastDownTime = 0.0

        if GetCurrentAppTime() <= fLastDownTime + DOUBLE_CLICK_OFFSET:
            m_iSelectOrder += 1

        fLastDownTime = GetCurrentAppTime()
    else:
        m_iSelectOrder = 0

        m_pInput.GetMouseState().GetPosition( m_DownPositionLeft )

    m_pInput.GetMouseState().BeginDragLeft()

    match GetSelectedItem().eType:
        case E_ITEM_TYPE_PROPERTY:
            if PickTerrain() == False:
                break

            ExecuteCreateEntityCommand()

            break

        case E_ITEM_TYPE_NONE:
            case E_ITEM_TYPE_ENTITY:
                if PickObject() == False:
                    UnselectItem()

                    break

                SelectItem( E_ITEM_TYPE_ENTITY, m_PickingInfo.GetEntity() )

                m_PickingInfo.GetLocalOffset( m_PickingOffset )

                CInstanceTreeCtrl.GetValidInstance().SelectEntityItem( m_PickingInfo.GetEntity() )

                break

    return True


#-----------------------------------------------------------------------------
# Name			: OnLButtonUp
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def OnLButtonUp(self) -> "RwBool":
    m_pInput.GetMouseState().EndDragLeft()
    m_pInput.GetMouseState().GetPosition( m_UpPositionLeft )

    match m_eEditMode:
        case E_EDIT_MODE_OBJECT_MOVE_XZ:
            case E_EDIT_MODE_OBJECT_MOVE_Y:
                case E_EDIT_MODE_OBJECT_ROTATE_X:
                    case E_EDIT_MODE_OBJECT_ROTATE_Y:
                        case E_EDIT_MODE_OBJECT_ROTATE_Z:
                            case E_EDIT_MODE_OBJECT_SCALE_XZ:
                                case E_EDIT_MODE_OBJECT_SCALE_Y:
                                    match m_ItemPreviousSelected.eType:
                                        case E_ITEM_TYPE_PROPERTY:
                                            if GetPropertySelectMode() == E_PROPERTY_SELECT_MODE_SELECT_REMAIN:
                                                UnselectItem()

                                                BackupSelectItem()
                                            else:
                                                UnselectItem()

                                            break

                                        case E_ITEM_TYPE_ENTITY:
                                            CInstanceTreeCtrl.GetValidInstance().UnselectEntityItem( m_PickingInfo.GetEntity() )

                                            break

                                    break

    return True


#-----------------------------------------------------------------------------
# Name			: OnLButtonDrag
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def OnLButtonDrag(self) -> "RwBool":
    m_pInput.GetMouseState().InDragLeft()

    m_pInput.GetMouseState().GetDifferenceLeft( m_OffsetLeft )
    if m_OffsetLeft.x == 0.0 and m_OffsetLeft.y == 0.0:
        return False

    match m_eEditMode:
        case E_EDIT_MODE_OBJECT_MOVE_XZ:
            return OnLButtonDragModeMoveXZ()

        case E_EDIT_MODE_OBJECT_MOVE_Y:
            return OnLButtonDragModeMoveY()

        case E_EDIT_MODE_OBJECT_ROTATE_X:
            return OnLButtonDragModeRotateX()

        case E_EDIT_MODE_OBJECT_ROTATE_Y:
            return OnLButtonDragModeRotateY()

        case E_EDIT_MODE_OBJECT_ROTATE_Z:
            return OnLButtonDragModeRotateZ()

        case E_EDIT_MODE_OBJECT_SCALE_XZ:
            return OnLButtonDragModeScaleXZ()

        case E_EDIT_MODE_OBJECT_SCALE_Y:
            return OnLButtonDragModeScaleY()

    return False


#-----------------------------------------------------------------------------
# Name			: OnLButtonDragModeMoveXZ
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def OnLButtonDragModeMoveXZ(self) -> "RwBool":
    bResult = False
    szStatusText = [None] * 256  # was RwChar[256]

    match GetSelectedItem().GetType():
        case E_ITEM_TYPE_ENTITY:
            if PickTerrain() != False:
                pSelectedEntity = g_pSceneManager.GetEntity( GetSelectedItem().GetUniqueID() )
                if pSelectedEntity == None:
                    return False

                SLocation3D sLocation( m_PickingInfo.GetLocation() )
                m_pSceneManager.GetHeight( sLocation )

                ExecuteMoveEntityCommand( pSelectedEntity.GetUniqueID(), sLocation, False, False )

                rwsprintf( szStatusText, RWSTRING( "Move \"%s\" to Position (%.1f, %.1f, %.1f)" ), pSelectedEntity.GetName().GetBuffer(), sLocation.GetX(), sLocation.GetY(), sLocation.GetZ() )

                bResult = True
            else:
                rwsprintf( szStatusText, RWSTRING( "Move \"%s\"" ), m_PickingInfo.GetEntity().GetNameBuffer() )

            break

        case _:
            if PickTerrain() != False:
                rwsprintf( szStatusText, RWSTRING( "Move (%.1f, %.1f, %.1f)" ), m_PickingInfo.GetLocation().GetX(), m_PickingInfo.GetLocation().GetY(), m_PickingInfo.GetLocation().GetZ() )
            else:
                rwsprintf( szStatusText, RWSTRING( "Move" ) )

    SetStatusText( szStatusText )

    return bResult


#-----------------------------------------------------------------------------
# Name			: OnLButtonDragModeMoveY
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def OnLButtonDragModeMoveY(self) -> "RwBool":
    bResult = False
    szStatusText = [None] * 256  # was RwChar[256]

    match GetSelectedItem().GetType():
        case E_ITEM_TYPE_ENTITY:
            pCameraEntity = g_pSceneManager.GetActiveCamera()
            if pCameraEntity == None:
                return False

            pSelectedEntity = g_pSceneManager.GetEntity( GetSelectedItem().GetUniqueID() )
            if pSelectedEntity == None:
                return False

            SLocation3D SelectedLocation( *(pSelectedEntity.GetPosition().GetLocation()) )
            SLocation3D CameraLocation( *(pCameraEntity.GetPosition().GetLocation()) )
            fDistance = SelectedLocation.GetDistance( CameraLocation ) * -m_OffsetLeft.y * m_fEntityMovementSpeed
            SLocation3D Movement( 0.0, fDistance, 0.0 )

            ExecuteMoveEntityCommand( pSelectedEntity.GetUniqueID(), Movement, True, False )

            rwsprintf( szStatusText, RWSTRING( "Move \"%s\" to Position(%.1f, %.1f, %.1f)" ), pSelectedEntity.GetName().GetBuffer(), pSelectedEntity.GetPosition().GetLocation().GetX(), pSelectedEntity.GetPosition().GetLocation().GetY(), pSelectedEntity.GetPosition().GetLocation().GetZ() )

            bResult = True

            break

        case _:
            if PickTerrain() != False:
                rwsprintf( szStatusText, RWSTRING( "Move to Position(%.1f, %.1f, %.1f)" ), m_PickingInfo.GetLocation().GetX(), m_PickingInfo.GetLocation().GetY(), m_PickingInfo.GetLocation().GetZ() )
            else:
                rwsprintf( szStatusText, RWSTRING( "Move" ) )

    SetStatusText( szStatusText )

    return bResult


#-----------------------------------------------------------------------------
# Name			: OnLButtonDragModeRotateY
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def OnLButtonDragModeRotateY(self) -> "RwBool":
    bResult = False
    szStatusText = [None] * 256  # was RwChar[256]

    match GetSelectedItem().GetType():
        case E_ITEM_TYPE_ENTITY:
            pSelectedEntity = g_pSceneManager.GetEntity( GetSelectedItem().GetUniqueID() )
            if pSelectedEntity == None:
                return False

            fDistance = m_OffsetLeft.x * m_fEntityRotationSpeed
            SRotation3D Rotatation( 0.0, fDistance, 0.0 )

            ExecuteRotateEntityCommand( pSelectedEntity.GetUniqueID(), Rotatation, True, False )

            rwsprintf( szStatusText, RWSTRING( "Rotate \"%s\" to Direction(%.1f, %.1f, %.1f)" ), pSelectedEntity.GetName().GetBuffer(), NormalizeDegree( pSelectedEntity.GetPosition().GetRotation().GetYaw() ), NormalizeDegree( pSelectedEntity.GetPosition().GetRotation().GetPitch() ), NormalizeDegree( pSelectedEntity.GetPosition().GetRotation().GetRoll() ) )

            bResult = True

            break

        case _:
            rwsprintf( szStatusText, RWSTRING( "Rotate " ) )

    SetStatusText( szStatusText )

    return bResult


#-----------------------------------------------------------------------------
# Name			: OnLButtonDragModeRotateX
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def OnLButtonDragModeRotateX(self) -> "RwBool":
    bResult = False
    szStatusText = [None] * 256  # was RwChar[256]

    match GetSelectedItem().GetType():
        case E_ITEM_TYPE_ENTITY:
            pSelectedEntity = g_pSceneManager.GetEntity( GetSelectedItem().GetUniqueID() )
            if pSelectedEntity == None:
                return False

            fDistance = -m_OffsetLeft.y * m_fEntityRotationSpeed
            SRotation3D Rotatation( fDistance, 0.0, 0.0 )

            ExecuteRotateEntityCommand( pSelectedEntity.GetUniqueID(), Rotatation, True, False )

            rwsprintf( szStatusText, RWSTRING( "Rotate \"%s\" to Direction(%.1f, %.1f, %.1f)" ), pSelectedEntity.GetName().GetBuffer(), NormalizeDegree( pSelectedEntity.GetPosition().GetRotation().GetYaw() ), NormalizeDegree( pSelectedEntity.GetPosition().GetRotation().GetPitch() ), NormalizeDegree( pSelectedEntity.GetPosition().GetRotation().GetRoll() ) )

            bResult = True

            break

        case _:
            rwsprintf( szStatusText, RWSTRING( "Rotate " ) )

    SetStatusText( szStatusText )

    return bResult


#-----------------------------------------------------------------------------
# Name			: OnLButtonDragModeRotateZ
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def OnLButtonDragModeRotateZ(self) -> "RwBool":
    bResult = False
    szStatusText = [None] * 256  # was RwChar[256]

    match GetSelectedItem().GetType():
        case E_ITEM_TYPE_ENTITY:
            pSelectedEntity = g_pSceneManager.GetEntity( GetSelectedItem().GetUniqueID() )
            if pSelectedEntity == None:
                return False

            fDistance = m_OffsetLeft.x * m_fEntityRotationSpeed
            SRotation3D Rotatation( 0.0, 0.0, fDistance )

            ExecuteRotateEntityCommand( pSelectedEntity.GetUniqueID(), Rotatation, True, False )

            rwsprintf( szStatusText, RWSTRING( "Rotate \"%s\" to Direction(%.1f, %.1f, %.1f)" ), pSelectedEntity.GetName().GetBuffer(), NormalizeDegree( pSelectedEntity.GetPosition().GetRotation().GetYaw() ), NormalizeDegree( pSelectedEntity.GetPosition().GetRotation().GetPitch() ), NormalizeDegree( pSelectedEntity.GetPosition().GetRotation().GetRoll() ) )

            bResult = True

            break

        case _:
            rwsprintf( szStatusText, RWSTRING( "Rotate " ) )

    SetStatusText( szStatusText )

    return bResult


#-----------------------------------------------------------------------------
# Name			: OnLButtonDragModeScaleXZ
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def OnLButtonDragModeScaleXZ(self) -> "RwBool":
    bResult = False

    return bResult


#-----------------------------------------------------------------------------
# Name			: OnLButtonDragModeScaleXZ
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def OnLButtonDragModeScaleY(self) -> "RwBool":
    bResult = False
    szStatusText = [None] * 256  # was RwChar[256]

    match GetSelectedItem().GetType():
        case E_ITEM_TYPE_ENTITY:
            pSelectedEntity = g_pSceneManager.GetEntity( GetSelectedItem().GetUniqueID() )
            if pSelectedEntity == None:
                return False

            SLocation3D SelectedLocation( *(pSelectedEntity.GetPosition().GetLocation()) )

            pCameraEntity = g_pSceneManager.GetActiveCamera()
            if pCameraEntity == None:
                return False

            SLocation3D CameraLocation( *(pCameraEntity.GetPosition().GetLocation()) )

            fDistance = SelectedLocation.GetDistance( CameraLocation ) * (m_OffsetLeft.x - m_OffsetLeft.y) * m_fEntityScaleSpeed

            SLocation3D Scale( fDistance, fDistance, fDistance )

            ExecuteScaleEntityCommand( GetSelectedItem().GetUniqueID(), Scale, True, False )

            rwsprintf( szStatusText, RWSTRING( "Scale \"%s\" Size(%.1f, %.1f, %.1f)" ), pSelectedEntity.GetName().GetBuffer(), pSelectedEntity.GetScale().GetX(), pSelectedEntity.GetScale().GetY(), pSelectedEntity.GetScale().GetZ() )

            break

        case _:
            rwsprintf( szStatusText, RWSTRING( "Scale " ) )

    SetStatusText( szStatusText )

    return bResult


#-----------------------------------------------------------------------------
# Name			: OnLButtonMove
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def OnLButtonMove(self) -> "RwBool":
    szStatusText = [None] * 256  # was RwChar[256]

    match GetSelectedItem().eType:
        case E_ITEM_TYPE_PROPERTY:
            if PickTerrain() != False:
                rwsprintf( szStatusText, RWSTRING( "Deploy \"%s\" Position(%.1f, %.1f, %.1f)" ), GetSelectedItem().Name, m_PickingInfo.GetLocation().GetX(), m_PickingInfo.GetLocation().GetY(), m_PickingInfo.GetLocation().GetZ() )
            else:
                rwsprintf( szStatusText, RWSTRING( "Deploy \"%s\"" ), GetSelectedItem().Name )

            break

        case _:
            if PickObject() != False:
                rwsprintf( szStatusText, RWSTRING( "\"%s\" Position(%.1f, %.1f, %.1f)" ), m_PickingInfo.GetEntity().GetName().GetBuffer(), m_PickingInfo.GetLocation().GetX(), m_PickingInfo.GetLocation().GetY(), m_PickingInfo.GetLocation().GetZ() )
            elif PickTerrain() != False:
                rwsprintf( szStatusText, RWSTRING( "\"%s\" Position(%.1f, %.1f, %.1f)" ), m_PickingInfo.GetEntity().GetName().GetBuffer(), m_PickingInfo.GetLocation().GetX(), m_PickingInfo.GetLocation().GetY(), m_PickingInfo.GetLocation().GetZ() )
            else:
                rwstrcpy( szStatusText, RWSTRING( "" ) )

            break

    SetStatusText( szStatusText )

    return True


#-----------------------------------------------------------------------------
# Name			: OnRButtonDown
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def OnRButtonDown(self) -> "RwBool":
    if m_pInput.GetMouseState().IsDraggingLeft() != False:
        ToggleEditMode()

        return True

    m_pInput.GetMouseState().BeginDragRight()
    m_pInput.GetMouseState().GetPosition( m_DownPositionRight )
    m_fWheelOffset = 0.0

    m_pInput.GetMouseState().BeginDragRight()

    match GetCameraMovementMode():
        case E_CAMERA_MOVEMENT_MODE_TOP:
            g_pSceneManager.Convert2DTo3D( RwV2d(m_pInput.GetMouseState().GetPosition()), m_CameraTopViewLocation )

            break

    return True


#-----------------------------------------------------------------------------
# Name			: OnRButtonUp
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def OnRButtonUp(self) -> "RwBool":
    m_pInput.GetMouseState().EndDragRight()
    m_pInput.GetMouseState().GetPosition( m_UpPositionRight )

    return True


#-----------------------------------------------------------------------------
# Name			: OnRButtonDrag
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def OnRButtonDrag(self) -> "RwBool":
    m_pInput.GetMouseState().InDragRight()

    match GetCameraMovementMode():
        case E_CAMERA_MOVEMENT_MODE_FREE:
            Difference: "RwV2d" = None
            m_pInput.GetMouseState().GetDifferenceRight( Difference )
            if Difference.x == 0.0 and Difference.y == 0.0:
                return False

            SRotation3D Rotation( Difference.x * MOUSE_DRAG_ROTATE_SPEED, -Difference.y * MOUSE_DRAG_ROTATE_SPEED, 0.0 )

            ExecuteRotateCameraEntityCommand( Rotation )

            break

        case E_CAMERA_MOVEMENT_MODE_TOP:
            Location: "SLocation3D" = None
            Movement: "SLocation3D" = None

            g_pSceneManager.Convert2DTo3D( RwV2d(m_pInput.GetMouseState().GetPosition()), Location )

            Movement.Set( m_CameraTopViewLocation )
            Movement.Sub( Location )
            Movement.SetY( 0.0 )

            ExecuteMoveCameraEntityCommand( Movement )

            break

    return True


#-----------------------------------------------------------------------------
# Name			: OnRButtonMove
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def OnRButtonMove(self) -> "RwBool":
    if GetCameraMovementMode() == E_CAMERA_MOVEMENT_MODE_FREE:
        Movement: "SLocation3D" = None
        Movement.x = 0.0
        Movement.y = 0.0
        Movement.z = -m_pInput.GetMouseState().GetWheelDiffence() * MOUSE_DRAG_MOVE_SPEED

        if Movement.IsEqual( SLocation3D.LOCATION_DEFAULT ) == False:
            UpdateCameraPosition( Movement, None )
    elif GetCameraMovementMode() == E_CAMERA_MOVEMENT_MODE_TOP:
        Movement: "SLocation3D" = None
        Movement.x = 0.0
        Movement.y = -m_pInput.GetMouseState().GetWheelDiffence() * MOUSE_DRAG_MOVE_SPEED
        Movement.z = 0.0

        if Movement.IsEqual( SLocation3D.LOCATION_DEFAULT ) == False:
            UpdateCameraPosition( Movement, None )

    return True


#-----------------------------------------------------------------------------
# Name			: UpdateCameraPosition
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def UpdateCameraPosition(self, pMovement, pRotation) -> "RwBool":
    pCameraEntity = g_pSceneManager.GetActiveCamera()
    if pCameraEntity == None:
        return True

    SLocation3D CameraFront( *(pCameraEntity.GetFront()) )
    SLocation3D CameraUp( *(pCameraEntity.GetUp()) )
    SLocation3D CameraLeft( *(pCameraEntity.GetLeft()) )
    CameraMovement: "SLocation3D" = None

    fMoveSpeed = g_pGlobalIndicator.GetCameraMoveSpeedByKeyboard()
    fRotateSpeed = g_pGlobalIndicator.GetCameraRotateSpeedByKeyboard()

    match GetCameraMovementMode():
        case E_CAMERA_MOVEMENT_MODE_FREE:
            if pMovement != None:
                CameraFront.Scale( pMovement.z * fMoveSpeed )
                CameraMovement.Set( CameraFront )

                CameraUp.Scale( pMovement.y * fMoveSpeed )
                CameraMovement.Add( CameraUp )

                CameraLeft.Scale( pMovement.x * fMoveSpeed )
                CameraMovement.Add( CameraLeft )

                if CameraMovement.IsEqual( SLocation3D.LOCATION_DEFAULT ) == False:
                    ExecuteMoveCameraEntityCommand( CameraMovement )

            if pRotation != None:
                if pRotation.IsEqual( SRotation3D.ROTATION_DEFAULT ) == False:
                    pRotation.Scale( fRotateSpeed )
                    ExecuteRotateCameraEntityCommand( pRotation )

            break

        case E_CAMERA_MOVEMENT_MODE_TOP:
            if pMovement != None:
                CameraFront.Scale( pMovement.y * fMoveSpeed )
                CameraMovement.Set( CameraFront )

                CameraUp.Scale( pMovement.z * fMoveSpeed )
                CameraMovement.Add( CameraUp )

                CameraLeft.Scale( pMovement.x * fMoveSpeed )
                CameraMovement.Add( CameraLeft )

                if CameraMovement.IsEqual( SLocation3D.LOCATION_DEFAULT ) == False:
                    ExecuteMoveCameraEntityCommand( CameraMovement )

            if pRotation != None:
                pRotation.SetPitch( 0.0 )
                pRotation.SetRoll( 0.0 )

                if pRotation.IsEqual( SRotation3D.ROTATION_DEFAULT ) == False:
                    pRotation.Scale( fRotateSpeed )

                    ExecuteRotateCameraEntityCommand( pRotation )

            break

    return True


#-----------------------------------------------------------------------------
# Name			: OnTopView
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def OnTopView(self) -> "RwBool":
    pCameraEntity = g_pSceneManager.GetActiveCamera()
    if pCameraEntity == None:
        return False

    SRotation3D CameraRotation( *(pCameraEntity.GetPosition().GetRotation()) )

    CameraRotation.SetYaw( 0.0 )
    CameraRotation.SetPitch( +90.0 )

    ExecuteDirectionCameraEntityCommand( CameraRotation )

    m_eCameraMovementMode = E_CAMERA_MOVEMENT_MODE_TOP

    return True


#-----------------------------------------------------------------------------
# Name			: OnFreeView
# Desc			:
# Privilege	: protected
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def OnFreeView(self) -> "RwBool":
    m_eCameraMovementMode = E_CAMERA_MOVEMENT_MODE_FREE

    return True


#-----------------------------------------------------------------------------
# Name			: OnCreateHeightMap
# Desc			:
# Privilege	: public
# Parameter	:
# Return		:
#-----------------------------------------------------------------------------

def OnCreateHeightMap(self, bLoadFromFile) -> "RwBool":
    if m_pSceneManager == None:
        return False

    return m_pSceneManager.CreateHeightMap( 1.0, bLoadFromFile )


#*****************************************************************************
#
# End of File : CEditorApplication_Input.cpp
#
#*****************************************************************************
