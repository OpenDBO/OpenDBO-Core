#pragma once

// CAssetObjectTreeCtrl

class CAssetObjectTreeCtrl : public CTreeCtrl
{
	DECLARE_DYNAMIC(CAssetObjectTreeCtrl)

public:

										CAssetObjectTreeCtrl();
	virtual								~CAssetObjectTreeCtrl();

	HTREEITEM							AddTreeItem( HTREEITEM hParent, CString strName, void * pData, HTREEITEM hInsertAfter = TVI_LAST );

protected:

	DECLARE_MESSAGE_MAP()

	void								AddPropertyGroup( const RwChar * pGroupName, ENtlPLEntityType eType );

public:

	afx_msg void						OnSize( UINT nType, int cx, int cy );
	afx_msg LRESULT						OnAssetData( WPARAM wParam, LPARAM lParam );
	afx_msg void						OnNMClick( NMHDR *pNMHDR, LRESULT *pResult );
};
