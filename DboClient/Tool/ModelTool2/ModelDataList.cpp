#include "stdafx.h"
#include "ModelDataList.h"

#include <io.h>
#include <map>
#include <algorithm>
#include "NtlPLPropertyContainer.h"
#include "NtlPLCharacterProperty.h"
#include "NtlPLItemProperty.h"
#include "NtlPLObjectProperty.h"
#include "MTDef.h"

namespace ModelDataList
{

typedef std::map<CString, SEntry> ENTRY_MAP;     ///< by upper case name, so a model is listed once

static ECharacterKind GetCharacterKind(CString strMeshPath)
{
    strMeshPath.MakeUpper();
    if(strMeshPath.Find(_T("MESH_MOB")) >= 0)
        return CHARACTER_MOB;
    if(strMeshPath.Find(_T("MESH_NPC")) >= 0)
        return CHARACTER_NPC;
    if(strMeshPath.Find(_T("MESH_VEHICLE")) >= 0)
        return CHARACTER_VEHICLE;

    return CHARACTER_PC;
}

/// the last folder of the animation path ("M_BDK", "HUMANMALE"): models that share their animations
static CString GetCharacterGroup(CString strAnimPath)
{
    strAnimPath.Replace(_T('/'), _T('\\'));
    strAnimPath.TrimRight(_T('\\'));

    CString strGroup = strAnimPath.Mid(strAnimPath.ReverseFind(_T('\\')) + 1);
    strGroup.MakeUpper();
    if(strGroup.Find(_T("ANIMATION_")) == 0)
        strGroup = strGroup.Mid(10);
    if(strGroup.IsEmpty() || strGroup == _T("."))
        strGroup = _T("ETC");

    return strGroup;
}

/// the name up to the first '_' ("W", "HLS"), ETC for names without one
static CString GetNameGroup(const CString& strName)
{
    int nPos = strName.Find(_T('_'));
    if(nPos <= 0)
        return _T("ETC");

    CString strGroup = strName.Left(nPos);
    strGroup.MakeUpper();
    return strGroup;
}

static void AddEntry(ENTRY_MAP& mapEntry, const CString& strGroup, const CString& strName)
{
    CString strKey = strName;
    strKey.MakeUpper();
    if(mapEntry.find(strKey) != mapEntry.end())
        return;

    SEntry& entry = mapEntry[strKey];
    entry.strGroup = strGroup;
    entry.strName = strName;
}

static void SortEntries(const ENTRY_MAP& mapEntry, ENTRY_VECTOR& vEntry)
{
    vEntry.clear();
    vEntry.reserve(mapEntry.size());
    for(ENTRY_MAP::const_iterator it = mapEntry.begin(); it != mapEntry.end(); ++it)
        vEntry.push_back(it->second);

    std::stable_sort(vEntry.begin(), vEntry.end(), [](const SEntry& a, const SEntry& b)
    {
        int nCompare = a.strGroup.CompareNoCase(b.strGroup);
        if(nCompare != 0)
            return nCompare < 0;
        return a.strName.CompareNoCase(b.strName) < 0;
    });
}

/// the script names (no extension) of the folder, the property lists left out
static void GetScriptFiles(const CString& strScriptFolder, std::vector<CString>& vName)
{
    CFileFind finder;
    BOOL bWorking = finder.FindFile(strScriptFolder + _T("*.xml"));
    while(bWorking)
    {
        bWorking = finder.FindNextFile();
        if(finder.IsDirectory())
            continue;

        CString strName = finder.GetFileTitle();
        CString strUpper = strName;
        strUpper.MakeUpper();
        if(strName.IsEmpty() || strUpper.Find(_T("PROPERTYLIST")) >= 0)
            continue;

        vName.push_back(strName);
    }
    finder.Close();
}

/// the text of a tag in the head of a script, without parsing the whole file
static CString ReadScriptTag(const CString& strFileName, LPCTSTR szTag)
{
    char szHead[4096] = {0};
    FILE* pFile = NULL;
    if(fopen_s(&pFile, strFileName, "rb") != 0 || pFile == NULL)
        return _T("");

    size_t nRead = fread(szHead, 1, sizeof(szHead) - 1, pFile);
    fclose(pFile);
    szHead[nRead] = 0;

    CString strHead = szHead;
    CString strOpen;
    strOpen.Format(_T("<%s>"), szTag);
    CString strClose;
    strClose.Format(_T("</%s>"), szTag);

    int nStart = strHead.Find(strOpen);
    if(nStart < 0)
        return _T("");
    nStart += strOpen.GetLength();

    int nEnd = strHead.Find(strClose, nStart);
    if(nEnd < 0)
        return _T("");

    return strHead.Mid(nStart, nEnd - nStart);
}

void GetCharacters(const CString& strScriptFolder, ECharacterKind eKind, ENTRY_VECTOR& vEntry)
{
    ENTRY_MAP mapEntry;

    // the unpacked scripts first, they are what gets edited
    std::vector<CString> vName;
    GetScriptFiles(strScriptFolder, vName);
    for(size_t i = 0; i < vName.size(); ++i)
    {
        CString strFileName = strScriptFolder + vName[i] + _T(".xml");
        if(GetCharacterKind(ReadScriptTag(strFileName, _T("MESH_FILE_PATH"))) != eKind)
            continue;

        AddEntry(mapEntry, GetCharacterGroup(ReadScriptTag(strFileName, _T("ANIM_PATH"))), vName[i]);
    }

    CNtlPLPropertyContainer::MapProp& mapProp = CNtlPLPropertyContainer::GetInstance()->Gets(PLENTITY_CHARACTER);
    for(CNtlPLPropertyContainer::MapProp::iterator it = mapProp.begin(); it != mapProp.end(); ++it)
    {
        CNtlPLCharacterProperty* pProperty = (CNtlPLCharacterProperty*)it->second;
        if(!pProperty || GetCharacterKind(pProperty->GetBaseMeshFilePath().c_str()) != eKind)
            continue;

        AddEntry(mapEntry, GetCharacterGroup(pProperty->GetAnimTable()->GetAnimPath().c_str()), it->first.c_str());
    }

    SortEntries(mapEntry, vEntry);
}

static void GetNamedModels(const CString& strScriptFolder, ENtlPLEntityType eType, ENTRY_VECTOR& vEntry)
{
    ENTRY_MAP mapEntry;

    std::vector<CString> vName;
    GetScriptFiles(strScriptFolder, vName);
    for(size_t i = 0; i < vName.size(); ++i)
        AddEntry(mapEntry, GetNameGroup(vName[i]), vName[i]);

    CNtlPLPropertyContainer::MapProp& mapProp = CNtlPLPropertyContainer::GetInstance()->Gets(eType);
    for(CNtlPLPropertyContainer::MapProp::iterator it = mapProp.begin(); it != mapProp.end(); ++it)
    {
        CString strName = it->first.c_str();
        AddEntry(mapEntry, GetNameGroup(strName), strName);
    }

    SortEntries(mapEntry, vEntry);
}

void GetItems(const CString& strScriptFolder, ENTRY_VECTOR& vEntry)
{
    GetNamedModels(strScriptFolder, PLENTITY_ITEM, vEntry);
}

void GetObjects(const CString& strScriptFolder, ENTRY_VECTOR& vEntry)
{
    GetNamedModels(strScriptFolder, PLENTITY_OBJECT, vEntry);
}

BOOL EnsureScript(ENtlPLEntityType eType, const CString& strScriptPath, CString strName)
{
    if(_access(strScriptPath, 0) == 0)
        return TRUE;

    strName.Replace(_T("*"), _T(""));
    int nExt = strName.ReverseFind(_T('.'));
    if(nExt > 0 && strName.Mid(nExt).CompareNoCase(_T(".xml")) == 0)
        strName = strName.Left(nExt);

    CNtlPLProperty* pProperty = CNtlPLPropertyContainer::GetInstance()->GetProperty(eType, strName);
    if(!pProperty)
        return FALSE;

    CreateFolderForFile(strScriptPath);

    std::string strFileName = (LPCSTR)strScriptPath;
    switch(eType)
    {
    case PLENTITY_CHARACTER:
        return ((CNtlPLCharacterProperty*)pProperty)->SaveScript(strFileName);
    case PLENTITY_ITEM:
        return ((CNtlPLItemProperty*)pProperty)->SaveScript(strFileName);
    case PLENTITY_OBJECT:
        return ((CNtlPLObjectProperty*)pProperty)->SaveScript(strFileName);
    default:
        return FALSE;
    }
}

static BOOL HasScriptItem(CTreeCtrl& tree, HTREEITEM hParent, int nScriptImage)
{
    for(HTREEITEM hItem = tree.GetChildItem(hParent); hItem != NULL; hItem = tree.GetNextSiblingItem(hItem))
    {
        int nImage = 0, nSelectedImage = 0;
        tree.GetItemImage(hItem, nImage, nSelectedImage);
        if(nImage == nScriptImage || HasScriptItem(tree, hItem, nScriptImage))
            return TRUE;
    }

    return FALSE;
}

BOOL KeepArrangedTree(CTreeCtrl& tree, HTREEITEM hRoot, int nScriptImage)
{
    if(HasScriptItem(tree, hRoot, nScriptImage))
        return TRUE;

    HTREEITEM hChild = tree.GetChildItem(hRoot);
    while(hChild != NULL)
    {
        HTREEITEM hNext = tree.GetNextSiblingItem(hChild);
        tree.DeleteItem(hChild);
        hChild = hNext;
    }

    return FALSE;
}

void FillTree(CTreeCtrl& tree, HTREEITEM hRoot, const ENTRY_VECTOR& vEntry, LPCTSTR szSuffix,
              int nFolderImage, int nFolderSelectedImage, int nScriptImage)
{
    tree.SetRedraw(FALSE);

    CString strGroup;
    HTREEITEM hFolder = NULL;
    for(size_t i = 0; i < vEntry.size(); ++i)
    {
        const SEntry& entry = vEntry[i];

        // the entries come sorted by group
        if(hFolder == NULL || entry.strGroup != strGroup)
        {
            strGroup = entry.strGroup;
            hFolder = tree.InsertItem(TVIF_TEXT | TVIF_IMAGE | TVIF_SELECTEDIMAGE, strGroup,
                                      nFolderImage, nFolderSelectedImage, 0, 0, 0, hRoot, TVI_LAST);
        }

        CString strText = entry.strName + szSuffix;
        tree.InsertItem(TVIF_TEXT | TVIF_IMAGE | TVIF_SELECTEDIMAGE, strText,
                        nScriptImage, nScriptImage, 0, 0, 0, hFolder, TVI_LAST);
    }

    tree.Expand(hRoot, TVE_EXPAND);
    tree.SetRedraw(TRUE);
    tree.Invalidate();
}

}
