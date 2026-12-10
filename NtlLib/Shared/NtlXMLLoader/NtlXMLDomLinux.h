//*****************************************************************************
// NtlXMLDomLinux.h - the small part of the MSXML DOM the server uses, on pugixml
//
// Linux only. On Windows NtlXMLDoc.h keeps using MSXML (COM) exactly as before.
//
// Callers of CNtlXMLDoc use raw IXMLDOMNode* / IXMLDOMNodeList* pointers with
// COM rules (every returned pointer is released by the caller with Release()).
// These classes keep that contract so the shared code compiles unchanged:
//   IXMLDOMNode:     get_nodeName, get_nodeType, get_text, get_childNodes,
//                    get_firstChild, get_lastChild, get_nextSibling,
//                    get_previousSibling, get_parentNode, selectSingleNode,
//                    selectNodes, AddRef, Release
//   IXMLDOMNodeList: get_length, get_item, nextNode, reset, AddRef, Release
// HRESULTs follow MSXML: S_OK, S_FALSE (+ NULL) when there is nothing to return,
// E_INVALIDARG / E_POINTER / E_FAIL on bad input.
//
// Node selection follows MSXML 3.0 (DOMDocument30), whose default selection
// language is XSL Patterns, not XPath: "[n]" is a ZERO-based child index
// (the tables read "/dataroot/<sheet>[0]" as the header row). Simple paths
// (a/b/c, /a/b[3]) are evaluated directly; anything else goes to pugixml's
// XPath engine with numeric predicates shifted to one-based.
//
// Nodes keep their document alive (shared reference), like COM nodes do, so a
// node released after CNtlXMLDoc::Destroy() is still valid.
//
// See docs/LINUX-SERVER.md and NtlXMLDocLinux.cpp.
//*****************************************************************************
#ifndef _NTL_XML_DOM_LINUX_H_
#define _NTL_XML_DOM_LINUX_H_

#if !defined(_WIN32)

#include "../NtlPlatform/NtlPlatform.h"
#include <atomic>
#include <vector>

namespace pugi { struct xml_node_struct; }
struct sNtlXmlDocState;		// pugixml document + shared reference count (NtlXMLDocLinux.cpp)

#ifndef E_POINTER
#	define E_POINTER	((HRESULT)0x80004003)
#endif
#ifndef E_INVALIDARG
#	define E_INVALIDARG	((HRESULT)0x80070057)
#endif

typedef enum tagDOMNodeType
{
	NODE_INVALID = 0,
	NODE_ELEMENT = 1,
	NODE_ATTRIBUTE = 2,
	NODE_TEXT = 3,
	NODE_CDATA_SECTION = 4,
	NODE_ENTITY_REFERENCE = 5,
	NODE_ENTITY = 6,
	NODE_PROCESSING_INSTRUCTION = 7,
	NODE_COMMENT = 8,
	NODE_DOCUMENT = 9,
	NODE_DOCUMENT_TYPE = 10,
	NODE_DOCUMENT_FRAGMENT = 11,
	NODE_NOTATION = 12
} DOMNodeType;

class IXMLDOMNodeList;

class IXMLDOMNode
{
public:
	// Internal: created by NtlXMLDocLinux.cpp only (starts with one reference).
	IXMLDOMNode( sNtlXmlDocState* pDoc, pugi::xml_node_struct* pNode );

	ULONG	AddRef( void );
	ULONG	Release( void );

	HRESULT	get_nodeName( BSTR* pName );
	HRESULT	get_nodeType( DOMNodeType* pType );
	HRESULT	get_text( BSTR* pText );		// descendants' text, leading/trailing white space trimmed (preserveWhiteSpace = false)
	HRESULT	get_childNodes( IXMLDOMNodeList** ppList );
	HRESULT	get_firstChild( IXMLDOMNode** ppNode );
	HRESULT	get_lastChild( IXMLDOMNode** ppNode );
	HRESULT	get_nextSibling( IXMLDOMNode** ppNode );
	HRESULT	get_previousSibling( IXMLDOMNode** ppNode );
	HRESULT	get_parentNode( IXMLDOMNode** ppNode );
	HRESULT	selectSingleNode( const OLECHAR* pwszPattern, IXMLDOMNode** ppNode );
	HRESULT	selectNodes( const OLECHAR* pwszPattern, IXMLDOMNodeList** ppList );

	// Linux-only helper used by CNtlXMLDoc::GetTextWithAttributeName (MSXML goes through
	// get_attributes()->getNamedItem()->get_nodeValue()). S_FALSE + NULL when missing.
	HRESULT	GetAttributeValueLinux( const OLECHAR* pwszName, BSTR* pValue );

	pugi::xml_node_struct*	GetPugiNodeLinux( void ) const { return m_pNode; }
	sNtlXmlDocState*		GetDocStateLinux( void ) const { return m_pDoc; }

protected:
	virtual ~IXMLDOMNode( void );

private:
	IXMLDOMNode( const IXMLDOMNode& ) = delete;
	IXMLDOMNode& operator=( const IXMLDOMNode& ) = delete;

	std::atomic<ULONG>		m_refs;
	sNtlXmlDocState*		m_pDoc;
	pugi::xml_node_struct*	m_pNode;
};

// The document node (CNtlXMLDoc::GetDocument()).
class IXMLDOMDocument : public IXMLDOMNode
{
public:
	IXMLDOMDocument( sNtlXmlDocState* pDoc, pugi::xml_node_struct* pNode ) : IXMLDOMNode( pDoc, pNode ) {}
};

class IXMLDOMNodeList
{
public:
	// Internal: created by NtlXMLDocLinux.cpp only (starts with one reference).
	IXMLDOMNodeList( sNtlXmlDocState* pDoc, std::vector<pugi::xml_node_struct*>&& nodes );

	ULONG	AddRef( void );
	ULONG	Release( void );

	HRESULT	get_length( long* pLength );
	HRESULT	get_length( LONG* pLength );					// MSXML takes long*; on Windows LONG is long, callers use both
	HRESULT	get_item( long index, IXMLDOMNode** ppNode );	// S_FALSE + NULL when out of range
	HRESULT	nextNode( IXMLDOMNode** ppNode );
	HRESULT	reset( void );

private:
	~IXMLDOMNodeList( void );
	IXMLDOMNodeList( const IXMLDOMNodeList& ) = delete;
	IXMLDOMNodeList& operator=( const IXMLDOMNodeList& ) = delete;

	std::atomic<ULONG>						m_refs;
	sNtlXmlDocState*						m_pDoc;
	std::vector<pugi::xml_node_struct*>		m_nodes;
	size_t									m_cursor;
};

#endif // !_WIN32

#endif // _NTL_XML_DOM_LINUX_H_
