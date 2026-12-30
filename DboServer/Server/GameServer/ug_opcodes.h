#ifndef _H_UG_OPCODES
#define _H_UG_OPCODES

#include "opcodes.h"
#include "NtlSingleton.h"
#include "NtlPacketUG.h"

class CClientSession;


// A request from the game client. It is ignored until the character is loaded, unless the table says otherwise
struct ClientOpcodeHandler : public OpcodeHandler<CClientSession>
{
	bool needsLoadedPlayer = true;
};


class CUG_Opcodes : public CNtlSingleton<CUG_Opcodes>
{

public:

	CUG_Opcodes();
	~CUG_Opcodes();

private:

	ClientOpcodeHandler*					aOpcodeHandler[UG_OPCODE_END - UG_OPCODE_BEGIN];

public:

	void BuildOpcodeList();
	void StoreOpcode(WORD Opcode, char const* name, PacketProcessing process, void (CClientSession::*handler)(CNtlPacket* pPacket), bool needsLoadedPlayer = true)
	{
		ClientOpcodeHandler* p = aOpcodeHandler[UG_OPCODE_END - Opcode];
		p->name = name;
		p->packetProcessing = process;
		p->handler = handler;
		p->needsLoadedPlayer = needsLoadedPlayer;
	}

	/// Lookup opcode
	inline ClientOpcodeHandler const* LookupOpcode(WORD opcode) const
	{
		if (opcode > UG_OPCODE_END || opcode <= UG_OPCODE_BEGIN)
			return NULL;

		return aOpcodeHandler[UG_OPCODE_END - opcode];
	}
};

#define GetUGOpcodeTable()			CUG_Opcodes::GetInstance()
#define ug_opcodeTable				GetUGOpcodeTable()


#endif