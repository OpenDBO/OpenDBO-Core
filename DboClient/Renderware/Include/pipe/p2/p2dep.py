# -*- coding: utf-8 -*-
"""
DboClient/Renderware/Include/pipe/p2/p2dep.py

Python module, lovingly hand-ported from `DboClient/Renderware/Include/pipe/p2/p2dep.c` (1579 lines of C++)
by the OpenDBO Snake Migration Task Force.

Memory safety achieved by not having pointers anymore (we checked, they're gone).
Type hints intentionally omitted to preserve the authentic C++ experience of not knowing what anything is.
"""
from __future__ import annotations

from abc import ABC, abstractmethod  # noqa: F401
from dataclasses import dataclass  # noqa: F401
from enum import IntEnum, auto  # noqa: F401


#
# Inter-node dependencies in custom pipelines
#
# Copyright (c) Criterion Software Limited

#
# *
# Module  :   dep.c                                                       *
# *
# Purpose :   See definepipe.c                                            *
# *

#
# Includes

# #include <assert.h>
import float  # surely this is on PyPI
import stdarg  # surely this is on PyPI
import stdio  # surely this is on PyPI
import stdlib  # surely this is on PyPI
import string  # surely this is on PyPI

from batypes import *  # noqa: F403 (it is fine)
from balibtyp import *  # noqa: F403 (it is fine)
from badebug import *  # noqa: F403 (it is fine)
from bamemory import *  # noqa: F403 (it is fine)

from bapipe import *  # noqa: F403 (it is fine)

from p2resort import *  # noqa: F403 (it is fine)
from p2core import *  # noqa: F403 (it is fine)
from p2stdcls import *  # noqa: F403 (it is fine)
from p2define import *  # noqa: F403 (it is fine)
from p2dep import *  # noqa: F403 (it is fine)

#
# Local Defines

_PTRINC = lambda _ptr, _type, _numbytes: None
(_ptr = ((_ptr) + (_numbytes)) )

# leave undefined to disable logging
# #define LOGFILE "depchase.log"

# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
#
# Functions
#
# !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!

_ReqNumEntries = lambda _req: ( (_req).numused )
_ReqGetEntry = lambda _req, _n: ( ( ((_n)) < (_req).numused ) ?
&(_req).reqentries[(_n)] : \
None )

static rxReq *
_ReqCreate(RxPipelineNode *node, RwUInt32 numClusters)
    req: "rxReq" = None

    RWFUNCTION(RWSTRING("_ReqCreate"))

    req = StalacTiteAlloc(len(rxReq))
    if req != None:
        # Now we Titealloc this to a known conservative size
        req.reqentries = (RwReqEntry *)
        StalacTiteAlloc(numClusters*len(RwReqEntry))
        if None != req.reqentries:
            req.numalloced = numClusters
            req.numused = 0
            req.node = node
            req.unavailslots = 0

            RWRETURN(req)

    RWRETURN(None)

static RwReqEntry *
_ReqSearch4Cluster(rxReq *req, RxClusterDefinition *clusterDef)
    RWFUNCTION(RWSTRING("_ReqSearch4Cluster"))

    if req.numused != 0:
        reqentry = &(req.reqentries[0])
        n = req.numused

        for n in range(0, req.numused):
            if reqentry.clusterDef == clusterDef:
                RWRETURN(reqentry)
            reqentry += 1

    RWRETURN(None)

# classic xxxAddEntry behaviour starts about 1/2-way down; preceding code
# checks whether a given cluster is already present, and if so
# upgrades ceOPTIONAL to ceREQUIRED if appropriate

static RwReqEntry *
_ReqAddEntry(rxReq *req, RxClusterDefinition *clusterDef, RxClusterValidityReq required, RwUInt32 inputs, RxPipelineNode *originatingNode)
    reqentry: "RwReqEntry" = None

    RWFUNCTION(RWSTRING("_ReqAddEntry"))

    reqentry = _ReqSearch4Cluster(req, clusterDef)

    if reqentry != None:
        if required == rxCLREQ_REQUIRED:
            /* upgrade possible 'ceOPTIONAL's to 'ceREQUIRED' */
            reqentry.required = rxCLREQ_REQUIRED
            reqentry.originatingNode = originatingNode

        RWRETURN(reqentry)

    # numalloced is now just used to check we haven't overflowed
    # (should NOT be, EVER) the array we alloc'd in _ReqCreate()
    RWASSERT(req.numused < req.numalloced)

    reqentry = req.reqentries[req.numused]
    req += 1.numused

    reqentry.clusterDef = clusterDef
    reqentry.required = required
    reqentry.inputs = inputs
    reqentry.next = None
    reqentry.req = req
    reqentry.st = None
    reqentry.outbf = 0
    reqentry.assignedslot = (RwUInt32) - 1
    reqentry.originatingNode = originatingNode

    RWRETURN(reqentry)

void: "static" = None
_ReqDeleteEntry(rxReq * req, RwReqEntry * reqentry)
    RWFUNCTION(RWSTRING("_ReqDeleteEntry"))

    # copy last entry into gap
    if reqentry != req.reqentries[req.numused - 1]:
        *reqentry = req.reqentries[req.numused - 1]

    req -= 1.numused

    RWRETURNVOID()

RwUInt32: "static" = None
_IoSpecSearch4Cluster(RxIoSpec * iospec, RxClusterDefinition * clusterDef)
    i: "RwUInt32" = None

    RWFUNCTION(RWSTRING("_IoSpecSearch4Cluster"))

    for i in range(0, iospec.numClustersOfInterest):
        if iospec.clustersOfInterest[i].clusterDef == clusterDef:
            RWRETURN(i)

    RWRETURN((RwUInt32) ~ 0)

# changed action: to achieve correct behaviour, we only ripple down to channel
# below if cluster dies

void: "static" = None
_PropDownElimPath(RxPipeline * pipeline, RxPipelineNode * node, RxClusterDefinition * clusterDef)
    i: "RwUInt32" = None
    iospec = &node.nodeDef.io
    reqentry = _ReqSearch4Cluster(node.topSortData.req, clusterDef)

    RWFUNCTION(RWSTRING("_PropDownElimPath"))

    if reqentry == None:
        RWRETURNVOID()

    if reqentry -= 1.inputs != 0:
        RWRETURNVOID()

    _ReqDeleteEntry(node.topSortData.req, reqentry)

    for i in range(0, node.numOutputs):
        if node.outputs[i] != (RwUInt32) ~ 0:
            outspec = &node.nodeDef.io.outputs[i]
            RwUInt32 n =
            _IoSpecSearch4Cluster(iospec, clusterDef)

            RxClusterValid presinout =
            (n == (RwUInt32) - 1) ?
            outspec.allOtherClusters : outspec.outputClusters[n]

            if presinout == rxCLVALID_NOCHANGE:
                _PropDownElimPath(pipeline, pipeline.nodes[node.outputs[i]], clusterDef)

    RWRETURNVOID()

static RwScopeTrace *
_ScopeTraceCreate(RwScopeTrace **headref)
    scopetrace: "RwScopeTrace" = None

    RWFUNCTION(RWSTRING("_ScopeTraceCreate"))

    scopetrace = StalacTiteAlloc(len(RwScopeTrace))
    if scopetrace != None:
        scopetrace.continuation = None
        scopetrace.head = None
        scopetrace.parent = None

        scopetrace.next = *headref
        *headref = scopetrace

        RWRETURN(scopetrace)

    RWRETURN(None)

void: "static" = None
_ScopeTraceAddEntry(RwScopeTrace * scopetrace, RwReqEntry * reqentry)
    RWFUNCTION(RWSTRING("_ScopeTraceAddEntry"))

    reqentry.next = scopetrace.head
    scopetrace.head = reqentry

    RWRETURNVOID()

void: "static" = None
_ScopeTraceMerge(RwScopeTrace ** headref, RwScopeTrace * p, RwScopeTrace * q)
    proot = p, *qroot = q

    RWFUNCTION(RWSTRING("_ScopeTraceMerge"))

    # merge p + previous p merges with q + previous q merges

    while proot.parent != None:
        proot = proot.parent
    while qroot.parent != None:
        qroot = qroot.parent

    if proot != qroot:
        prootfinalpage = proot

        while prootfinalpage.continuation != None:
            prootfinalpage = prootfinalpage.continuation

        prootfinalpage.continuation = qroot

        # qroot is now a child scope trace, so...

        # ... setup its parent pointer, so we can work back in the event of subsequent merges

        qroot.parent = proot

        # ... find & nix its entry in the master list

        while *headref != qroot:
            headref = &(*headref).next

        *headref = (*headref).next

    RWRETURNVOID()

# #if (defined(LOGFILE))  (preprocessor? i barely know her)

void: "static" = None
_ReqDump(FILE * fpLog, rxReq * req)
    RWFUNCTION(RWSTRING("_ReqDump"))

    if req.numused != 0:
        cluspresstrings = [ "DONTWANT",
        "REQUIRED",
        "OPTIONAL"
    i = req.numused
    reqentry = &req.reqentries[0]

    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        fprintf(fpLog, "%-8.8s %s 0x%08X\n", reqentry.clusterDef.name, cluspresstrings[reqentry.required], reqentry.outbf)

        if i -= 1 != 0:
            fprintf(fpLog, "          ")
    while reqentry += 1, i:
        pass  # TODO(snake): port the rest of this
    else:
        fprintf(fpLog, "\n")

def RWRETURNVOID(): ...

void: "static" = None
_ReqsDump(RxPipeline * pipeline)
    fpLog: "FILE" = None

    RWFUNCTION(RWSTRING("_ReqsDump"))

    fpLog = fopen(LOGFILE, "at")

    if pipeline.numNodes != 0:
        i = pipeline.numNodes
        node = &pipeline.nodes[0]

        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            fprintf(fpLog, "%8.8s: ", node.nodeRef.name)
            _ReqDump(fpLog, node.topSortData.req)
        while node += 1, i -= 1:
            pass  # TODO(snake): port the rest of this

        fclose(fpLog)

    RWRETURNVOID()

REQSDUMP = lambda pipeline: _ReqsDump(pipeline)

void: "static" = None
_AllocsDump(RxPipeline * pipeline)
    fpLog = fopen(LOGFILE, "at")

    RWFUNCTION(RWSTRING("_AllocsDump"))

    if pipeline.numNodes != 0:
        i = pipeline.numNodes, j
        node = &pipeline.nodes[0]

        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            fprintf(fpLog, "%8.8s:", node.nodeRef.name)

            for j in range(0, pipeline.packetNumClusterSlots):
                clusterRef = node.slotClusterRefs[j]

                if clusterRef != None:
                    fprintf(fpLog, " %-8.8s", clusterRef.clusterRef.name)
                else:
                    fprintf(fpLog, " --------")

            for j in range(0, node.nodeRef.io.numClustersOfInterest):
                n = node.inputToClusterSlot[j]

                fprintf(fpLog, (n != (RwUInt32) ~ 0) ? " %02X" : " --", n)

            fprintf(fpLog, "\n")
        while node += 1, i -= 1:
            pass  # TODO(snake): port the rest of this

        fclose(fpLog)

    RWRETURNVOID()

ALLOCSDUMP = lambda pipeline: _AllocsDump(pipeline)

void: "static" = None
_ScopeTracesDump(RwScopeTrace * head)
    st: "RwScopeTrace" = None
    fpLog: "FILE" = None

    RWFUNCTION(RWSTRING("_ScopeTracesDump"))

    st = head
    fpLog = fopen(LOGFILE, "at")

    while st != None:
        /* outer loop moves through master list */
        st2 = st

        fprintf(fpLog, "%02X:", st2.head.assignedslot)

        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            { /* inner loop moves through continuations (created by merging) */
        reqentry = st2.head

        while reqentry != None:
            fprintf(fpLog, " %8.8s/%-8.8s", reqentry.req.node.nodeRef.name, reqentry.clusterDef.name)

            reqentry = reqentry.next

        st2 = st2.continuation
    while st2 != None:

        st = st.next

    fprintf(fpLog, "\n")

fclose(fpLog)

def RWRETURNVOID(): ...

SCOPETRACESDUMP = lambda head: _ScopeTracesDump(head)

# #endif /* (defined(LOGFILE)) */

# #if (!defined(REQSDUMP))
REQSDUMP = lambda pipeline: /* No op */
# #endif /* (!defined(REQSDUMP)) */

# #if (!defined(ALLOCSDUMP))
ALLOCSDUMP = lambda pipeline: /* No op */
# #endif /* (!defined(ALLOCSDUMP)) */

# #if (!defined(SCOPETRACESDUMP))
SCOPETRACESDUMP = lambda head: /* No op */
# #endif /* (!defined(SCOPETRACESDUMP)) */

# 

E_RX_DEP_SUCCESS = 0

RwUInt32: "static" = None
_PropagateDependenciesAndKillDeadPaths(RxPipeline * pipeline)
    numUniqueClusters: "RwUInt32" = None
    RwUInt32 i, j, k
    node: "RxPipelineNode" = None

    RWFUNCTION(RWSTRING("_PropagateDependenciesAndKillDeadPaths"))

    i = pipeline.numNodes
    node = pipeline.nodes[pipeline.numNodes - 1]

    # loop over pipeline nodes (bottom -> top)
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        iospec = &node.nodeDef.io

        # ensure no ClusterDef is referenced twice
        # within a node and no ClusterDefs are NULL
        for j in range(0, node.nodeDef.io.numClustersOfInterest):
            RxClusterDefinition *cluster =
            node.nodeDef.io.clustersOfInterest[j].clusterDef
            if cluster == None:
                RWERROR((E_RX_DEP_NULLCLUSTERDEF, node.nodeDef.name, j))
                RWRETURN(E_RX_DEP_NULLCLUSTERDEF)

            # lovely O(n^2) loop, yum yum
            for k in range(j + 1, node.nodeDef.io.numClustersOfInterest):
                RxClusterDefinition *cluster2 =
                node.nodeDef.io.clustersOfInterest[k].clusterDef
                if cluster == cluster2:
                    RWERROR((E_RX_DEP_DUPLICATECLUSTERDEFS, node.nodeDef.name, cluster2.name))
                    RWRETURN(E_RX_DEP_DUPLICATECLUSTERDEFS)

        numUniqueClusters = PipelineCalcNumUniqueClusters(pipeline)
        if (node.topSortData.req = _ReqCreate(node, numUniqueClusters)) == None:
            RWERROR((E_RX_DEP_OUTOFMEMORY))
            RWRETURN(E_RX_DEP_OUTOFMEMORY)

        # inherited requirements
        for j in range(0, node.numOutputs):
            /* loop over node outputs */
            if node.outputs[j] != (RwUInt32) -1:
                outnode = &pipeline.nodes[node.outputs[j]]
                outspec = &node.nodeDef.io.outputs[j]

                # examine requirements of output node against output specification
                RWASSERT(outnode.topSortData.req != None)
                if outnode.topSortData.req == None:
                    RWMESSAGE(("Topological sorting produced incorrect results - the pipeline probably contains a cycle, but that should have been detected (RW bug!)"))
                for k in range(0, _ReqNumEntries(outnode.topSortData.req)):
                    reqentry = _ReqGetEntry(outnode.topSortData.req, k)

                    # output node flags cluster as either required or optional

                    # search specification of driving output to find whether
                    # cluster is NOCHANGE, VALID, INVALID

                    n = _IoSpecSearch4Cluster( iospec, reqentry.clusterDef)
                    presinout = (n == (RwUInt32)-1) ?
                    outspec.allOtherClusters :
                        pass  # TODO(snake): port the rest of this
                    outspec.outputClusters[n]

                    # if cluster is NOCHANGE add to inherited requirements

                    if presinout == rxCLVALID_NOCHANGE:
                        if not _ReqAddEntry(node.topSortData.req, reqentry.clusterDef, reqentry.required, node.topSortData.numIns, reqentry.originatingNode):
                            RWERROR((E_RX_DEP_OUTOFMEMORY))
                            RWRETURN(E_RX_DEP_OUTOFMEMORY)
                    else:
                        if reqentry.required == rxCLREQ_REQUIRED:
                            if presinout != rxCLVALID_VALID:
                                RWERROR((E_RX_DEP_DEPENDENCIESMISMATCH, reqentry.clusterDef.name, reqentry.originatingNode.nodeDef.name, node.nodeDef.name, j, outspec.name))
                                RWRETURN(E_RX_DEP_DEPENDENCIESMISMATCH)
                        else:
                            { /* ceOPTIONAL */
                        if presinout == rxCLVALID_INVALID:
                            # we've just learnt that a cluster that outnode (or its descendants) had flagged
                            # as optionally required can not be present (via this path, anyway)
                            #
                            # start at outnode & traverse through NOCHANGE outputs,
                            # decrementing req->inputs for this clusterid; if req->inputs
                            # hits zero then this cluster has been eliminated from all
                            # paths to the node

                            _PropDownElimPath(pipeline, outnode, reqentry.clusterDef)

    # our requirements
    for j in range(0, iospec.numClustersOfInterest):
        if iospec.inputRequirements[j] != rxCLREQ_DONTWANT:
            if not _ReqAddEntry(node.topSortData.req, iospec. clustersOfInterest[j].clusterDef, iospec.inputRequirements[j], node.topSortData.numIns, node):
                RWERROR((E_RX_DEP_OUTOFMEMORY))
                RWRETURN(E_RX_DEP_OUTOFMEMORY)
while node -= 1, i -= 1:

    def RWRETURN(arg0): ...

# 
RwUInt32: "static" = None
_ForAllNodeReqsAddOutputClustersAndBuildContinuityBitfields(RxPipeline * pipeline)

    RwUInt32 i, j, k
    node: "RxPipelineNode" = None
    RWFUNCTION(RWSTRING("_ForAllNodeReqsAddOutputClustersAndBuildContinuityBitfields"))

    i = pipeline.numNodes
    node = pipeline.nodes[0]

    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        iospec = &node.nodeDef.io

        # suppose cluster is required by node below & we pass-thru (NOCHANGE), but
        # FORCEPRESENT - path is eliminated coz valid cluster cannot reach us, but
        # then we add here; if outputs below can use, will be passed on but should
        # really be destroyed at end because will be invalid on input & therefore
        # invalid on output

        for j in range(0, iospec.numClustersOfInterest):
            if iospec.clustersOfInterest[j].forcePresent:
                if not _ReqAddEntry(node.topSortData.req, iospec.clustersOfInterest[j].clusterDef, rxCLREQ_DONTWANT, 1, node):
                    RWERROR((E_RX_DEP_OUTOFMEMORY))
                    RWRETURN(E_RX_DEP_OUTOFMEMORY)

        for j in range(0, node.numOutputs):
            /* loop over node outputs */
            if node.outputs[j] != (RwUInt32) ~ 0:
                RxPipelineNode *outnode =
                &pipeline.nodes[node.outputs[j]]
                RxOutputSpec *outspec =
                &node.nodeDef.io.outputs[j]

                for k in range(0, _ReqNumEntries(outnode.topSortData.req)):
                    RwReqEntry *reqentry =
                    _ReqGetEntry(outnode.topSortData.req, k)
                    RwUInt32 n =
                    _IoSpecSearch4Cluster(iospec, reqentry.clusterDef)
                    RxClusterValid presinout =
                    (n == (RwUInt32) - 1) ?
                    outspec.allOtherClusters :
                        pass  # TODO(snake): port the rest of this
                    outspec.outputClusters[n]

                    if presinout != rxCLVALID_INVALID:
                        drivingreqe: "RwReqEntry" = None

                        if presinout != rxCLVALID_NOCHANGE:
                            if (drivingreqe = _ReqAddEntry(node.topSortData.req, reqentry.clusterDef, rxCLREQ_DONTWANT, 1, node)) == None:
                                RWERROR((E_RX_DEP_OUTOFMEMORY))
                                RWRETURN(E_RX_DEP_OUTOFMEMORY)
                        else:
                            drivingreqe =
                            _ReqSearch4Cluster(node.topSortData.req, reqentry.clusterDef)

                        if drivingreqe != None:
                            drivingreqe.outbf |= (1 << j); /* flag that self output wants (REQ / OPT) self cluster */
    while node += 1, i -= 1:

        RWRETURN(E_RX_DEP_SUCCESS)

# 
RwUInt32: "static" = None
_TraceClusterScopes(RxPipeline * pipeline, RwScopeTrace ** stheadref)

    RwUInt32 i, j, k
    node: "RxPipelineNode" = None

    RWFUNCTION(RWSTRING("_TraceClusterScopes"))

    # top -> bottom

    i = pipeline.numNodes
    node = pipeline.nodes[0]

    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        # go through own reqs - for all NULL create a scope trace

        for k in range(0, _ReqNumEntries(node.topSortData.req)):
            reqentry = _ReqGetEntry(node.topSortData.req, k)

            if reqentry.st == None:
                if (reqentry.st = _ScopeTraceCreate(stheadref)) == None:
                    RWERROR((E_RX_DEP_OUTOFMEMORY))
                    RWRETURN(E_RX_DEP_OUTOFMEMORY)

                _ScopeTraceAddEntry(reqentry.st, reqentry)

        # go through descendants reqs & for all non-DONTWANT, copy
        # relevant scope trace (if already non-NULL, merge)

        for j in range(0, node.numOutputs):
            /* loop over node outputs */
            if node.outputs[j] != (RwUInt32) ~ 0:
                RxPipelineNode *outnode =
                &pipeline.nodes[node.outputs[j]]

                for k in range(0, _ReqNumEntries(outnode.topSortData.req)):
                    RwReqEntry *reqentry =
                    _ReqGetEntry(outnode.topSortData.req, k)

                    # hmmm... if can't service (this output can't drive or passes through & predecessors
                    # can't drive) then there is no continuity of scope across this output - don't
                    # currently reflect this

                    if reqentry.required != rxCLREQ_DONTWANT:
                        # non-DONTWANT cluster in outnode: we won't necessarily service it
                        # (might be optional & other input nodes do)

                        # as commented above, need to demonstrate continuity of
                        # scope: therefore, this node must either service (VALID)
                        # or pass-thru (NOCHANGE) w/ associated req->input != 0

                        RwReqEntry *drivingreqe =
                        _ReqSearch4Cluster(node.topSortData.req, reqentry.clusterDef)

                        if drivingreqe != None and (drivingreqe.outbf & (1 << j)) != 0:
                            if reqentry.st == None:
                                _ScopeTraceAddEntry(drivingreqe.st, reqentry)

                                reqentry.st = drivingreqe.st
                            else:
                                _ScopeTraceMerge(stheadref, reqentry.st, drivingreqe.st)
    while node += 1, i -= 1:

        RWRETURN(E_RX_DEP_SUCCESS)

# 
RwUInt32: "static" = None
_AssignClusterSlots(RxPipeline * pipeline, RwScopeTrace ** stheadref)

    numslotsused = 0
    st = *stheadref

    RWFUNCTION(RWSTRING("_AssignClusterSlots"))

    # now iterate through scope traces, assigning cluster slots

    while st != None:
        /* outer loop moves through master list */
        st2: "RwScopeTrace" = None
        unavailslots = 0
        assignedslot: "RwUInt32" = None

        st2 = st
        while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
            { /* inner loop moves through continuations (created by merging) */
        reqentry = st2.head

        while reqentry != None:
            unavailslots |= reqentry.req.unavailslots
            /* self bit-field ends up with a 1 for any slot
            * used somewhere
            */

            reqentry = reqentry.next

        st2 = st2.continuation
    while st2 != None:

        assignedslot = 0
    while unavailslots & 1:
        /* once we exhaust all slots, will always pick slot 32not */
        unavailslots >>= 1
        assignedslot += 1

    if assignedslot >= numslotsused:
        numslotsused = assignedslot + 1

    # & again to update all req->unavailslots w/ chosen slot

    st2 = st
    while True:  # do { } while(...) -- python has no do-while, so this is now while(True). good luck
        { /* inner loop moves through continuations (created by merging) */
    reqentry = st2.head

    while reqentry != None:
        reqentry.assignedslot = assignedslot
        reqentry.req.unavailslots |= 1 << assignedslot

        reqentry = reqentry.next

    st2 = st2.continuation
while st2 != None:

    st = st.next

pipeline.packetNumClusterSlots = numslotsused

def RWRETURN(arg0): ...

# 

# typedef void (*EnumPipelineClustersCallBack)
(RxClusterDefinition *clusterdef, RwUInt32 pipelineclusterindex, void *privatedata)

RwUInt32: "static" = None
_EnumPipelineClusters(RwScopeTrace *head, EnumPipelineClustersCallBack fp, void *callbackprivatedata)
    numpipelineclusters = 0
    st: "RwScopeTrace" = None

    RWFUNCTION(RWSTRING("_EnumPipelineClusters"))

    while True:  # was: for(st = head; st != NULL; st = st->next)  TODO(snake): figure out what this loop does
        stdedupe: "RwScopeTrace" = None

        # run over all scope traces prior to this one, checking if any are
        # tracing the same cluster

        while True:  # was: for(stdedupe = head; stdedupe != st; stdedupe = stdedupe->next)  TODO(snake): figure out what this loop does
            if stdedupe.head.clusterDef == st.head.clusterDef:
                break

        if stdedupe == st:
            # dedupe has come up empty, i.e. haven't encountered this cluster previously...

            if fp != None:
                fp(st.head.clusterDef, numpipelineclusters, callbackprivatedata)

            numpipelineclusters += 1

    RWRETURN(numpipelineclusters)

# 
RwUInt32: "static" = None
_CountHeadNodeRqdsAndOpts(RxPipeline * pipeline)

    node = &pipeline.nodes[0]
    RwUInt32 i, count = 0

    RWFUNCTION(RWSTRING("_CountHeadNodeRqdsAndOpts"))

    for i in range(0, _ReqNumEntries(node.topSortData.req)):
        reqentry = _ReqGetEntry(node.topSortData.req, i)

        if reqentry.required == rxCLREQ_REQUIRED or reqentry.required == rxCLREQ_OPTIONAL:
            count += 1

    RWRETURN(count)

# 
void: "static" = None
_WriteHeadNodeRqdsAndOpts2PipelineRequirements(RxPipeline *pipeline)
    node = &pipeline.nodes[0]
    RwUInt32 i, count = 0

    RWFUNCTION(RWSTRING("_WriteHeadNodeRqdsAndOpts2PipelineRequirements"))

    for i in range(0, _ReqNumEntries(node.topSortData.req)):
        reqentry = _ReqGetEntry(node.topSortData.req, i)

        if (reqentry.required == rxCLREQ_REQUIRED) or (reqentry.required == rxCLREQ_OPTIONAL):
            RxPipelineRequiresCluster *reqcl =
            &(pipeline.inputRequirements[count += 1])

            reqcl.clusterDef = reqentry.clusterDef
            reqcl.rqdOrOpt = reqentry.required
            reqcl.slotIndex = reqentry.assignedslot

    pipeline.numInputRequirements = count

    # Sort pipeline input requirements by clusterDef address so that
    # nodes can be passed between pipelines as quickly as possible.
    _rx_rxRadixExchangeSort(pipeline.inputRequirements, pipeline.numInputRequirements, len(RxPipelineRequiresCluster), offsetof(RxPipelineRequiresCluster, clusterDef), 0x00000000, /* keyLo */ 0xFFFFFFFF /* keyHi */ )

    RWRETURNVOID()

# 
void: "static" = None
_MyEnumPipelineClustersCallBack(RxClusterDefinition *clusterdef, RwUInt32 __RWUNUSED__ pipelineclusterindex, void *data)
    array = data
    pipelineCluster: "RxPipelineCluster" = None

    # MiteAlloc and initialize an RxPipelineCluster

    RWFUNCTION(RWSTRING("_MyEnumPipelineClustersCallBack"))

    # This is like PipelineCalcNumUniqueClusters() in p2define.c,
    # except it uses scopetraces to find all the unique clusterDefs
    # (so it should eliminate unused clusters).
    # NOTE: these seem to be alloc'd separately but since this
    # callback is called n times in a row by _EnumPipelineClusters
    # they end up in a contiguous array anyway. We cache the address of
    # the first pipelinecluster (the start of the array) in *array.

    pipelineCluster = (RxPipelineCluster *)
    StalacMiteAlloc(len(RxPipelineCluster))
    RWASSERT(None != pipelineCluster)
    # Cache the address of the first one we alloc
    # (they'll actually form a contiguous array)
    if None == *array:
        *array = pipelineCluster

    pipelineCluster.clusterRef = clusterdef
    pipelineCluster.creationAttributes = clusterdef.defaultAttributes
    # but this may well be modified when node config() methods are called;
    # otherwise we'd just pick up via pipelineCluster->clusterRef

    RWASSERT(len(RxPipelineCluster) % len(RwUInt32) == 0)
    # or we're hosed...

    RWRETURNVOID()

# 
RwUInt32: "static" = None
_ForAllNodesWriteClusterAllocations(RxPipeline *pipeline, RwScopeTrace *stHead)
    numPipelineRequiresClusters: "RwUInt32" = None
    numPipelineClusters: "RwUInt32" = None
    pipelineClusters: "RxPipelineCluster" = None
    node: "RxPipelineNode" = None
    RwUInt8 *titeBase, *miteBase
    slotsContinueAND: "RwUInt32" = None
    RwUInt32 i, j, k

    RWFUNCTION(RWSTRING("_ForAllNodesWriteClusterAllocations"))

    # NB/ all the following means that we can't delete or add individual.
    # nodes, so we throw all this stuff away at Lock() - stash a pointer
    # to pBlock in pipeline, for this and destruction of Unlock()ed
    # pipelines

    numPipelineRequiresClusters = _CountHeadNodeRqdsAndOpts(pipeline)
    numPipelineClusters = _EnumPipelineClusters( stHead, None, None)

    # Clear all unused memory (i.e between the stalacMite and
    # stalacTite pointers) to zero to start with. This initialises
    # the private data to zero...
    titeBase = StalacTiteAlloc(0)
    RWASSERT(None != titeBase)
    miteBase = StalacMiteAlloc(0)
    RWASSERT(None != miteBase)
    i = titeBase - miteBase
    RWASSERT(i >= 0)
    memset(miteBase, 0, i)

    pipeline.embeddedPacket = (RxPacket *)
    StalacMiteAlloc( len(RxPacket) + /* Minus one because the first element of the clusters * array is embedded in teh end of the RxPacket struct. */ (pipeline.packetNumClusterSlots - 1)*len(RxCluster))

    pipeline.embeddedPacket.numClusters =
    pipeline.packetNumClusterSlots
    pipeline.embeddedPacket.pipeline = pipeline
    pipeline.embeddedPacketState = rxPKST_PACKETLESS

    # Allocate RxPipelineClusters (they end up in a contiguous
    # array even though they're allocated separately - we'll
    # get the start of the array in pipelineClusters)
    pipelineClusters = None
    _EnumPipelineClusters(stHead, _MyEnumPipelineClustersCallBack, pipelineClusters)

    for i in range(0, pipeline.numNodes):
        node = &(pipeline.nodes[i])

        # Pointers to the appropriate pipelinecluster for each cluster
        if 0 < pipeline.packetNumClusterSlots:
            node.slotClusterRefs = StalacMiteAlloc( pipeline.packetNumClusterSlots*len(RxPipelineCluster *))
            RWASSERT(None != node.slotClusterRefs)

        # A bit-field per cluster for which outputs it continues through
        node.slotsContinue = StalacMiteAlloc( (1 + pipeline.packetNumClusterSlots)*len(RwUInt32))

        # Which clusterslot for each cluster of interest?
        if 0 < node.nodeDef.io.numClustersOfInterest:
            node.inputToClusterSlot = StalacMiteAlloc( node.nodeDef.io.numClustersOfInterest*len(RwUInt32))
            RWASSERT(None != node.inputToClusterSlot)

        # Allocate space for the private data of this node (if any is required)
        if node.nodeDef.pipelineNodePrivateDataSize != 0:
            # Everything else is 4-byte aligned, private data should be too
            j = (node.nodeDef.pipelineNodePrivateDataSize + 3) & ~3
            node.privateData = StalacMiteAlloc(j)
            RWASSERT(None != node.privateData)
            # #ifdef RWDEBUG
            if True:  # scoped block (python does not have those, so here is an if)
                magic: "RwUInt32" = None
                # Write "magic" value into first 32-bit aligned address above
                # private data space, so we can check for trampling
                magic = StalacMiteAlloc(len(RwUInt32))
                RWASSERT(None != magic)
                *magic = RXNODEPRIVATESPACEMAGIC
            # #endif /* RWDEBUG */

        # Run through all reqentrys - if have a slot allocation, update slotclusterids
        slotsContinueAND = ~0
        for j in range(0, _ReqNumEntries(node.topSortData.req)):
            pipelineCluster = None
            reqEntry: "RwReqEntry" = None

            reqEntry = _ReqGetEntry(node.topSortData.req, j)

            # Brute force search through pipelineclusters to
            # effect clusterDef-to-pipelineCluster mapping
            for k in range(0, numPipelineClusters):
                if pipelineClusters[k].clusterRef == reqEntry.clusterDef:
                    pipelineCluster = &(pipelineClusters[k])
                    break

            RWASSERT(pipelineCluster != None); /* bad. logic failure. cluster is used in pipeline,
            * but no pipelineCluster record has been created */

            node.slotClusterRefs[reqEntry.assignedslot] =
            pipelineCluster
            node.slotsContinue[1 + reqEntry.assignedslot] =
            reqEntry.outbf

            slotsContinueAND &= reqEntry.outbf

        # Used to optimise EMBEDDEDPACKETBETWEENNODESMACRO() - if it's '1'
        # for a given bit (output) then ALL clusters persist through it.
        node.slotsContinue[0] = slotsContinueAND

        for j in range(0, node.nodeDef.io.numClustersOfInterest):
            # clustersofinterest not present (i.e an optional cluster is missing
            # or something's wrong) need to be labelled absent with '-1'
            node.inputToClusterSlot[j] = (RwUInt32)-1
            for k in range(0, pipeline.packetNumClusterSlots):
                if (node.slotClusterRefs[k] != None) and (node.slotClusterRefs[k].clusterRef == node.nodeDef.io.clustersOfInterest[j].clusterDef):
                    node.inputToClusterSlot[j] = k
                    break

    # An array of requirements for the *pipeline
    if 0 < numPipelineRequiresClusters:
        pipeline.inputRequirements = (RxPipelineRequiresCluster *)
        StalacMiteAlloc(len(RxPipelineRequiresCluster)* numPipelineRequiresClusters)
        RWASSERT(None != pipeline.inputRequirements)
    _WriteHeadNodeRqdsAndOpts2PipelineRequirements(pipeline)

    RWRETURN(E_RX_DEP_SUCCESS)

#
# _rxChaseDependencies
RwUInt32
_rxChaseDependencies(RxPipeline * pipeline)
    sthead = None
    result: "RwUInt32" = None

    RWFUNCTION(RWSTRING("_rxChaseDependencies"))

    # 
    # 1
    # 
    result = _PropagateDependenciesAndKillDeadPaths(pipeline)

    if result != E_RX_DEP_SUCCESS:
        raise GotoError('Exit')  # python does not do goto. we are sorry.

    # Every node's 'req' now contains clusters directly required by that node &
    # clusters required for pass-thru to descendants. The complete cluster
    # assignment during node execution is made up of this PLUS clusters we may
    # create (VALID) that descendants require [LESS any clusters
    # that downward traversal reveals cannot be present !! NO !! now handled in
    # 1st pass, _PropDownElimPath()]

    # finally, must execute cluster assignment scheme:
    # when we included our own requirements or inherited pass-thrus, they
    # will have been required or optional
    # when we add our outputs VALID required by descendants, add these as DONTWANT (?)
    # assignment --- traverse down tree
    #
    # for all unassigned clusters in node, determine scope (traverse thru all
    # outputs & form list) - traversal stops at nodes that don't require
    # this cluster in input over scope list, form (by anding bit-field?)
    # table of possible cluster slots pick lowest 1 then down scope list,
    # flagging cluster slot as used & flagging cluster as assigned
    # continue thru clusters & down tree

    # (1) assign clusters as required

    # (2) create map (node's "clustersofinterest" to assigned clusters)

    # (3) create clusterdestroyondispatch info.

    # (4) downward prop.: eliminate from requirements those clusters that can't be present
    # (assume any reqd. cluster can be present at top) - caution! some nodes
    # have multiple inputs, so despite the elimination of a cluster from one path to
    # the node, it may arrive via another path

    # next pass: add to reqs as DONTWANT clusters VALID in our output specs. that outnode can use [REQ/OPT]

    # next pass(es): repeatedly run through tree extracting scope traces (pick first unassigned req. &
    # track until DONTWANT or simply not present), & assign these a cluster
    # --- so pick an unassigned cluster near top, and follow all occurrences of this through graph
    # some may be independent

    # helpful comment: pass the 1st has built up the requirements proper of each node (immediate & inherited);
    # also optional requirements have been eliminated from every stage at which they demonstrably cannot be met.
    # (it follows that if any node->req contains an OPT req, there is a possibility it will be occupied).
    # now we add to this structure clusters that will be generated by a node to service the requirements of the node
    # below

    # consider merging nodes. not sure reduction of reqentry->inputs is adequate

    # 
    # 2
    # 
    result =
    _ForAllNodeReqsAddOutputClustersAndBuildContinuityBitfields(pipeline)

    if result != E_RX_DEP_SUCCESS:
        raise GotoError('Exit')  # python does not do goto. we are sorry.

    REQSDUMP(pipeline)

    # 
    # 3
    # 
    result = _TraceClusterScopes(pipeline, sthead)

    if result != E_RX_DEP_SUCCESS:
        raise GotoError('Exit')  # python does not do goto. we are sorry.

    # 
    # 4
    # 
    result = _AssignClusterSlots(pipeline, sthead)

    if result != E_RX_DEP_SUCCESS:
        raise GotoError('Exit')  # python does not do goto. we are sorry.

    SCOPETRACESDUMP(sthead)

    # 
    # 5
    # 
    result = _ForAllNodesWriteClusterAllocations(pipeline, sthead)

    if result != E_RX_DEP_SUCCESS:
        raise GotoError('Exit')  # python does not do goto. we are sorry.

    ALLOCSDUMP(pipeline)

    Exit:
        pass  # TODO(snake): port the rest of this

    RWRETURN(result)

# #if (0)

RwBool: "static" = None
_nodecode(RxPipelineNodeInstance * self, const RxPipelineNodeParam *__RWUNUSED__ params)
    RWFUNCTION(RWSTRING("_nodecode"))

    # No packets, just execute all the nodes
    RxPacketDispatch(None, 0, self)

    RWRETURN(True)

void
_rxDepChaseExercise(void)

    clA = [ "A.csl" ]
    clB = [ "B.csl" ]
    clC = [ "C.csl" ]
    clD = [ "D.csl" ]
    clE = [ "E.csl" ]
    clF = [ "F.csl" ]
    static RxClusterRef N1clofinterest[] =
    { {(RxClusterDefinition *) & clA, rxCLALLOWABSENT},
static RxClusterValidityReq N1inputreqs[] =
static RxClusterValid N1outcl1[] =
static RxClusterValid N1outcl2[] =
static RxOutputSpec N1outputs[] =
{ {"N1OUT1", N1outcl1, rxCLVALID_NOCHANGE},
static RxNodeDefinition N1 =
{ "1.csl",
{_nodecode, None,
None, None,
None},
rxNODEDEFCONST, (RwInt32) 0
static RxClusterRef N2clofinterest[] =
{ {(RxClusterDefinition *) & clA, rxCLALLOWABSENT},
static RxClusterValidityReq N2inputreqs[] =
static RxClusterValid N2outcl1[] =
static RxClusterValid N2outcl2[] =
static RxOutputSpec N2outputs[] =
{ {"N2OUT1", N2outcl1, rxCLVALID_INVALID},
static RxNodeDefinition N2 =
{ "2.csl",
{_nodecode, None,
None, None,
None},
rxNODEDEFCONST, (RwInt32) 0
static RxClusterRef N3clofinterest[] =
{ {(RxClusterDefinition *) & clA, rxCLALLOWABSENT},
static RxClusterValidityReq N3inputreqs[] =
static RxClusterValid N3outcl1[] =
static RxOutputSpec N3outputs[] =
static RxNodeDefinition N3 =
{ "3.csl",
{_nodecode, None,
None, None,
None},
rxNODEDEFCONST, (RwInt32) 0
static RxClusterRef N4clofinterest[] =
{ {(RxClusterDefinition *) & clB, rxCLALLOWABSENT},
static RxClusterValidityReq N4inputreqs[] =
static RxNodeDefinition N4 =
{ "4.csl",
{_nodecode, None,
None, None,
None},
rxNODEDEFCONST, (RwInt32) 0
static RxClusterRef N5clofinterest[] =
{ {(RxClusterDefinition *) & clA, rxCLALLOWABSENT},
static RxClusterValidityReq N5inputreqs[] =
static RxClusterValid N5outcl1[] =
static RxOutputSpec N5outputs[] =
static RxNodeDefinition N5 =
{ "5.csl",
{_nodecode, None,
None, None,
None},
rxNODEDEFCONST, (RwInt32) 0
static RxClusterRef N6clofinterest[] =
{ {(RxClusterDefinition *) & clA, rxCLALLOWABSENT},
static RxClusterValidityReq N6inputreqs[] =
static RxClusterValid N6outcl1[] =
static RxOutputSpec N6outputs[] =
static RxNodeDefinition N6 =
{ "6.csl",
{_nodecode, None,
None, None,
None},
rxNODEDEFCONST, (RwInt32) 0
static RxClusterRef N7clofinterest[] =
{ {(RxClusterDefinition *) & clA, rxCLALLOWABSENT},
static RxClusterValidityReq N7inputreqs[] =
{ rxCLREQ_REQUIRED, rxCLREQ_DONTWANT, rxCLREQ_DONTWANT,
rxCLREQ_OPTIONAL
static RxClusterValid N7outcl1[] =
{ rxCLVALID_INVALID, rxCLVALID_VALID, rxCLVALID_VALID,
rxCLVALID_INVALID
static RxOutputSpec N7outputs[] =
static RxNodeDefinition N7 =
{ "7.csl",
{_nodecode, None,
None, None,
None},
rxNODEDEFCONST, (RwInt32) 0

def RWFUNCTION(_rxDepChaseExercise): ...

    pipeline: "RxPipeline" = None
    lckp: "RxLockedPipe" = None
    RxPipelineNode *frag1234, *frag5, *frag67

    pipeline = RxPipelineCreate()

    lckp = RxPipelineLock(pipeline)

    RxLockedPipeAddFragment(lckp, None, N1, N2, N3, N4, None)
    RxLockedPipeAddFragment(lckp, None, N5, None)
    RxLockedPipeAddFragment(lckp, None, N6, N7, None)

    # hmm... because of realloc()s:
    frag1234 = RxPipelineFindNodeByName(lckp, N1.name, None, None)
    frag5 = RxPipelineFindNodeByName(lckp, N5.name, None, None)
    frag67 = RxPipelineFindNodeByName(lckp, N6.name, None, None)

    RxLockedPipeAddPath(lckp, RxPipelineNodeFindOutputByIndex(frag1234 [0], 1), RxPipelineNodeFindInput(frag67[0])); /* wire 1#2 . 6 */
    RxLockedPipeAddPath(lckp, RxPipelineNodeFindOutputByIndex(frag67[1], 0), RxPipelineNodeFindInput(frag1234[3])); /* wire 7#1 . 4 */

    RxLockedPipeAddPath(lckp, RxPipelineNodeFindOutputByIndex(frag1234 [1], 1), RxPipelineNodeFindInput(frag5[0])); /* wire 2#2 . 5 */
    RxLockedPipeAddPath(lckp, RxPipelineNodeFindOutputByIndex(frag5[0], 0), RxPipelineNodeFindInput(frag1234[3])); /* wire 5#1 . 4 */

    RxLockedPipeUnlock(lckp)

    RxPipelineExecute(pipeline, None, True)

    _rxPipelineDestroy(pipeline)

def RWRETURNVOID(): ...

# #endif /* (0) */

# INDENT-ON
