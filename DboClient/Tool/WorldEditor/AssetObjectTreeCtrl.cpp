// AssetObjectTreeCtrl.cpp : 구현 파일입니다.
//

#include "stdafx.h"
#include "WorldEditor.h"
#include "AssetObjectTreeCtrl.h"
#include "NtlPLObject.h"
#include "CEditorApplication.h"

#include "UserMsg.h"


// CAssetObjectTreeCtrl

IMPLEMENT_DYNAMIC(CAssetObjectTreeCtrl, CTreeCtrl)
CAssetObjectTreeCtrl::CAssetObjectTreeCtrl()
{
	m_pAseetObjectView = this;
}

CAssetObjectTreeCtrl::~CAssetObjectTreeCtrl()
{
}


BEGIN_MESSAGE_MAP(CAssetObjectTreeCtrl, CTreeCtrl)
	ON_WM_SIZE()
	ON_MESSAGE(WM_USER_INIT_CUSTOM_WINDOW, OnAssetData)	
	ON_NOTIFY_REFLECT(NM_CLICK, OnNMClick)
END_MESSAGE_MAP()


HTREEITEM CAssetObjectTreeCtrl::AddTreeItem( HTREEITEM hParent, CString strName, void * pData, HTREEITEM hInsertAfter )
{
	HTREEITEM hItem = InsertItem( strName, hParent, hInsertAfter );

	SetItemData( hItem, (DWORD_PTR)pData );

	return hItem;
}

void CAssetObjectTreeCtrl::AddPropertyGroup( const RwChar * pGroupName, ENtlPLEntityType eType )
{
	HTREEITEM		hGroup = AddTreeItem( NULL, pGroupName, NULL );

	// the container map is sorted by name, so the items are appended in that order
	CNtlPLPropertyContainer::MapProp & rMapProp = CNtlPLPropertyContainer::GetInstance()->Gets( eType );

	for( CNtlPLPropertyContainer::MapProp::iterator it = rMapProp.begin(); it != rMapProp.end(); ++it )
	{
		AddTreeItem( hGroup, it->second->GetName(), it->second );
	}
}

LRESULT CAssetObjectTreeCtrl::OnAssetData(WPARAM wParam, LPARAM lParam)
{
	SetRedraw( FALSE );

	// Object: the engine property has no category anymore, so the objects are grouped by the prefix of their
	// name (00_, D1_, TENKAICHI_ ...), as the object palette of NtlWE groups them

	HTREEITEM		hObjectGroup = AddTreeItem( NULL, "[Object]", NULL );

	std::map<std::string, HTREEITEM>	mapPrefixGroup;
	CNtlPLPropertyContainer::MapProp &	rMapObjectProp = CNtlPLPropertyContainer::GetInstance()->Gets( PLENTITY_OBJECT );

	for( CNtlPLPropertyContainer::MapProp::iterator it = rMapObjectProp.begin(); it != rMapObjectProp.end(); ++it )
	{
		const RwChar *	pName = it->second->GetName();
		const RwChar *	pSeparator = strchr( pName, '_' );
		std::string		strPrefix = ( pSeparator != NULL && pSeparator != pName ) ? std::string( pName, pSeparator - pName ) : std::string( "ETC" );

		HTREEITEM &		hPrefixGroup = mapPrefixGroup[strPrefix];
		if( hPrefixGroup == NULL )
		{
			hPrefixGroup = AddTreeItem( hObjectGroup, strPrefix.c_str(), NULL, TVI_SORT );
		}

		AddTreeItem( hPrefixGroup, pName, it->second );
	}

	// Light

	AddTreeItem( NULL, "[Light]", NULL );

	// Effect, Character

	AddPropertyGroup( "[Effect]", PLENTITY_EFFECT );
	AddPropertyGroup( "[Character]", PLENTITY_CHARACTER );

	SetRedraw( TRUE );
	Invalidate();

	return TRUE;
}

void CAssetObjectTreeCtrl::OnSize(UINT nType, int cx, int cy)
{
	CTreeCtrl::OnSize(nType, cx, cy);

	// TODO: 여기에 메시지 처리기 코드를 추가합니다.
}

void CAssetObjectTreeCtrl::OnNMClick(NMHDR *pNMHDR, LRESULT *pResult)
{
	// TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.
	DWORD dwMousePos = GetMessagePos();                   // retrieve mouse cursor position when msg was sent
	CPoint MousePos(GET_X_LPARAM(dwMousePos), GET_Y_LPARAM(dwMousePos)); // ..and put into point structure
	ScreenToClient(&MousePos);                    // make coords local to tree client area

	UINT htFlags = 0;
	HTREEITEM hItem = HitTest(MousePos, &htFlags);   // See where the click was on

	if( hItem != 0 )
	{
		CNtlPLProperty * pProp = (CNtlPLProperty *)GetItemData( hItem );

		if( pProp != NULL )
		{
			g_pEngineApp->SelectItem( E_ITEM_TYPE_PROPERTY, pProp );
		}
	}

	// TODO: 여기에 컨트롤 알림 처리기 코드를 추가합니다.
	*pResult = 0;
}
