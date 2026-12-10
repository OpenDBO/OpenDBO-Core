//*****************************************************************************
// NtlXMLDocLinux.cpp - CNtlXMLDoc + the MSXML DOM subset on pugixml (Linux only)
//
// Windows keeps NtlXMLDoc.cpp (MSXML 3.0 through COM). This file mirrors its
// behaviour for what the callers use (tables, reserve names, model tool data,
// navigation world data):
//
//  * Document: DOMDocument30 with async = false, validateOnParse = false,
//    resolveExternals = false, preserveWhiteSpace = false (MSXML default):
//    white-space-only text nodes are dropped, comments / processing instructions /
//    CDATA sections / DOCTYPE are DOM nodes like in MSXML.
//  * Encoding: BOM (UTF-8 / UTF-16LE / UTF-16BE), UTF-16 without BOM, or the
//    encoding="" of the XML declaration (UTF-8 when absent). Legacy code pages
//    (euc-kr, ks_c_5601-1987, shift_jis, gb2312, big5, windows-125x, ...) are
//    converted with iconv first, as MSXML does through MLang.
//  * Selection: XSL Patterns (MSXML 3.0 default SelectionLanguage), so "[n]" is a
//    zero-based index. Simple child paths are evaluated directly and in O(1) for
//    the "/dataroot/<sheet>[i]" row-by-row walk of the table loader; any other
//    pattern goes to pugixml XPath with numeric predicates made one-based.
//  * get_text: concatenated text of the node and its descendants with leading and
//    trailing white space removed (MSXML behaviour when preserveWhiteSpace = false).
//  * Paths: '\' becomes '/', and when the exact path does not exist each component
//    is matched case-insensitively (Windows file systems are case-insensitive).
//*****************************************************************************
#if !defined(_WIN32)

#include "NtlXMLDoc.h"

#include <pugixml.hpp>

#include <string>
#include <vector>
#include <dirent.h>
#include <sys/stat.h>
#include <iconv.h>

//=============================================================================
// Document state shared by CNtlXMLDoc and every node handed out
//=============================================================================
struct sNtlXmlDocState
{
	std::atomic<ULONG>		refs;
	pugi::xml_document		doc;

	// Last indexed single-node selection ("/dataroot/Table_Data_KOR[i]"): the table
	// loader asks for i = 1, 2, 3, ... and the next row is the next sibling.
	std::string				cacheKey;
	long					cacheIndex;
	pugi::xml_node_struct*	cacheNode;

	sNtlXmlDocState( void ) : refs( 1 ), cacheIndex( -1 ), cacheNode( NULL ) {}

	void ResetCache( void ) { cacheKey.clear(); cacheIndex = -1; cacheNode = NULL; }
};

static void DocAddRef( sNtlXmlDocState* s )		{ if ( s ) s->refs.fetch_add( 1 ); }
static void DocRelease( sNtlXmlDocState* s )	{ if ( s && s->refs.fetch_sub( 1 ) == 1 ) delete s; }

static const unsigned int NTL_XML_PARSE_FLAGS =
	pugi::parse_default | pugi::parse_comments | pugi::parse_pi | pugi::parse_declaration | pugi::parse_doctype;

//=============================================================================
// String helpers
//=============================================================================
static std::string ToUtf8( const OLECHAR* s )
{
	return s ? NtlUtf16ToUtf8( s ) : std::string();
}

static BSTR AllocBstrUtf8( const char* s, size_t len = (size_t)-1 )
{
	std::u16string w = NtlUtf8ToUtf16( s ? s : "", s ? len : 0 );
	return SysAllocStringLen( w.data(), (UINT)w.size() );
}

static bool IsXmlSpace( char c ) { return c == ' ' || c == '\t' || c == '\r' || c == '\n'; }

static void TrimXmlSpace( std::string& s )
{
	size_t b = 0, e = s.size();
	while ( b < e && IsXmlSpace( s[b] ) ) ++b;
	while ( e > b && IsXmlSpace( s[e - 1] ) ) --e;
	s = s.substr( b, e - b );
}

static void AppendDescendantText( const pugi::xml_node& n, std::string& out )
{
	for ( pugi::xml_node c = n.first_child(); c; c = c.next_sibling() )
	{
		switch ( c.type() )
		{
		case pugi::node_pcdata:
		case pugi::node_cdata:		out += c.value(); break;
		case pugi::node_element:	AppendDescendantText( c, out ); break;
		default:					break;	// comments, processing instructions: not text
		}
	}
}

static std::string NodeText( const pugi::xml_node& n )
{
	std::string out;
	switch ( n.type() )
	{
	case pugi::node_element:
	case pugi::node_document:	AppendDescendantText( n, out ); break;
	case pugi::node_doctype:	break;
	default:					out = n.value(); break;		// text, CDATA, comment, PI
	}
	TrimXmlSpace( out );
	return out;
}

static const char* NodeName( const pugi::xml_node& n )
{
	switch ( n.type() )
	{
	case pugi::node_document:		return "#document";
	case pugi::node_pcdata:			return "#text";
	case pugi::node_cdata:			return "#cdata-section";
	case pugi::node_comment:		return "#comment";
	case pugi::node_declaration:	return "xml";
	case pugi::node_doctype:		return n.value();	// pugixml keeps "name ..." here; MSXML gives the name
	default:						return n.name();
	}
}

static DOMNodeType NodeType( const pugi::xml_node& n )
{
	switch ( n.type() )
	{
	case pugi::node_document:		return NODE_DOCUMENT;
	case pugi::node_element:		return NODE_ELEMENT;
	case pugi::node_pcdata:			return NODE_TEXT;
	case pugi::node_cdata:			return NODE_CDATA_SECTION;
	case pugi::node_comment:		return NODE_COMMENT;
	case pugi::node_pi:
	case pugi::node_declaration:	return NODE_PROCESSING_INSTRUCTION;
	case pugi::node_doctype:		return NODE_DOCUMENT_TYPE;
	default:						return NODE_INVALID;
	}
}

static IXMLDOMNode* NewNode( sNtlXmlDocState* s, const pugi::xml_node& n )
{
	return n ? new IXMLDOMNode( s, n.internal_object() ) : NULL;
}

//=============================================================================
// Selection (XSL Patterns as used by MSXML 3.0)
//=============================================================================
struct sPatternStep
{
	std::string	name;
	long		index;		// -1: no predicate, else zero-based child index
};

static bool IsNameChar( unsigned char c )
{
	return ( c >= 'a' && c <= 'z' ) || ( c >= 'A' && c <= 'Z' ) || ( c >= '0' && c <= '9' ) ||
		c == '_' || c == '-' || c == '.' || c == ':' || c >= 0x80;
}

// Simple pattern: ['/'] name ['[' digits ']'] ( '/' name ['[' digits ']'] )*
static bool ParseSimplePattern( const std::string& p, bool& bAbsolute, std::vector<sPatternStep>& steps )
{
	size_t i = 0, n = p.size();
	bAbsolute = false;
	steps.clear();
	if ( i < n && p[i] == '/' ) { bAbsolute = true; ++i; }
	if ( i >= n ) return false;		// "/" alone (document) -> general path
	while ( i < n )
	{
		sPatternStep st;
		st.index = -1;
		size_t b = i;
		while ( i < n && IsNameChar( (unsigned char)p[i] ) ) ++i;
		st.name = p.substr( b, i - b );
		if ( st.name.empty() || st.name == "." || st.name == ".." ) return false;
		if ( i < n && p[i] == '[' )
		{
			++i;
			size_t d = i;
			long v = 0;
			while ( i < n && p[i] >= '0' && p[i] <= '9' && i - d < 9 ) { v = v * 10 + ( p[i] - '0' ); ++i; }
			if ( i == d || i >= n || p[i] != ']' ) return false;
			++i;
			st.index = v;
		}
		steps.push_back( st );
		if ( i == n ) break;
		if ( p[i] != '/' ) return false;
		++i;
		if ( i == n ) return false;		// trailing '/'
	}
	return true;
}

static pugi::xml_node FindFirst( const pugi::xml_node& ctx, const std::vector<sPatternStep>& steps, size_t k )
{
	if ( k == steps.size() ) return ctx;
	const sPatternStep& st = steps[k];
	long count = 0;
	for ( pugi::xml_node c = ctx.first_child(); c; c = c.next_sibling() )
	{
		if ( c.type() != pugi::node_element || st.name != c.name() ) continue;
		if ( st.index >= 0 )
		{
			if ( count++ != st.index ) continue;
			return FindFirst( c, steps, k + 1 );	// only one child has this index
		}
		pugi::xml_node r = FindFirst( c, steps, k + 1 );
		if ( r ) return r;
	}
	return pugi::xml_node();
}

static void FindAll( const pugi::xml_node& ctx, const std::vector<sPatternStep>& steps, size_t k, std::vector<pugi::xml_node_struct*>& out )
{
	if ( k == steps.size() ) { out.push_back( ctx.internal_object() ); return; }
	const sPatternStep& st = steps[k];
	long count = 0;
	for ( pugi::xml_node c = ctx.first_child(); c; c = c.next_sibling() )
	{
		if ( c.type() != pugi::node_element || st.name != c.name() ) continue;
		if ( st.index >= 0 )
		{
			if ( count++ != st.index ) continue;
			FindAll( c, steps, k + 1, out );
			break;
		}
		FindAll( c, steps, k + 1, out );
	}
}

// XSL Patterns index from 0, XPath from 1: "[3]" -> "[4]" (outside of string literals).
static std::string PatternToXPath( const std::string& p )
{
	std::string out;
	char quote = 0;
	for ( size_t i = 0; i < p.size(); ++i )
	{
		char c = p[i];
		if ( quote ) { if ( c == quote ) quote = 0; out += c; continue; }
		if ( c == '\'' || c == '"' ) { quote = c; out += c; continue; }
		if ( c == '[' )
		{
			size_t j = i + 1;
			while ( j < p.size() && p[j] == ' ' ) ++j;
			size_t d = j;
			long v = 0;
			while ( j < p.size() && p[j] >= '0' && p[j] <= '9' && j - d < 9 ) { v = v * 10 + ( p[j] - '0' ); ++j; }
			size_t e = j;
			while ( e < p.size() && p[e] == ' ' ) ++e;
			if ( j > d && e < p.size() && p[e] == ']' )
			{
				out += '[';
				out += std::to_string( v + 1 );
				out += ']';
				i = e;
				continue;
			}
		}
		out += c;
	}
	return out;
}

static HRESULT SelectImpl( sNtlXmlDocState* s, const pugi::xml_node& ctxIn, const OLECHAR* pwszPattern, bool bSingle,
						   std::vector<pugi::xml_node_struct*>& out )
{
	out.clear();
	if ( !s || !ctxIn || !pwszPattern ) return E_INVALIDARG;
	std::string pattern = ToUtf8( pwszPattern );

	bool bAbsolute = false;
	std::vector<sPatternStep> steps;
	if ( ParseSimplePattern( pattern, bAbsolute, steps ) )
	{
		pugi::xml_node ctx = bAbsolute ? ctxIn.root() : ctxIn;
		if ( !bSingle )
		{
			FindAll( ctx, steps, 0, out );
			return out.empty() ? S_FALSE : S_OK;
		}

		const sPatternStep& last = steps.back();
		std::string key;
		if ( last.index >= 0 )
		{
			key = std::to_string( (unsigned long long)(uintptr_t)ctx.internal_object() ) + "|" + pattern.substr( 0, pattern.rfind( '[' ) );
			if ( s->cacheNode && s->cacheKey == key )
			{
				if ( s->cacheIndex == last.index )
				{
					out.push_back( s->cacheNode );
					return S_OK;
				}
				if ( s->cacheIndex + 1 == last.index )
				{
					// Every parent before the cached one has fewer than (cacheIndex + 1) matching
					// children, so the answer is the next matching sibling, if there is one.
					for ( pugi::xml_node c = pugi::xml_node( s->cacheNode ).next_sibling(); c; c = c.next_sibling() )
					{
						if ( c.type() == pugi::node_element && last.name == c.name() )
						{
							s->cacheIndex = last.index;
							s->cacheNode = c.internal_object();
							out.push_back( s->cacheNode );
							return S_OK;
						}
					}
				}
			}
		}

		pugi::xml_node r = FindFirst( ctx, steps, 0 );
		if ( !r ) return S_FALSE;
		if ( last.index >= 0 )
		{
			s->cacheKey = key;
			s->cacheIndex = last.index;
			s->cacheNode = r.internal_object();
		}
		out.push_back( r.internal_object() );
		return S_OK;
	}

	// General pattern: pugixml XPath. Attribute results are not represented (no caller uses them).
	try
	{
		pugi::xpath_query query( PatternToXPath( pattern ).c_str() );
		if ( !query ) return E_FAIL;
		if ( bSingle )
		{
			pugi::xpath_node xn = query.evaluate_node( ctxIn );
			if ( xn.node() && !xn.attribute() ) out.push_back( xn.node().internal_object() );
		}
		else
		{
			pugi::xpath_node_set set = query.evaluate_node_set( ctxIn );
			set.sort();
			for ( size_t i = 0; i < set.size(); ++i )
			{
				if ( set[i].node() && !set[i].attribute() ) out.push_back( set[i].node().internal_object() );
			}
		}
	}
	catch ( const std::exception& )
	{
		return E_FAIL;		// invalid pattern / out of memory: MSXML also fails the call
	}
	return out.empty() ? S_FALSE : S_OK;
}

//=============================================================================
// IXMLDOMNode
//=============================================================================
IXMLDOMNode::IXMLDOMNode( sNtlXmlDocState* pDoc, pugi::xml_node_struct* pNode )
	: m_refs( 1 ), m_pDoc( pDoc ), m_pNode( pNode )
{
	DocAddRef( m_pDoc );
}

IXMLDOMNode::~IXMLDOMNode( void )
{
	DocRelease( m_pDoc );
}

ULONG IXMLDOMNode::AddRef( void )	{ return m_refs.fetch_add( 1 ) + 1; }

ULONG IXMLDOMNode::Release( void )
{
	ULONG r = m_refs.fetch_sub( 1 ) - 1;
	if ( r == 0 ) delete this;
	return r;
}

HRESULT IXMLDOMNode::get_nodeName( BSTR* pName )
{
	if ( !pName ) return E_POINTER;
	*pName = AllocBstrUtf8( NodeName( pugi::xml_node( m_pNode ) ) );
	return S_OK;
}

HRESULT IXMLDOMNode::get_nodeType( DOMNodeType* pType )
{
	if ( !pType ) return E_POINTER;
	*pType = NodeType( pugi::xml_node( m_pNode ) );
	return S_OK;
}

HRESULT IXMLDOMNode::get_text( BSTR* pText )
{
	if ( !pText ) return E_POINTER;
	std::string t = NodeText( pugi::xml_node( m_pNode ) );
	*pText = AllocBstrUtf8( t.data(), t.size() );
	return S_OK;
}

HRESULT IXMLDOMNode::get_childNodes( IXMLDOMNodeList** ppList )
{
	if ( !ppList ) return E_POINTER;
	std::vector<pugi::xml_node_struct*> nodes;
	for ( pugi::xml_node c = pugi::xml_node( m_pNode ).first_child(); c; c = c.next_sibling() )
		nodes.push_back( c.internal_object() );
	*ppList = new IXMLDOMNodeList( m_pDoc, std::move( nodes ) );
	return S_OK;
}

#define NTL_XML_RETURN_NODE( expr )							\
	if ( !ppNode ) return E_POINTER;						\
	*ppNode = NewNode( m_pDoc, pugi::xml_node( m_pNode ).expr );	\
	return *ppNode ? S_OK : S_FALSE;

HRESULT IXMLDOMNode::get_firstChild( IXMLDOMNode** ppNode )			{ NTL_XML_RETURN_NODE( first_child() ) }
HRESULT IXMLDOMNode::get_lastChild( IXMLDOMNode** ppNode )			{ NTL_XML_RETURN_NODE( last_child() ) }
HRESULT IXMLDOMNode::get_nextSibling( IXMLDOMNode** ppNode )		{ NTL_XML_RETURN_NODE( next_sibling() ) }
HRESULT IXMLDOMNode::get_previousSibling( IXMLDOMNode** ppNode )	{ NTL_XML_RETURN_NODE( previous_sibling() ) }
HRESULT IXMLDOMNode::get_parentNode( IXMLDOMNode** ppNode )			{ NTL_XML_RETURN_NODE( parent() ) }

#undef NTL_XML_RETURN_NODE

HRESULT IXMLDOMNode::selectSingleNode( const OLECHAR* pwszPattern, IXMLDOMNode** ppNode )
{
	if ( !ppNode ) return E_POINTER;
	*ppNode = NULL;
	std::vector<pugi::xml_node_struct*> found;
	HRESULT hr = SelectImpl( m_pDoc, pugi::xml_node( m_pNode ), pwszPattern, true, found );
	if ( FAILED( hr ) ) return hr;
	if ( found.empty() ) return S_FALSE;
	*ppNode = NewNode( m_pDoc, pugi::xml_node( found[0] ) );
	return S_OK;
}

HRESULT IXMLDOMNode::selectNodes( const OLECHAR* pwszPattern, IXMLDOMNodeList** ppList )
{
	if ( !ppList ) return E_POINTER;
	*ppList = NULL;
	std::vector<pugi::xml_node_struct*> found;
	HRESULT hr = SelectImpl( m_pDoc, pugi::xml_node( m_pNode ), pwszPattern, false, found );
	if ( FAILED( hr ) ) return hr;
	*ppList = new IXMLDOMNodeList( m_pDoc, std::move( found ) );	// MSXML returns an empty list, not NULL
	return S_OK;
}

HRESULT IXMLDOMNode::GetAttributeValueLinux( const OLECHAR* pwszName, BSTR* pValue )
{
	if ( !pValue ) return E_POINTER;
	*pValue = NULL;
	if ( !pwszName ) return E_INVALIDARG;
	pugi::xml_node n( m_pNode );
	if ( n.type() != pugi::node_element ) return S_FALSE;
	pugi::xml_attribute a = n.attribute( ToUtf8( pwszName ).c_str() );
	if ( !a ) return S_FALSE;
	*pValue = AllocBstrUtf8( a.value() );
	return S_OK;
}

//=============================================================================
// IXMLDOMNodeList
//=============================================================================
IXMLDOMNodeList::IXMLDOMNodeList( sNtlXmlDocState* pDoc, std::vector<pugi::xml_node_struct*>&& nodes )
	: m_refs( 1 ), m_pDoc( pDoc ), m_nodes( std::move( nodes ) ), m_cursor( 0 )
{
	DocAddRef( m_pDoc );
}

IXMLDOMNodeList::~IXMLDOMNodeList( void )
{
	DocRelease( m_pDoc );
}

ULONG IXMLDOMNodeList::AddRef( void )	{ return m_refs.fetch_add( 1 ) + 1; }

ULONG IXMLDOMNodeList::Release( void )
{
	ULONG r = m_refs.fetch_sub( 1 ) - 1;
	if ( r == 0 ) delete this;
	return r;
}

HRESULT IXMLDOMNodeList::get_length( long* pLength )
{
	if ( !pLength ) return E_POINTER;
	*pLength = (long)m_nodes.size();
	return S_OK;
}

HRESULT IXMLDOMNodeList::get_length( LONG* pLength )
{
	if ( !pLength ) return E_POINTER;
	*pLength = (LONG)m_nodes.size();
	return S_OK;
}

HRESULT IXMLDOMNodeList::get_item( long index, IXMLDOMNode** ppNode )
{
	if ( !ppNode ) return E_POINTER;
	*ppNode = NULL;
	if ( index < 0 || (size_t)index >= m_nodes.size() ) return S_FALSE;
	*ppNode = NewNode( m_pDoc, pugi::xml_node( m_nodes[(size_t)index] ) );
	return S_OK;
}

HRESULT IXMLDOMNodeList::nextNode( IXMLDOMNode** ppNode )
{
	if ( !ppNode ) return E_POINTER;
	*ppNode = NULL;
	if ( m_cursor >= m_nodes.size() ) return S_FALSE;
	*ppNode = NewNode( m_pDoc, pugi::xml_node( m_nodes[m_cursor++] ) );
	return S_OK;
}

HRESULT IXMLDOMNodeList::reset( void )
{
	m_cursor = 0;
	return S_OK;
}

//=============================================================================
// Files and encodings
//=============================================================================
static bool PathExists( const std::string& path )
{
	struct stat st;
	return stat( path.c_str(), &st ) == 0;
}

static std::string ResolvePath( std::string path )
{
	for ( size_t i = 0; i < path.size(); ++i ) if ( path[i] == '\\' ) path[i] = '/';
	if ( path.compare( 0, 8, "file:///" ) == 0 ) path = path.substr( 7 );
	if ( path.empty() || PathExists( path ) ) return path;

	// Case-insensitive lookup, one component at a time.
	std::string cur = path[0] == '/' ? "/" : "";
	size_t i = path[0] == '/' ? 1 : 0;
	while ( i <= path.size() )
	{
		size_t e = path.find( '/', i );
		if ( e == std::string::npos ) e = path.size();
		std::string comp = path.substr( i, e - i );
		i = e + 1;
		if ( comp.empty() ) continue;
		std::string base = cur.empty() ? "." : cur;
		std::string next = ( cur.empty() || cur == "/" ) ? cur + comp : cur + "/" + comp;
		if ( comp != "." && comp != ".." && !PathExists( next ) )
		{
			DIR* d = opendir( base.c_str() );
			if ( !d ) return path;
			struct dirent* ent;
			bool bFound = false;
			while ( ( ent = readdir( d ) ) != NULL )
			{
				if ( strcasecmp( ent->d_name, comp.c_str() ) == 0 )
				{
					next = ( cur.empty() || cur == "/" ) ? cur + ent->d_name : cur + "/" + ent->d_name;
					bFound = true;
					break;
				}
			}
			closedir( d );
			if ( !bFound ) return path;
		}
		cur = next;
	}
	return cur;
}

static bool ReadWholeFile( const std::string& path, std::string& out )
{
	FILE* f = NULL;
	if ( fopen_s( &f, path.c_str(), "rb" ) != 0 || !f ) return false;	// shim: \ -> / and case-insensitive lookup
	out.clear();
	char buf[65536];
	size_t n;
	while ( ( n = fread( buf, 1, sizeof( buf ), f ) ) > 0 ) out.append( buf, n );
	bool ok = !ferror( f );
	fclose( f );
	return ok;
}

static std::string Utf16BytesToUtf8( const char* p, size_t bytes, bool bBigEndian )
{
	std::u16string w;
	w.reserve( bytes / 2 );
	for ( size_t i = 0; i + 1 < bytes; i += 2 )
	{
		unsigned char a = (unsigned char)p[i], b = (unsigned char)p[i + 1];
		w += (char16_t)( bBigEndian ? ( ( a << 8 ) | b ) : ( ( b << 8 ) | a ) );
	}
	return NtlUtf16ToUtf8( w.data(), w.size() );
}

static std::string DeclaredEncoding( const std::string& raw )
{
	if ( raw.compare( 0, 5, "<?xml" ) != 0 ) return std::string();
	size_t end = raw.find( "?>" );
	if ( end == std::string::npos ) return std::string();
	std::string decl = raw.substr( 0, end );
	size_t p = decl.find( "encoding" );
	if ( p == std::string::npos ) return std::string();
	p = decl.find_first_of( "\"'", p );
	if ( p == std::string::npos ) return std::string();
	size_t q = decl.find( decl[p], p + 1 );
	if ( q == std::string::npos ) return std::string();
	std::string enc = decl.substr( p + 1, q - p - 1 );
	for ( size_t i = 0; i < enc.size(); ++i ) enc[i] = (char)tolower( (unsigned char)enc[i] );
	return enc;
}

static std::string IconvName( const std::string& enc )
{
	if ( enc == "euc-kr" || enc == "ks_c_5601-1987" || enc == "ks_c_5601" || enc == "korean" || enc == "cp949" ||
		 enc == "windows-949" || enc == "x-windows-949" || enc == "uhc" )
		return "CP949";
	if ( enc == "shift_jis" || enc == "shift-jis" || enc == "sjis" || enc == "x-sjis" || enc == "windows-31j" || enc == "cp932" )
		return "CP932";
	if ( enc == "gb2312" || enc == "gbk" || enc == "x-gbk" || enc == "cp936" )
		return "CP936";
	if ( enc == "big5" || enc == "cp950" )
		return "CP950";
	std::string up = enc;
	for ( size_t i = 0; i < up.size(); ++i ) up[i] = (char)toupper( (unsigned char)up[i] );
	return up;
}

static bool IconvToUtf8( const char* from, const std::string& in, std::string& out )
{
	iconv_t cd = iconv_open( "UTF-8", from );
	if ( cd == (iconv_t)-1 ) return false;
	out.assign( in.size() * 4 + 16, '\0' );
	char* inp = const_cast<char*>( in.data() );
	char* outp = &out[0];
	size_t inLeft = in.size(), outLeft = out.size();
	size_t r = iconv( cd, &inp, &inLeft, &outp, &outLeft );
	iconv_close( cd );
	if ( r == (size_t)-1 ) return false;
	out.resize( out.size() - outLeft );
	return true;
}

// Raw file bytes -> UTF-8 document text. On failure pszError gets the MSXML-like reason.
static bool DecodeDocument( const std::string& raw, std::string& utf8, const char** pszError )
{
	const unsigned char* u = (const unsigned char*)raw.data();
	size_t n = raw.size();
	if ( n >= 3 && u[0] == 0xEF && u[1] == 0xBB && u[2] == 0xBF ) { utf8 = raw.substr( 3 ); return true; }
	if ( n >= 2 && u[0] == 0xFF && u[1] == 0xFE ) { utf8 = Utf16BytesToUtf8( raw.data() + 2, n - 2, false ); return true; }
	if ( n >= 2 && u[0] == 0xFE && u[1] == 0xFF ) { utf8 = Utf16BytesToUtf8( raw.data() + 2, n - 2, true ); return true; }
	if ( n >= 2 && u[0] == '<' && u[1] == 0 ) { utf8 = Utf16BytesToUtf8( raw.data(), n, false ); return true; }
	if ( n >= 2 && u[0] == 0 && u[1] == '<' ) { utf8 = Utf16BytesToUtf8( raw.data(), n, true ); return true; }

	std::string enc = DeclaredEncoding( raw );
	if ( enc.empty() || enc == "utf-8" || enc == "utf8" || enc == "us-ascii" || enc == "ascii" )
	{
		utf8 = raw;
		return true;
	}
	if ( !IconvToUtf8( IconvName( enc ).c_str(), raw, utf8 ) )
	{
		*pszError = "System does not support the specified encoding, or the text contains invalid characters for it.";
		return false;
	}
	return true;
}

//=============================================================================
// CNtlXMLDoc
//=============================================================================
DWORD CNtlXMLDoc::m_dwNumberOfCreatedInstances = 0;

CNtlXMLDoc::CNtlXMLDoc(void)
{
	Init();
}

CNtlXMLDoc::~CNtlXMLDoc(void)
{
	Destroy();
}

void CNtlXMLDoc::Init()
{
	m_pXMLDocument = NULL;
	m_bIsFileLoaded = false;
}

bool CNtlXMLDoc::Create()
{
	if (NULL != m_pXMLDocument)
		return false;

	sNtlXmlDocState* pState = new sNtlXmlDocState;		// refs = 1, handed to the document node
	m_pXMLDocument = new IXMLDOMDocument(pState, pState->doc.internal_object());
	DocRelease(pState);									// the document node now holds it
	return true;
}

bool CNtlXMLDoc::Destroy()
{
	if (NULL != m_pXMLDocument)
	{
		m_pXMLDocument->Release();
		m_pXMLDocument = NULL;
	}

	m_bIsFileLoaded = false;

	return true;
}

bool CNtlXMLDoc::LoadUtf8Buffer(const char* pData, size_t nBytes, LONG* lLineNumber, BSTR* bstrErrorReasonString)
{
	sNtlXmlDocState* pState = m_pXMLDocument->GetDocStateLinux();
	pState->ResetCache();

	pugi::xml_parse_result result = pState->doc.load_buffer(pData, nBytes, NTL_XML_PARSE_FLAGS, pugi::encoding_utf8);
	if (!result)
	{
		if (lLineNumber)
		{
			LONG line = 1;
			size_t end = result.offset > 0 && (size_t)result.offset < nBytes ? (size_t)result.offset : nBytes;
			for (size_t i = 0; i < end; ++i)
				if (pData[i] == '\n') ++line;
			*lLineNumber = line;
		}
		if (bstrErrorReasonString)
			*bstrErrorReasonString = AllocBstrUtf8(result.description());
		pState->doc.reset();
		return false;
	}

	m_bIsFileLoaded = true;
	return true;
}

bool CNtlXMLDoc::Load(const WCHAR* pwszFileName, LONG* lLineNumber, BSTR* bstrErrorReasonString)
{
	LONG lDummyLine = 0;
	BSTR bstrDummy = NULL;
	if (NULL == lLineNumber) lLineNumber = &lDummyLine;
	if (NULL == bstrErrorReasonString) bstrErrorReasonString = &bstrDummy;
	*lLineNumber = 0;
	*bstrErrorReasonString = NULL;

	bool bResult = false;
	if (false != m_bIsFileLoaded)
		*bstrErrorReasonString = AllocBstrUtf8("The document is already loaded.");
	else if (NULL == m_pXMLDocument || NULL == pwszFileName)
		*bstrErrorReasonString = AllocBstrUtf8("The parameter is incorrect.");
	else
	{
		std::string raw, utf8;
		const char* pszError = NULL;
		if (false == ReadWholeFile(ResolvePath(ToUtf8(pwszFileName)), raw))
			*bstrErrorReasonString = AllocBstrUtf8("The system cannot find the file specified.");
		else if (false == DecodeDocument(raw, utf8, &pszError))
			*bstrErrorReasonString = AllocBstrUtf8(pszError);
		else
			bResult = LoadUtf8Buffer(utf8.data(), utf8.size(), lLineNumber, bstrErrorReasonString);
	}

	if (&bstrDummy == bstrErrorReasonString)
		::SysFreeString(bstrDummy);
	return bResult;
}

bool CNtlXMLDoc::Load(const WCHAR* pwszFileName)
{
	return Load(pwszFileName, NULL, NULL);
}

bool CNtlXMLDoc::Load(const char* pszFileName)
{
	if (false != m_bIsFileLoaded)
		return false;

	WCHAR wszUnicodeFileName[MAX_UNICODE_FILE_NAME_LENGTH + 1];
	ZeroMemory(wszUnicodeFileName, sizeof(WCHAR) * (MAX_UNICODE_FILE_NAME_LENGTH + 1));

	int iWrittenChars = ::MultiByteToWideChar(GetACP(), 0, pszFileName, -1, wszUnicodeFileName, MAX_UNICODE_FILE_NAME_LENGTH);
	wszUnicodeFileName[MAX_UNICODE_FILE_NAME_LENGTH] = NTL_W('\0');

	if (0 == iWrittenChars)
		return false;

	return Load(wszUnicodeFileName);
}

bool CNtlXMLDoc::LoadXML(const char* szXMLBuffer)
{
	if (false != m_bIsFileLoaded)
		return false;
	if (NULL == szXMLBuffer)
		return false;

	// Windows: ATL A2W (active code page) and then loadXML of the UTF-16 string.
	int nChars = ::MultiByteToWideChar(CP_ACP, 0, szXMLBuffer, -1, NULL, 0);
	if (0 >= nChars)
		return false;
	std::vector<WCHAR> wide((size_t)nChars + 1, 0);
	if (0 == ::MultiByteToWideChar(CP_ACP, 0, szXMLBuffer, -1, wide.data(), nChars))
		return false;

	return LoadXML(wide.data());
}

bool CNtlXMLDoc::LoadXML(const WCHAR* wszXMLBuffer)
{
	if (false != m_bIsFileLoaded)
		return false;
	if (NULL == m_pXMLDocument || NULL == wszXMLBuffer)
		return false;

	// A UTF-16 string: the encoding="" of the declaration does not apply (same as MSXML loadXML).
	std::string utf8 = ToUtf8(wszXMLBuffer);
	return LoadUtf8Buffer(utf8.data(), utf8.size(), NULL, NULL);
}

IXMLDOMNode* CNtlXMLDoc::SelectSingleNode(const WCHAR* pwszXPath)
{
	if (false == m_bIsFileLoaded)
		return NULL;
	if (NULL == pwszXPath)
		return NULL;

	IXMLDOMNode* pXMLNode = NULL;
	if (FAILED(m_pXMLDocument->selectSingleNode(pwszXPath, &pXMLNode)))
		return NULL;

	return pXMLNode;
}

IXMLDOMNode* CNtlXMLDoc::SelectSingleNode(const char* pszXPath)
{
	if (false == m_bIsFileLoaded)
		return NULL;

	WCHAR wszUnicodeXPath[MAX_UNICODE_XPATH_LENGTH + 1];
	ZeroMemory(wszUnicodeXPath, sizeof(WCHAR) * (MAX_UNICODE_XPATH_LENGTH + 1));

	int iWrittenChars = ::MultiByteToWideChar(GetACP(), 0, pszXPath, -1, wszUnicodeXPath, MAX_UNICODE_XPATH_LENGTH);
	wszUnicodeXPath[MAX_UNICODE_XPATH_LENGTH] = NTL_W('\0');

	if (0 == iWrittenChars)
		return NULL;

	return SelectSingleNode(wszUnicodeXPath);
}

IXMLDOMNodeList* CNtlXMLDoc::SelectNodeList(const WCHAR* pwszXPath)
{
	if (false == m_bIsFileLoaded)
		return NULL;
	if (NULL == pwszXPath)
		return NULL;

	IXMLDOMNodeList* pXMLNodeList = NULL;
	if (FAILED(m_pXMLDocument->selectNodes(pwszXPath, &pXMLNodeList)))
		return NULL;

	return pXMLNodeList;
}

IXMLDOMNodeList* CNtlXMLDoc::SelectNodeList(const char* pszXPath)
{
	if (false == m_bIsFileLoaded)
		return NULL;

	WCHAR wszUnicodeXPath[MAX_UNICODE_XPATH_LENGTH + 1];
	ZeroMemory(wszUnicodeXPath, sizeof(WCHAR) * (MAX_UNICODE_XPATH_LENGTH + 1));

	int iWrittenChars = ::MultiByteToWideChar(GetACP(), 0, pszXPath, -1, wszUnicodeXPath, MAX_UNICODE_XPATH_LENGTH);
	wszUnicodeXPath[MAX_UNICODE_XPATH_LENGTH] = NTL_W('\0');

	if (0 == iWrittenChars)
		return NULL;

	return SelectNodeList(wszUnicodeXPath);
}

bool CNtlXMLDoc::GetTextWithAttributeName(IXMLDOMNode* pNode, const WCHAR* pwszAttributeName, WCHAR* pwszResultText, int nBufferSizeInWChars)
{
	if (NULL == pNode || NULL == pwszAttributeName || NULL == pwszResultText)
		return false;
	if (0 >= nBufferSizeInWChars)
		return false;

	BSTR bstrValue = NULL;
	pNode->GetAttributeValueLinux(pwszAttributeName, &bstrValue);
	if (NULL == bstrValue)
		return false;

	if (wcslen(bstrValue) >= (size_t)nBufferSizeInWChars)
	{
		::SysFreeString(bstrValue);
		return false;
	}

	wcscpy_s(pwszResultText, nBufferSizeInWChars, bstrValue);
	::SysFreeString(bstrValue);

	return true;
}

bool CNtlXMLDoc::GetTextWithAttributeName(IXMLDOMNode* pNode, const char* pszAttributeName, char* pszResultText, int nBufferSizeInBytes)
{
	if (NULL == pNode || NULL == pszAttributeName || NULL == pszResultText)
		return false;
	if (0 >= nBufferSizeInBytes)
		return false;

	int nRequiredBytes = MultiByteToWideChar(GetACP(), 0, pszAttributeName, -1, NULL, 0);
	if (0 == nRequiredBytes)
		return false;
	if (nRequiredBytes > (CNtlXMLDoc::MAX_ATTRIBUTE_NAME_IN_WCHAR + 1))
		return false;

	WCHAR pwszAttributeNameInWChar[CNtlXMLDoc::MAX_ATTRIBUTE_NAME_IN_WCHAR + 1];

	int nUsedBufferSize = MultiByteToWideChar(GetACP(), 0, pszAttributeName, -1, pwszAttributeNameInWChar, (CNtlXMLDoc::MAX_ATTRIBUTE_NAME_IN_WCHAR + 1));
	if (0 == nUsedBufferSize)
		return false;

	BSTR bstrValue = NULL;
	pNode->GetAttributeValueLinux(pwszAttributeNameInWChar, &bstrValue);
	if (NULL == bstrValue)
		return false;

	nRequiredBytes = WideCharToMultiByte(::GetACP(), 0, bstrValue, -1, pszResultText, 0, NULL, NULL);
	if (nRequiredBytes > nBufferSizeInBytes)
	{
		::SysFreeString(bstrValue);
		return false;
	}

	WideCharToMultiByte(GetACP(), 0, bstrValue, -1, pszResultText, nBufferSizeInBytes, NULL, NULL);
	::SysFreeString(bstrValue);
	return true;
}

bool CNtlXMLDoc::GetDataWithXPath(const WCHAR* pwszXPath, WCHAR* pwszResultData, int nBufferSizeInWChars)
{
	if (NULL == pwszXPath || NULL == pwszResultData || 0 >= nBufferSizeInWChars)
		return false;
	if (NULL == m_pXMLDocument)
		return false;

	IXMLDOMNode* pNode = NULL;
	m_pXMLDocument->selectSingleNode(pwszXPath, &pNode);

	if (!pNode)
		return false;

	BSTR bstr = NULL;
	if (FAILED(pNode->get_text(&bstr)))
	{
		::SysFreeString(bstr);
		pNode->Release();
		return false;
	}

	wcscpy_s(pwszResultData, nBufferSizeInWChars, bstr);

	::SysFreeString(bstr);
	pNode->Release();

	return true;
}

bool CNtlXMLDoc::GetDataWithXPath(const char* pszXPath, char* pszResultData, int nBufferSizeInBytes)
{
	if (NULL == pszXPath || NULL == pszResultData || 0 >= nBufferSizeInBytes)
		return false;

	WCHAR wszUnicodeXPath[1024 + 1];

	int iRequiredChars = ::MultiByteToWideChar(GetACP(), 0, pszXPath, -1, NULL, 0);
	if (_countof(wszUnicodeXPath) < iRequiredChars)
		return false;

	int iWrittenChars = ::MultiByteToWideChar(GetACP(), 0, pszXPath, -1, wszUnicodeXPath, _countof(wszUnicodeXPath));
	if (0 == iWrittenChars)
		return false;
	wszUnicodeXPath[_countof(wszUnicodeXPath) - 1] = NTL_W('\0');

	WCHAR wszUnicodeResultData[1024 + 1];
	if (false == GetDataWithXPath(wszUnicodeXPath, wszUnicodeResultData, _countof(wszUnicodeResultData)))
		return false;

	iRequiredChars = ::WideCharToMultiByte(GetACP(), 0, wszUnicodeResultData, -1, NULL, 0, NULL, NULL);
	if (nBufferSizeInBytes < iRequiredChars)
		return false;

	iWrittenChars = ::WideCharToMultiByte(GetACP(), 0, wszUnicodeResultData, -1, pszResultData, nBufferSizeInBytes, NULL, NULL);
	if (0 == iWrittenChars)
		return false;
	pszResultData[nBufferSizeInBytes - 1] = '\0';

	return true;
}

bool CNtlXMLDoc::SetIndent(const WCHAR* szIndentFileName)
{
	(void)szIndentFileName;
	return false;	// XSL transforms are not available without MSXML; the server never calls this
}

IXMLDOMDocument* CNtlXMLDoc::GetDocument(void)
{
	return m_pXMLDocument;
}

#endif // !_WIN32
