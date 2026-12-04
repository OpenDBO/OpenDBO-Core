#pragma once

#include <vector>
#include "NtlPLDef.h"

/**
 * \ingroup ModelTool2
 * \brief Model lists for the tree panes, from the unpacked data
 *
 * The trees list what is in the unpacked script folders (devdata\...) and what the packed property
 * data has (property\*.rdf, loaded at start). A model without a script file gets one written from
 * the packed data the first time it is opened, so the panes keep loading scripts as before.
 */
namespace ModelDataList
{
    /// which character tree a model goes in, from its mesh folder
    enum ECharacterKind
    {
        CHARACTER_PC,           ///< mesh_pc, mesh_candy and anything not below
        CHARACTER_MOB,          ///< mesh_mob
        CHARACTER_NPC,          ///< mesh_npc
        CHARACTER_VEHICLE,      ///< mesh_vehicle
    };

    struct SEntry
    {
        CString strGroup;       ///< folder of the tree it goes in
        CString strName;        ///< script name, without the extension
    };
    typedef std::vector<SEntry> ENTRY_VECTOR;

    void    GetCharacters(const CString& strScriptFolder, ECharacterKind eKind, ENTRY_VECTOR& vEntry);
    void    GetItems(const CString& strScriptFolder, ENTRY_VECTOR& vEntry);
    void    GetObjects(const CString& strScriptFolder, ENTRY_VECTOR& vEntry);

    /// writes the script from the packed property data when the file is not there, TRUE when the file exists after
    BOOL    EnsureScript(ENtlPLEntityType eType, const CString& strScriptPath, CString strName);

    /// TRUE when the tree below hRoot has a script item: a tree arranged by hand is kept. Otherwise
    /// the folders left below hRoot (a tree file saved without its script names) are removed for a refill.
    BOOL    KeepArrangedTree(CTreeCtrl& tree, HTREEITEM hRoot, int nScriptImage);

    /// adds the entries under hRoot, one folder per group; the script items get strSuffix after the name
    void    FillTree(CTreeCtrl& tree, HTREEITEM hRoot, const ENTRY_VECTOR& vEntry, LPCTSTR szSuffix,
                     int nFolderImage, int nFolderSelectedImage, int nScriptImage);
}
