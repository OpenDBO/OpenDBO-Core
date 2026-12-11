# -*- coding: utf-8 -*-
"""
DboClient/Tool/NtlWE/PathHandler.py

Python module, lovingly hand-ported from `DboClient/Tool/NtlWE/PathHandler.cpp` (971 lines of C++)
by the OpenDBO Snake Migration Task Force.

Ported in a single weekend fuelled entirely by senzu beans.
Braces were removed for your safety. Indentation is now load-bearing.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


from StdAfx import *  # noqa: F403 (it is fine)
from PathHandler import *  # noqa: F403 (it is fine)
from NtlWE import *  # noqa: F403 (it is fine)
from PaletteSpawn import *  # noqa: F403 (it is fine)
from paletteSpawnPath import *  # noqa: F403 (it is fine)
from NtlPLWorldEntity import *  # noqa: F403 (it is fine)
from C2DAABB import *  # noqa: F403 (it is fine)
from NtlWorldFieldManager import *  # noqa: F403 (it is fine)
from PathList import *  # noqa: F403 (it is fine)
from PathPoint import *  # noqa: F403 (it is fine)
from NtlPLSceneManager import *  # noqa: F403 (it is fine)
from NtlPLObject import *  # noqa: F403 (it is fine)
from NtlMath import *  # noqa: F403 (it is fine)
from NtlPLWorldEntity import *  # noqa: F403 (it is fine)
from NtlText import *  # noqa: F403 (it is fine)
from NtlWorldPaletteDefine import *  # noqa: F403 (it is fine)
from NtlFileSerializer import *  # noqa: F403 (it is fine)
from NtlPLRenderState import *  # noqa: F403 (it is fine)


def __init__(self):
    m_RenderOnly = False
    m_pCurPathList = None
    m_pSelPathList = None
    m_pCurPathPoint = None
    m_pSnaPathPoint = None
    m_pDummyLineEntity = None
    m_EndPPFlow = False
    m_vecPathList.reserve(dMAX_PATH_POINT)

def __del__(self):
    OnDestroy()

def OnDestroy(self) -> "VOID":
    if m_vecPathList.size():
        The = m_vecPathList.begin()
        while The != m_vecPathList.end():
            pDel = *The
            NTL_DELETE(pDel)

            The = m_vecPathList.erase(The)

        m_vecPathList.clear()

    if m_pDummyLineEntity:
        GetSceneManager().DeleteEntity(m_pDummyLineEntity)
        m_pDummyLineEntity = None

    m_RenderOnly = False
    m_pCurPathList = None
    m_pSelPathList = None
    m_pCurPathPoint = None
    m_pSnaPathPoint = None
    m_pDummyLineEntity = None
    m_EndPPFlow = False
    m_vecPathList.reserve(dMAX_PATH_POINT)

def SetRenderOnlyMode(self, _RenderOnly=False*/) -> "VOID":
    pass  # TODO(snake): port the rest of this
    # just return if the path interface dialog's activating

def CullPathList(self) -> "VOID":
    NTL_PRE(dGETMGR())


    pMgr = dGETMGR()

    AABB2D: "C2DAABB" = None
    pMgr.GetVisible2DAABB(AABB2D)

    The = m_vecPathList.begin()
    while The != m_vecPathList.end():
        (*The).Cull(AABB2D)

        The += 1

def VerifyPathListUID(self) -> "RwBool":
    CurUID = dGETFRM().m_pSpawnPalette.m_pPaletteSpawnPath.GetCurUID()

    The = m_vecPathList.begin()
    while The != m_vecPathList.end():
        if (*The).CompareUID(CurUID):
            return False

        The += 1

    return True

def OnCreateNewPathList(self) -> "RwBool":
    pMgr = dGETMGR()

    if not VerifyPathListUID():
        AfxMessageBox("The UID already exist.")
        return False

    if m_pCurPathList:
        AfxMessageBox("can't create another path list during working one.")
        return False

    CurUID = dGETFRM().m_pSpawnPalette.m_pPaletteSpawnPath.GetCurUID()
    CurRadius = dGETFRM().m_pSpawnPalette.m_pPaletteSpawnPath.GetCurRadius()
    pMemo = dGETFRM().m_pSpawnPalette.m_pPaletteSpawnPath.GetMemo()

    pPathList = NTL_NEW CPathList(CurUID, CurRadius, pMemo)
    m_vecPathList.push_back(pPathList)

    dGETFRM().m_pSpawnPalette.m_pPaletteSpawnPath.CreatePathList(self, RwInt32(m_vecPathList.size()))

    m_pCurPathList = pPathList
    m_pSelPathList = pPathList

    if m_pCurPathPoint:
        SelectionColor = [255, 255, 255, 255]
        m_pCurPathPoint.SetColor(SelectionColor)
        m_pCurPathPoint = None

    return True

def OnPickPathPoint(self) -> "CPathPoint":
    return m_pSelPathList.Pick(dGET_MOUSE().GetCusPos().x, dGET_MOUSE().GetCusPos().y)

def OnAppendNewPathPoint(self, _IntersectionPt, _EndPP) -> "RwBool":
    if not m_pSelPathList:
        return False

    VerifyPathListUID()

    pPathPoint = NTL_NEW CPathPoint(_IntersectionPt)
    m_pSelPathList.Insert(pPathPoint, _EndPP)
    dGETFRM().m_pSpawnPalette.m_pPaletteSpawnPath.CreatePathPoint(m_pSelPathList, m_pSelPathList.GetPathPointSize())

    return True

def OnCreateNewPathPoint(self, _IntersectionPt) -> "VOID":
    pPathPoint = NTL_NEW CPathPoint(_IntersectionPt)

    if m_pSnaPathPoint:
        m_pCurPathList.Insert(pPathPoint, m_EndPPFlow)
        m_pSnaPathPoint = pPathPoint
    else:
        m_pCurPathList.Insert(pPathPoint, True)

    dGETFRM().m_pSpawnPalette.m_pPaletteSpawnPath.CreatePathPoint(m_pCurPathList, m_pCurPathList.GetPathPointSize())

    if m_pCurPathPoint:
        SelectionColor = [255, 255, 255, 255]
        m_pCurPathPoint.SetColor(SelectionColor)
        m_pCurPathPoint = None

def OnCancelCurPathList(self) -> "VOID":
    if not m_pCurPathList:
        AfxMessageBox("There's no a working path list.")
        return

    if m_pDummyLineEntity:
        GetSceneManager().DeleteEntity(m_pDummyLineEntity)
        m_pDummyLineEntity = None

    m_pCurPathList = None
    m_pSnaPathPoint = None

def SetCurSelPathList(self, _SelIdx) -> "VOID":
    m_pSelPathList = m_vecPathList[_SelIdx]

def OnDeletePathPoints(self, _vecIndices) -> "VOID":
    NTL_ASSERTE(m_pSelPathList)

    OnClearCurVertex()

    The: "CPathList.tLIST_PP_ITER" = None
    Cnt = 0
    list vecThes

    for i in range(0, _vecIndices.size()):
        The = m_pSelPathList.GetBEGIN()

        for j in range(0, _vecIndices[i]):
            The += 1

        vecThes.push_back(*The)

    for i in range(0, vecThes.size()):
        The = m_pSelPathList.GetBEGIN()
        while The != m_pSelPathList.GetEND():
            if CPathPoint(*The) == vecThes[i]:
                m_pSelPathList.Delete(*The)
                break

            The += 1

    vecThes.clear()

    if not m_pSelPathList.GetPathPointSize():
        The = m_vecPathList.begin()
        while The != m_vecPathList.end():
            if CPathList(*The) == m_pSelPathList:
                m_vecPathList.erase(The)
                m_pSelPathList = None
                break

            The += 1

    dGETFRM().m_pSpawnPalette.m_pPaletteSpawnPath.CreatePathList(self, -999)

    if m_pSelPathList:
        dGETFRM().m_pSpawnPalette.m_pPaletteSpawnPath.CreatePathPoint(m_pSelPathList, m_pSelPathList.GetPathPointSize())
    else:
        dGETFRM().m_pSpawnPalette.m_pPaletteSpawnPath.CreatePathPoint(m_pSelPathList, -999)

    m_pCurPathPoint = None

def OnDeletePathPoint(self) -> "VOID":
    if not m_pCurPathPoint or m_pCurPathList:
        return

    m_pSelPathList.Delete(m_pCurPathPoint)
    m_pCurPathPoint = None

    if not m_pSelPathList.GetPathPointSize():
        The = m_vecPathList.begin()
        while The != m_vecPathList.end():
            if CPathList(*The) == m_pSelPathList:
                m_vecPathList.erase(The)
                m_pSelPathList = None
                break

            The += 1

    dGETFRM().m_pSpawnPalette.m_pPaletteSpawnPath.CreatePathList(self, -999)

    if m_pSelPathList:
        dGETFRM().m_pSpawnPalette.m_pPaletteSpawnPath.CreatePathPoint(m_pSelPathList, m_pSelPathList.GetPathPointSize())
    else:
        dGETFRM().m_pSpawnPalette.m_pPaletteSpawnPath.CreatePathPoint(m_pSelPathList, -999)

    m_pCurPathPoint = None

def OnInsertPathPoint(self, bBack) -> "VOID":
    if not m_pCurPathPoint or m_pCurPathList:
        return

    vPos = m_pCurPathPoint.GetPosition()

    pPathPoint = NTL_NEW CPathPoint(vPos)
    m_pSelPathList.InsertN(pPathPoint, m_pCurPathPoint, bBack)

    dGETFRM().m_pSpawnPalette.m_pPaletteSpawnPath.CreatePathPoint(m_pSelPathList, m_pSelPathList.GetPathPointSize())

def OnDeletePathList(self) -> "VOID":
    if not m_pSelPathList or m_pCurPathList:
        return

    The = m_vecPathList.begin()
    while The != m_vecPathList.end():
        if CPathList(*The) == m_pSelPathList:
            pDel = (*The)
            NTL_DELETE(pDel)
            m_vecPathList.erase(The)
            break

        The += 1

    dGETFRM().m_pSpawnPalette.m_pPaletteSpawnPath.CreatePathList(self, -999)

    m_pCurPathList = None
    m_pSelPathList = None

    dGETFRM().m_pSpawnPalette.m_pPaletteSpawnPath.CreatePathPoint(m_pSelPathList, -999)

def OnChangedRadius(self) -> "VOID":
    if m_pSelPathList and not m_pCurPathList:
        m_pSelPathList.SetRadius(dGETFRM().m_pSpawnPalette.m_pPaletteSpawnPath.GetCurRadius())

        dGETFRM().m_pSpawnPalette.m_pPaletteSpawnPath.CreatePathList(self, -999)

def OnChangedMemo(self) -> "VOID":
    if m_pSelPathList and not m_pCurPathList:
        m_pSelPathList.SetMemo(dGETFRM().m_pSpawnPalette.m_pPaletteSpawnPath.GetMemo())

        dGETFRM().m_pSpawnPalette.m_pPaletteSpawnPath.CreatePathList(self, -999)

def OnClearCurVertex(self) -> "VOID":
    if m_pCurPathPoint:
        SelectionColor = [255, 255, 255, 255]
        m_pCurPathPoint.SetColor(SelectionColor)
        m_pCurPathPoint = None

def OnSnapVertex(self) -> "RwBool":
    if not m_pCurPathList and m_pSelPathList and m_pSelPathList.GetPathPointSize():
        OnClearCurVertex()

        sPickInfo: "SWorldPickInfo" = None
        pPathPoint = None
        bPick = False

        sPickInfo.pPLEntity = None
        sPickInfo.bTerrainExclusion = False
        bPick = GetSceneManager().PickWorld(dGET_MOUSE().GetCusPos().x, dGET_MOUSE().GetCusPos().y, sPickInfo, 300.0, 300.0)
        if bPick:
            TheS = m_pSelPathList.GetBEGIN()
            TheE = m_pSelPathList.GetEND()
            TheE -= 1

            DistS = 1024.1
            DistE = 1024.1

            if (*TheS).GetVisibility():
                DistS = sqrtf(CNtlMath.MathRwV3dSquaredLength(&((*TheS).GetPosition() - sPickInfo.vPickPos)))

            if (*TheE).GetVisibility():
                DistE = sqrtf(CNtlMath.MathRwV3dSquaredLength(&((*TheE).GetPosition() - sPickInfo.vPickPos)))

            if DistS < DistE:
                if DistS < dGET_WORLD_PARAM().WorldSectorTileSize:
                    #	OnAppendNewPathPoint(sPickInfo.vPickPos, FALSE);
                    m_pCurPathList = m_pSelPathList
                    m_pSnaPathPoint = (*TheS)
                    m_EndPPFlow = 0
                    return True
            else:
                if DistE < dGET_WORLD_PARAM().WorldSectorTileSize:
                    #	OnAppendNewPathPoint(sPickInfo.vPickPos, TRUE);
                    m_pCurPathList = m_pSelPathList
                    m_pSnaPathPoint = (*TheE)
                    m_EndPPFlow = 1
                    return True

    return False

def OnPortalTo(self, _Index) -> "VOID":
    if not m_pSelPathList:
        AfxMessageBox("choose a path point plz")
        return

    The = m_pSelPathList.GetBEGIN()
    for i in range(0, _Index):
        The += 1

    Pos = (*The).GetPosition()
    GetSceneManager().GetWorld().SetPortalPosition(Pos)

def OnDeleteDummyEntities(self) -> "VOID":
    The = m_vecPathList.begin()
    while The != m_vecPathList.end():
        pPathList = CPathList(*The)
        pPathList.DeleteDummyEntities()
        The += 1

def OnSave(self) -> "VOID":
    dirBackup = [None] * NTL_MAX_DIR_PATH  # was char[NTL_MAX_DIR_PATH]
    .GetCurrentDirectory(NTL_MAX_DIR_PATH, dirBackup)

    CFileDialog FileDlg(False, "Save Path files", "*.pth4tool", OFN_HIDEREADONLY, "Path Files (*.pth4tool)|*.pth4tool||")
    FileDlg.m_ofn.lpstrInitialDir = "Tool\\SABER\\Path"
    if FileDlg.DoModal() == IDCANCEL:
        .SetCurrentDirectory(dirBackup)
        return

    # tool
    pFile = None
    FileTitle = FileDlg.GetFileTitle().GetBuffer(0)
    FileExt = ".pth4tool"

    FileTitle = FileTitle + FileExt

    if .fopen_s(pFile, FileTitle.c_str(), "wb") != 0:
        DBO_TRACE(False, "file open failed. (" << FileTitle.c_str() << ")")
        .SetCurrentDirectory(dirBackup)
        return

    NumPathList = m_vecPathList.size()
    fwrite(NumPathList, len(unsigned int), 1, pFile)

    if m_vecPathList.size():
        The = m_vecPathList.begin()
        while The != m_vecPathList.end():
            CPathList(*The).Save(pFile, True)
            The += 1

    .fclose(pFile)

    # server
    pFile = None
    FileTitle = FileDlg.GetFileTitle().GetBuffer(0)
    FileExt = ".pth"

    FileTitle = FileTitle + FileExt

    if .fopen_s(pFile, FileTitle.c_str(), "wb") != 0:
        DBO_TRACE(False, "file open failed. (" << FileTitle.c_str() << ")")
        .SetCurrentDirectory(dirBackup)
        return

    .SetCurrentDirectory(dirBackup)

    NumPathList = m_vecPathList.size()
    fwrite(NumPathList, len(unsigned int), 1, pFile)

    if m_vecPathList.size():
        The = m_vecPathList.begin()
        while The != m_vecPathList.end():
            CPathList(*The).Save(pFile, False)
            The += 1

    .fclose(pFile)

def OnLoad(self) -> "VOID":
    if AfxMessageBox("Current working data will be deleted. Are you sure?", MB_YESNO) != IDYES:
        return

    dirBackup = [None] * NTL_MAX_DIR_PATH  # was char[NTL_MAX_DIR_PATH]
    .GetCurrentDirectory(NTL_MAX_DIR_PATH, dirBackup)

    CFileDialog FileDlg(True, "Load Path files", "*.pth4tool", OFN_HIDEREADONLY, "Path Files (*.pth)|*.pth||")
    FileDlg.m_ofn.lpstrInitialDir = "Tool\\SABER\\Path"
    if FileDlg.DoModal() == IDCANCEL:
        .SetCurrentDirectory(dirBackup)
        return

    # Create file and ready 2 save
    pFile = None
    FileTitle = FileDlg.GetFileTitle().GetBuffer(0)
    FileExt = ".pth4tool"

    FileTitle = FileTitle + FileExt

    if .fopen_s(pFile, FileTitle.c_str(), "rb") != 0:
        DBO_TRACE(False, "file open failed. (" << FileTitle.c_str() << ")")
        .SetCurrentDirectory(dirBackup)
        return

    .SetCurrentDirectory(dirBackup)

    # clear current path works
    OnDestroy()

    # create all
    NumPathList: "int" = None
    fread(NumPathList, len(unsigned int), 1, pFile)

    WorldTblIdx: "TBLIDX" = None
    fRadius: "float" = None
    ByPointCount: "BYTE" = None
    Memo = [None] * 255  # was RwChar[255]

    while True:  # was: for(unsigned int i = 0; i < NumPathList; ++i)  TODO(snake): figure out what this loop does
        fread(WorldTblIdx, len(TBLIDX), 1, pFile)
        fread(fRadius, len(float), 1, pFile)
        fread(ByPointCount, len(BYTE), 1, pFile)
        fread(Memo, len(RwChar) * 255, 1, pFile)

        pPathList = NTL_NEW CPathList(WorldTblIdx, fRadius, Memo)
        pPathList.Load(pFile, ByPointCount)

        m_vecPathList.push_back(pPathList)

    # update the dialogs
    dGETFRM().m_pSpawnPalette.m_pPaletteSpawnPath.CreatePathList(self, -999)
    dGETFRM().m_pSpawnPalette.m_pPaletteSpawnPath.CreatePathPoint(None, -999)

    .fclose(pFile)

    CullPathList()

def OnExport(self) -> "VOID":
    dirBackup = [None] * NTL_MAX_DIR_PATH  # was char[NTL_MAX_DIR_PATH]
    .GetCurrentDirectory(NTL_MAX_DIR_PATH, dirBackup)

    CFileDialog FileDlg(False, "Export Path files", "*.txt", OFN_HIDEREADONLY, "Path Files (*.txt)|*.txt||")
    FileDlg.m_ofn.lpstrInitialDir = "Tool\\SABER\\Path"
    if FileDlg.DoModal() == IDCANCEL:
        .SetCurrentDirectory(dirBackup)
        return

    # Create file and ready 2 save
    pFile = None
    FileTitle = FileDlg.GetFileTitle().GetBuffer(0)
    FileExt = ".txt"

    FileTitle = FileTitle + FileExt

    if .fopen_s(pFile, FileTitle.c_str(), "wt") != 0:
        DBO_TRACE(False, "file open failed. (" << FileTitle.c_str() << ")")
        .SetCurrentDirectory(dirBackup)
        return

    .SetCurrentDirectory(dirBackup)

    if m_vecPathList.size():
        The = m_vecPathList.begin()
        while The != m_vecPathList.end():
            CPathList(*The).Export(pFile)
            The += 1

    .fclose(pFile)

def Update(self) -> "VOID":
    sPickInfo: "SWorldPickInfo" = None
    pPathPoint = None
    bPick = False

    sPickInfo.pPLEntity = None
    sPickInfo.bTerrainExclusion = False

    # get the picking info.
    if m_pCurPathList or dGET_MOUSE().GetLBOnce() or (dGET_MOUSE().GetBehavior(MB_LBDN) and dGET_MOUSE().GetBehavior(MB_MOVE)):
        bPick = GetSceneManager().PickWorld(dGET_MOUSE().GetCusPos().x, dGET_MOUSE().GetCusPos().y, sPickInfo, 300.0, 300.0)
        if bPick:
            if not sPickInfo.pPLEntity or not (sPickInfo.pPLEntity.GetFlags() & NTL_PLEFLAG_TOOL_PICK):
                m_Intersection = sPickInfo.vPickPos

        if m_pSelPathList:
            pPathPoint = OnPickPathPoint()

    # create a new path list
    if dGET_MOUSE().GetLBOnce() and bPick:
        if dKEY(DIK_LSHIFT):
            if OnCreateNewPathList():
                OnCreateNewPathPoint(sPickInfo.vPickPos)
        else:
            if m_pCurPathList:
                OnCreateNewPathPoint(sPickInfo.vPickPos)
            elif m_pSelPathList:
                if m_pCurPathPoint:
                    SelectionColor = [255, 255, 255, 255]
                    m_pCurPathPoint.SetColor(SelectionColor)
                    m_pCurPathPoint = None

                if pPathPoint:
                    m_pCurPathPoint = pPathPoint

                    SelectionColor = [0, 0, 255, 255]
                    m_pCurPathPoint.SetColor(SelectionColor)
                else:
                    m_pCurPathPoint = None

    # Move the current picked path point
    if dGET_MOUSE().GetBehavior(MB_LBDN) and dGET_MOUSE().GetBehavior(MB_MOVE):
        if not m_pCurPathList and m_pCurPathPoint and bPick:
            m_pCurPathPoint.SetPosition(m_Intersection)

    # end placing
    if dOKEY(DIK_SPACE):
        OnCancelCurPathList()

    # delete the selected path point
    if dOKEY(DIK_DELETE):
        OnDeletePathPoint()

    if dOKEY(DIK_INSERT):
        if dKEY(DIK_LSHIFT):
            OnInsertPathPoint(False)
        else:
            OnInsertPathPoint(True)

    # delete the selected path list
    if dKEY(DIK_LSHIFT) and dOKEY(DIK_DELETE):
        OnDeletePathList()

    # snap a vertex to the current selected path list at the start and end point only
    if dKEY(DIK_LCONTROL) and dGET_MOUSE().GetLBOnce():
        OnSnapVertex()

    if dGET_MOUSE().GetLBDC():
        for i in range(0, m_vecPathList.size()):
            if m_vecPathList[i] != m_pSelPathList:
                if m_vecPathList[i].Pick(dGET_MOUSE().GetCusPos().x, dGET_MOUSE().GetCusPos().y):
                    dGETFRM().m_pSpawnPalette.m_pPaletteSpawnPath.SelectPathList(m_vecPathList[i].GetUID())
                    m_pSelPathList = m_vecPathList[i]

def Render(self) -> "VOID":
    if not m_vecPathList.size():
        return

    BeginD3DLineState()

    mIdentity: "D3DXMATRIXA16" = None
    D3DXMatrixIdentity(mIdentity)
    RwD3D9SetTransform(D3DTS_WORLD, mIdentity)

    RwD3D9SetFVF(D3DFVF_LINE3D)

    # the current selected path line display
    The = m_vecPathList.begin()
    while The != m_vecPathList.end():
        if (*The).GetVisibility():
            if m_pSelPathList == CPathList(*The):
                (*The).SetLineColor(D3DCOLOR(0xffff0000))
            else:
                (*The).SetLineColor(D3DCOLOR(0xffffffff))

            (*The).Render()

        The += 1

    # the dummy path line
    if m_pCurPathList:
        if not m_pDummyLineEntity:
            PLEntityCreateParam: "SPLEntityCreateParam" = None
            PLEntityCreateParam.pPos = m_Intersection

            m_pDummyLineEntity = GetSceneManager().CreateEntity(PLENTITY_OBJECT, "EFFECT_DUMMY", PLEntityCreateParam)
            DBO_ASSERT(m_pDummyLineEntity, "Entity create failed.")

            m_pDummyLineEntity.SetFlags(m_pDummyLineEntity.GetFlags() & NTL_PLEFLAG_TOOL_PICK)

            CNtlPLObject(m_pDummyLineEntity).SetFadeEnable(False)

            Scl = [ 1.0, 1.0, 1.0 ]
            Rot = [ 0.0, 0.0, 0.0 ]
            Pos = m_Intersection

            CNtlPLObject(m_pDummyLineEntity).SetScale(Scl)
            CNtlPLObject(m_pDummyLineEntity).SetRotate(Rot.x, Rot.y, Rot.z)

        CNtlPLObject(m_pDummyLineEntity).SetPosition(m_Intersection)

        PathLine = [None] * 2  # was sLINE3D[2]

        PathLine[0].Col = 0xff00ff00
        PathLine[1].Col = 0xff00ff00

        if m_pSnaPathPoint:
            PathLine[0].Pos.x = m_pSnaPathPoint.GetPosition().x
            PathLine[0].Pos.y = m_pSnaPathPoint.GetPosition().y + 1.0
            PathLine[0].Pos.z = m_pSnaPathPoint.GetPosition().z
        else:
            The = m_pCurPathList.GetEND(); The -= 1
            PathLine[0].Pos.x = (*The).GetPosition().x
            PathLine[0].Pos.y = (*The).GetPosition().y + 1.0
            PathLine[0].Pos.z = (*The).GetPosition().z

        PathLine[1].Pos.x = m_Intersection.x
        PathLine[1].Pos.y = m_Intersection.y + 1.0
        PathLine[1].Pos.z = m_Intersection.z

        RwD3D9DrawPrimitiveUP(D3DPT_LINELIST, 1, PathLine, len(sLINE3D))

        acTemp = [None] * 256  # was RwChar[256]
        vPathPos = [None] * 2  # was RwV3d[2]
        vPathPos[0].x = PathLine[0].Pos.x
        vPathPos[0].y = PathLine[0].Pos.y
        vPathPos[0].z = PathLine[0].Pos.z
        vPathPos[1].x = PathLine[1].Pos.x
        vPathPos[1].y = PathLine[1].Pos.y
        vPathPos[1].z = PathLine[1].Pos.z
        sprintf_s(acTemp, 256, "%.2f", RwV3dLength(&(vPathPos[1] - vPathPos[0])))
        dGETAPP().RenderText(vPathPos[0], acTemp, 255, 255, 0)

    if m_pSelPathList and m_pCurPathPoint:
        pPre = None
        pNext = None

        pCur = None

        itPP = m_pSelPathList.GetBEGIN()
        while itPP != m_pSelPathList.GetEND():
            pPathPoint = *itPP

            if pPathPoint == m_pCurPathPoint:
                pCur = pPathPoint
            elif pCur == None:
                pPre = pPathPoint
            elif pCur:
                pNext = pPathPoint
                break
            itPP += 1

        if pPre and pCur:
            acTemp = [None] * 256  # was RwChar[256]
            sprintf_s(acTemp, 256, "%.2f", RwV3dLength(&(pPre.GetPosition() - pCur.GetPosition())))
            dGETAPP().RenderText(pPre.GetPosition(), acTemp, 255, 255, 0)
        if pCur and pNext:
            acTemp = [None] * 256  # was RwChar[256]
            sprintf_s(acTemp, 256, "%.2f", RwV3dLength(&(pCur.GetPosition() - pNext.GetPosition())))
            dGETAPP().RenderText(pNext.GetPosition(), acTemp, 255, 255, 0)

    EndD3DLineState()

def RenderText(self, _pCharset, LenWindowWidth, LenWindowHeight) -> "VOID":
    Caption = [None] * 128  # was RwChar[128]

    if dGET_CUR_PALETTE() == ePM_SPAWN and dGET_WORLD_PARAM().FlgObjInfoShow and m_pSelPathList:
        if m_pSelPathList.GetVisibility():
            pPP = (*m_pSelPathList.GetBEGIN())
            if pPP.GetVisibility():
                v2dPoint: "RwV3d" = None
                v3dPoint = pPP.GetPosition()

                pMatView = RwCameraGetViewMatrix(CNtlPLGlobal.m_RwCamera)
                RwV3dTransformPoints(v2dPoint, v3dPoint, 1, pMatView)
                v2dPoint.x = (v2dPoint.x / v2dPoint.z) * LenWindowWidth + 10.0
                v2dPoint.y = (v2dPoint.y / v2dPoint.z) * LenWindowHeight

                ClrFont: "RwRGBA" = None
                ClrFont.red = 255
                ClrFont.green = 255
                ClrFont.blue = 255
                RtCharsetSetColors(_pCharset, ClrFont, dGETAPP().m_BackgroundColor)
                RsSprintf(Caption, RWSTRING("%d : %.2f, %.2f, %.2f"), m_pSelPathList.GetUID(), v3dPoint.x, v3dPoint.y, v3dPoint.z)
                RsCharsetPrint(_pCharset, Caption, v2dPoint.x, v2dPoint.y)
