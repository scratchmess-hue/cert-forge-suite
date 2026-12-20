"""Core5GForge (App 1) — Huawei HCIP-5G-Core (H35-651 V1.0) Verified Content Bundle.

Strictly grounded in 3GPP TS 23.501, TS 23.502, TS 23.503, TS 23.003, TS 24.501,
TS 29.244, TS 29.274, TS 29.281, TS 29.500, TS 29.502, TS 29.503, TS 29.507,
TS 29.509, TS 29.510, TS 29.512, TS 29.514, TS 29.518, TS 29.521, TS 29.531,
TS 29.573, TS 33.501, TS 38.413, RFC 6733, RFC 6749, RFC 7540/9113, RFC 7807,
RFC 9260, ETSI GS NFV-MAN 001, and Huawei CloudCore 5GC (UNC/UDG/UDM/UPCF/SPS)
MML commissioning & O&M guides.
"""

from __future__ import annotations

META: dict = {
    "app_id": "Core5GForge",
    "package_name": "com.certforge.hcip5gcore",
    "exam_code": "H35-651 V1.0",
    "exam_title": "Huawei HCIP-5G-Core",
    "duration_min": 90,
    "passing_score": 600,
    "max_score": 1000,
    "min_score": 0,
    "question_count_exam": 60,
}

DOMAINS: list[dict] = [
    {
        "id": "D1",
        "code": "D1",
        "name": "5G SA Core Deployment & Commissioning",
        "weight_pct": 60,
        "description": (
            "Huawei CloudCore UNC (AMF/SMF/NSSF/NRF), UDG (UPF), UDM/AUSF, UPCF (PCF), "
            "and SPS (SCP/SEPP/BSF/DRA) deployment architecture, hardware/cloud commissioning, "
            "local and interconnection MML data configuration, subscriber provisioning, and "
            "service acceptance verification."
        ),
    },
    {
        "id": "D2",
        "code": "D2",
        "name": "5G SA Core Advanced O&M & Troubleshooting",
        "weight_pct": 20,
        "description": (
            "Alarm handling, systematic fault isolation, N1 NAS / N2 NGAP / N4 PFCP / N11 / "
            "SBI HTTP/2 signaling trace diagnosis, cause-code correlation, and KPI optimization "
            "across registration, PDU session establishment, handover, and Vo5G flows."
        ),
    },
    {
        "id": "D3",
        "code": "D3",
        "name": "5G Core Evolution & Key Technologies",
        "weight_pct": 5,
        "description": (
            "End-to-end Network Slicing (S-NSSAI, SST/SD, NSI selection, NSSF), Multi-access "
            "Edge Computing (MEC, UL CL, IPv6 Multi-Homing Branching Point, LADN), and 5G Voice "
            "evolution (VoNR vs EPS Fallback with and without N26)."
        ),
    },
    {
        "id": "D4",
        "code": "D4",
        "name": "5G Core Basic Principles",
        "weight_pct": 5,
        "description": (
            "Service-Based Architecture (SBA), NSA (Option 3x) vs SA (Option 2) networking, "
            "5G Registration and PDU Session procedures, 5QI QoS flow architecture, and 4G/5G "
            "interworking over N26."
        ),
    },
    {
        "id": "D5",
        "code": "D5",
        "name": "5G SA Core Routine O&M",
        "weight_pct": 5,
        "description": (
            "Daily, weekly, and monthly routine health inspections, KPI counter audits, license "
            "and resource monitoring, backup/patch verification, and preventive maintenance on "
            "UNC, UDG, UDM, UPCF, and SPS."
        ),
    },
    {
        "id": "D6",
        "code": "D6",
        "name": "NFV Solution & O&M Basics",
        "weight_pct": 5,
        "description": (
            "ETSI NFV architecture, OpenStack VIM (Nova, Neutron, Cinder, Glance, Keystone), "
            "Kubernetes containers and cloud-native microservices, MANO (NFVO, VNFM, VIM), and "
            "NFVI compute/storage/network O&M fundamentals."
        ),
    },
]

LESSONS: list[dict] = [
    {
        "id": "L01",
        "domain_id": "D1",
        "order_index": 1,
        "title": "Huawei 5GC CloudCore Product Architecture (UNC, UDG, UDM, UPCF, SPS)",
        "subtitle": "Mapping 3GPP R15/R16 5GC NFs onto Huawei CloudCore converged cloud-native NEs",
        "est_minutes": 25,
        "diagram_type": "NRF_DISCOVERY",
        "markdown_body": """# Huawei 5GC CloudCore Product Architecture

Huawei deploys the 3GPP 5G Standalone (SA) Core using converged, cloud-native Network Elements (NEs) built on a microservice architecture (stateless processing front-ends decoupled from distributed in-memory UDSF/state backends).

## 1. Converged NE-to-3GPP NF Mapping

| Huawei NE | Integrated 3GPP 5GC NFs | Legacy 4G/2G/3G Convergence | Primary Interfaces |
| :--- | :--- | :--- | :--- |
| **CloudUNC** (Unified Network Controller) | AMF, SMF, NRF, NSSF (optional AUSF) | MME, SGSN, SGW-C, PGW-C | N1, N2 (SCTP/NGAP), N4 (UDP/PFCP), N11, N26 (GTPv2-C), SBI (HTTP/2) |
| **CloudUDG** (Unified Data Gateway) | UPF (I-UPF, PSA-UPF, UL CL / BP) | SGW-U, PGW-U, GGSN-U | N3 (GTP-U), N4 (PFCP), N6 (IP/DN), N9 (GTP-U) |
| **CloudUDM** (Unified Data Management) | UDM, AUSF, UDR, ARPF, SIDF | HSS, HLR, AuC, EIR | N8, N10, N12, N13, N35, N36, S6a/Cx/Sh |
| **CloudUPCF** (Unified Policy Control Function) | PCF, UDR (Policy) | PCRF | N7 (SM Policy), N15 (AM/UE Policy), N5 (AF), N36, Gx/Rx |
| **CloudSPS** (Signaling Proxy System) | SCP, SEPP, BSF, NRF (proxy) | DRA, STP | SBI HTTP/2 (Models C/D), N32-c/N32-f, Diameter S6a/Gx/Rx/Ro |

## 2. Internal Microservice & VNFC Design on CloudUNC / CloudUDG

Huawei CloudCore separates each NE into **Control/O&M units**, **Signaling/Protocol units**, **Business Logic units**, and **Distributed Database units**:
- **OMU / LCM**: O&M, MML execution, alarm reporting, KPI collection, and northbound integration with **MAE (MBB Automation Engine)** / **U2020**.
- **Load Balancer (LB / SLB)**: Terminates external SCTP (N2), UDP (N4/N3), TCP/HTTP2 (SBI), and distributes sessions horizontally across stateless worker pods.
- **Session/Mobility Workers**: Stateless containers processing NAS/NGAP/PFCP/HTTP2 transactions while storing UE/Session context in distributed Redis-like state stores (3GPP UDSF paradigm).
- **Forwarding Engine (UDG DPDK/VPP)**: High-throughput user-plane packet forwarding using SR-IOV / DPDK kernel bypass, enforcing PDR/FAR/QER/URR rules downloaded over N4.

## 3. Baseline Local Verification MML Commands

Before commissioning external links, verify NE health, software version, and license capacity:

```mml
/* Check NE software version, patch level, and active alarms */
LST VER:;
LST ALM:;
DSP SYS:;
DSP LICENSE:;
```

## 4. Key Architectural Principles Tested in H35-651
1. **CUPS (Control and User Plane Separation)**: UNC hosts SMF (CP) and UDG hosts UPF (UP), communicating strictly via **N4 (PFCP, UDP 8805)** per 3GPP TS 29.244.
2. **2G/3G/4G/5G Single Core Convergence**: UNC can co-locate AMF + MME and SMF + PGW-C/SGW-C on the same NE, enabling internal (combo-node) N26/S11 interworking without external signaling hops.
3. **Stateless Resilience**: If a single AMF or SMF microservice instance restarts, active sessions survive via the distributed state store (UDSF), preventing mass UE detach storms.
""",
        "exam_callout": "Exam Trap: H35-651 frequently tests which Huawei NE hosts which 3GPP NF. Remember: CloudSPS hosts SCP, SEPP, BSF, and DRA; CloudUNC hosts AMF, SMF, NSSF, and NRF; CloudUDG hosts UPF (never SMF); CloudUDM hosts UDM, AUSF, ARPF, and SIDF.",
        "checkpoint_q": "Which Huawei CloudCore NE integrates the 3GPP BSF (Binding Support Function), SCP, SEPP, and 4G DRA into a single signaling node?",
        "checkpoint_a": "CloudSPS (Signaling Proxy System) integrates SCP, SEPP, BSF, and DRA.",
    },
    {
        "id": "L02",
        "domain_id": "D1",
        "order_index": 2,
        "title": "UNC Initial Commissioning: Local Data, Logical IPs & Routing",
        "subtitle": "Configuring PLMN, GUAMI, TAC/TAI, logical service IP addresses, and static/dynamic routing on CloudUNC",
        "est_minutes": 30,
        "diagram_type": "NRF_DISCOVERY",
        "markdown_body": """# UNC Initial Commissioning: Local Data & Transport Layer

Commissioning Huawei CloudUNC follows a strict bottom-up dependency hierarchy: **Infrastructure/VNFC -> Logical IP & Routing -> Transport Protocols (SCTP/HTTP2/UDP) -> Local NF Profile & Area Data -> External NF Interconnections -> Slice/DNN/QoS Service Data**.

## 1. Logical IP Address & Routing Configuration

Every interface plane on UNC (N2 NG-C, N4 PFCP, SBI HTTP/2, N26 GTPv2-C, O&M) requires dedicated logical IP addresses bound to virtual interfaces/VPN instances (VRFs) for traffic isolation.

```mml
/* 1. Add logical IPv4 addresses for N2 (NG-C), N4 (PFCP), and SBI (HTTP/2) */
ADD IPADDR: IPNAME="AMF_N2_IP1", VPNNAME="VPN_N2", IPADDR="10.10.2.10", MASK="255.255.255.0", INTERFACE="N2";
ADD IPADDR: IPNAME="SMF_N4_IP1", VPNNAME="VPN_N4", IPADDR="10.10.4.10", MASK="255.255.255.0", INTERFACE="N4";
ADD IPADDR: IPNAME="UNC_SBI_IP1", VPNNAME="VPN_SBI", IPADDR="10.10.11.10", MASK="255.255.255.0", INTERFACE="SBI";

/* 2. Configure next-hop IP routes per VPN instance */
ADD IPRT: VPNNAME="VPN_N2", DSTIP="10.20.0.0", DSTMASK="255.255.0.0", NEXTHOP="10.10.2.1";
ADD IPRT: VPNNAME="VPN_N4", DSTIP="10.10.40.0", DSTMASK="255.255.255.0", NEXTHOP="10.10.4.1";
ADD IPRT: VPNNAME="VPN_SBI", DSTIP="10.10.100.0", DSTMASK="255.255.255.0", NEXTHOP="10.10.11.1";

/* 3. Audit configured IPs and routes */
LST IPADDR:;
LST IPRT:;
```

## 2. PLMN, GUAMI & Tracking Area Identity (TAI)

Per **3GPP TS 23.003**, a 5G AMF is globally identified by its **GUAMI**:
- `GUAMI = MCC (3 digits) + MNC (2 or 3 digits) + AMF Region ID (8 bits) + AMF Set ID (10 bits) + AMF Pointer (6 bits)`
- Total AMF ID length = **24 bits** (compared to 4G MMEGI 16 bits + MMEC 8 bits).
- A **TAI** in 5G NR consists of `PLMN ID + 24-bit TAC` (3 bytes, `0x000000`–`0xFFFFFF`), whereas 4G LTE uses a 16-bit TAC!

```mml
/* Configure local GUAMI and 5G Tracking Areas */
ADD GUAMI: MCC="460", MNC="00", AMFREGIONID=1, AMFSETID=10, AMFPTR=1;
ADD TAI: MCC="460", MNC="00", TAC="000101", TAIGRP="TAIGRP_SHANGHAI_01";
LST GUAMI:;
LST TAI:;
```

## 3. Order of Configuration Rules (Critical for H35-651)
1. You **cannot** bind an `SCTPHOST`, `N4PEER`, or `SBISRV` to an IP address before executing `ADD IPADDR`.
2. You **cannot** remove an `IPADDR` (`RMV IPADDR`) while any SCTP host, Diameter link, PFCP node, or SBI endpoint still references it—dependent links must be removed or deactivated first.
3. Always verify gateway reachability using `PING` inside the exact `VPNNAME` (VRF) before troubleshooting upper-layer NGAP/PFCP/HTTP2 failures.
""",
        "exam_callout": "3GPP TS 23.003 Bit-Length Favorite: 5G TAC is 24 bits (3 octets) whereas 4G LTE TAC is 16 bits (2 octets). AMF ID is 24 bits = 8-bit Region ID + 10-bit Set ID + 6-bit Pointer.",
        "checkpoint_q": "What are the exact bit lengths of AMF Region ID, AMF Set ID, and AMF Pointer inside a 5G GUAMI per 3GPP TS 23.003?",
        "checkpoint_a": "AMF Region ID = 8 bits, AMF Set ID = 10 bits, AMF Pointer = 6 bits (24 bits total).",
    },
    {
        "id": "L03",
        "domain_id": "D1",
        "order_index": 3,
        "title": "N2 NGAP Commissioning & gNodeB Interconnection on UNC",
        "subtitle": "SCTP multihoming, NG Setup handshake, PLMN/S-NSSAI alignment, and AMF overload protection",
        "est_minutes": 25,
        "diagram_type": "REGISTRATION",
        "markdown_body": """# N2 Interface Commissioning (AMF <-> gNodeB)

The **N2 interface** connects the NG-RAN (**gNodeB**) to the **AMF** using **NGAP** (3GPP TS 38.413) over **SCTP** (RFC 9260, well-known destination port **38412**, Payload Protocol Identifier **PPID = 60**).

## 1. Transport Layer: SCTP Host & Association Setup

Unlike S1-MME (port 36412, PPID 18), N2 mandates SCTP port **38412** and PPID **60**. Huawei UNC supports dynamic (server-mode) N2 SCTP listening so hundreds of gNodeBs can initiate associations without pre-defining every gNodeB IP, OR static peer definitions for high-security deployments.

```mml
/* Configure SCTP host listening on N2 port 38412 with primary + secondary IPs (multihoming) */
ADD SCTPHOST: HOSTNAME="AMF_N2_SCTP1", VPNNAME="VPN_N2", IP1="10.10.2.10", IP2="10.10.2.11", PORT=38412, PROTOCOL="NGAP";

/* Optional static gNodeB peer definition */
ADD SCTPPEER: PEERNAME="GNB_001", HOSTNAME="AMF_N2_SCTP1", PEERIP1="10.20.1.50", PEERPORT=38412;

/* Verify SCTP association and NGAP link operational status */
DSP SCTPLNK:;
DSP NGAP:;
```

## 2. NG Setup Procedure & Mandatory Parameter Alignment

Once the SCTP 4-way handshake (`INIT -> INIT-ACK -> COOKIE-ECHO -> COOKIE-ACK`) completes, the gNodeB sends **NG Setup Request** containing:
1. **Global RAN Node ID** (PLMN ID + gNB ID, 22–32 bits)
2. **Supported TA List** (each TAC paired with Broadcast PLMN List and **Slice Support List** of S-NSSAIs)
3. **Default Paging DRX** (`v32`, `v64`, `v128`, `v256`)

The AMF validates the request and responds with **NG Setup Response** containing:
- **AMF Name**, **Served GUAMI List**, **Relative AMF Capacity** (`0..255`, used by gNodeB for weighted load balancing across AMF Set members), and **PLMN Support List** (PLMN + Slice Support List).

## 3. Common N2 Commissioning Failures
- **SCTP stays in `DOWN` / `COOKIE-WAIT`**: Firewall blocking IP Protocol 132 (SCTP) or UDP-encapsulated port 38412, mismatched IP/subnet, or missing `ADD IPRT`.
- **NG Setup Failure (`Unknown PLMN` or `Mismatch of S-NSSAI`)**: No intersection between gNodeB's Supported TA/PLMN/S-NSSAI list and AMF's configured `ADD TAI` / `ADD PNFNS`.
- **Duplicate Global gNB ID**: Two gNodeBs configured with the same gNB ID cause the AMF to tear down or reject the colliding NGAP instance.
""",
        "exam_callout": "Never confuse S1AP and NGAP transport parameters: S1-MME uses SCTP port 36412 (PPID 18), while 5G N2 NGAP uses SCTP port 38412 (PPID 60). Relative AMF Capacity (0-255) controls gNodeB-side NNSF load distribution.",
        "checkpoint_q": "Which SCTP destination port and Payload Protocol Identifier (PPID) are standardized for the 5G N2 (NGAP) interface per 3GPP TS 38.412/38.413?",
        "checkpoint_a": "SCTP port 38412 and PPID 60.",
    },
    {
        "id": "L04",
        "domain_id": "D1",
        "order_index": 4,
        "title": "SBI HTTP/2, NRF Registration & Service Discovery Commissioning",
        "subtitle": "Nnrf_NFManagement, Nnrf_NFDiscovery, OAuth 2.0 tokens, and Direct vs SCP Indirect routing",
        "est_minutes": 30,
        "diagram_type": "NRF_DISCOVERY",
        "markdown_body": """# SBA & NRF Commissioning (3GPP TS 29.500 / TS 29.510)

In 5G SA Core, control-plane Network Functions communicate over the **Service-Based Interface (SBI)** using **HTTP/2 (RFC 9113)** over TCP (commonly port 80/8080 unencrypted lab or 443/8443 with TLS 1.2/1.3), carrying **JSON** payloads.

## 1. NRF Core Services (`TS 29.510`)

| NRF Service | HTTP Method & URI | Function |
| :--- | :--- | :--- |
| **Nnrf_NFManagement (Register)** | `PUT /nnrf-nfm/v1/nf-instances/{nfInstanceId}` | NF registers its `NFProfile` (NFType, FQDN/IP, S-NSSAIs, capacity, priority, services) |
| **Nnrf_NFManagement (Heartbeat)** | `PATCH /nnrf-nfm/v1/nf-instances/{nfInstanceId}` | Periodic keep-alive (`nfStatus: REGISTERED`); expiry triggers NRF to mark NF `SUSPENDED` |
| **Nnrf_NFManagement (Deregister)** | `DELETE /nnrf-nfm/v1/nf-instances/{nfInstanceId}` | Graceful removal of NF profile during maintenance/shutdown |
| **Nnrf_NFDiscovery** | `GET /nnrf-disc/v1/nf-instances?target-nf-type=...&requester-nf-type=...` | Consumer queries NRF for matching Producer `NFProfile` list (filtered by S-NSSAI, DNN, TAI, SUPI range) |
| **Nnrf_AccessToken** | `POST /oauth2/token` | OAuth 2.0 Client Credentials grant issuing signed JWT access tokens (`TS 33.501`) |

## 2. Huawei UNC / UDM / UPCF SBI & NRF MML Sequence

```mml
/* 1. Define local NF Profile (UUID, NF type, priority, capacity, heartbeat timer) */
ADD NFPROFILE: NFINSTID="11111111-2222-3333-4444-555555555501", NFTYPE="AMF", PRIORITY=10, CAPACITY=100, HEARTBEATTIMER=60;

/* 2. Configure local SBI service endpoint bound to SBI logical IP */
ADD SBISRV: SRVNAME="Namf_Communication", IPNAME="UNC_SBI_IP1", PORT=8443, SCHEME="HTTPS", VER="v1";

/* 3. Point NF to primary and standby NRF addresses */
ADD NRFCLIENT: CLIENTNAME="NRF_PRI", NRFIP="10.10.100.10", NRFPORT=8443, SCHEME="HTTPS", PRIORITY=1;
ADD NRFCLIENT: CLIENTNAME="NRF_SEC", NRFIP="10.10.100.11", NRFPORT=8443, SCHEME="HTTPS", PRIORITY=2;

/* 4. Verify registration status and active HTTP/2 connections */
DSP NRFREG:;
DSP HTTP2LNK:;
```

## 3. SBA Communication Models (3GPP TS 23.501 Annex E)
- **Model A (Direct without NRF Discovery)**: Static local configuration on Consumer; no NRF query.
- **Model B (Direct with NRF Discovery)**: Consumer queries NRF, receives Producer list, selects Producer directly.
- **Model C (Indirect without Delegated Discovery)**: Consumer queries NRF, selects Producer, sends HTTP/2 request through **SCP** (CloudSPS).
- **Model D (Indirect with Delegated Discovery)**: Consumer forwards request with discovery parameters (`3gpp-Sbi-Discovery-*` headers) directly to **SCP**; SCP performs NRF discovery, load balancing, and failover routing on the Consumer's behalf.
""",
        "exam_callout": "HTTP Method Trap: NF Registration in TS 29.510 uses HTTP PUT (idempotent with nfInstanceId in URI), NF Heartbeat/Profile Update uses HTTP PATCH (JSON Patch RFC 6902), NF Discovery uses HTTP GET, and NF Deregistration uses HTTP DELETE. Never pick POST for NFRegister!",
        "checkpoint_q": "Which HTTP method does an NF use to send a periodic heartbeat update to the NRF via Nnrf_NFManagement?",
        "checkpoint_a": "HTTP PATCH (to /nnrf-nfm/v1/nf-instances/{nfInstanceId}) carrying JSON Patch op:replace for nfStatus/load.",
    },
    {
        "id": "L05",
        "domain_id": "D1",
        "order_index": 5,
        "title": "SMF & UPF Commissioning: UPAREA, PNFDNN, PNFNS & N4 PFCP",
        "subtitle": "End-to-end SMF-UPF pairing, DNN/S-NSSAI binding, IP pool allocation, and PFCP association setup",
        "est_minutes": 35,
        "diagram_type": "N4_PFCP",
        "markdown_body": """# SMF (UNC) & UPF (UDG) Commissioning

User-plane connectivity depends on exact alignment between **SMF (on CloudUNC)** and **UPF (on CloudUDG)** across the **N4 (PFCP, UDP 8805)** interface, plus consistent **S-NSSAI**, **DNN**, **UP Area**, and **UE IP Pool** definitions.

## 1. Huawei UNC (SMF) Commissioning Sequence

On CloudUNC, SMF requires four core data objects before PDU Sessions can be established:
1. **Network Slice (`ADD PNFNS`)**: Defines supported S-NSSAI (`SST` + optional `SD`).
2. **User Plane Area (`ADD UPAREA`)**: Defines geographic/topological serving areas (TAIs/DNAIs) mapped to candidate UPFs so SMF selects the nearest UPF (including edge/MEC UPFs).
3. **DNN Configuration (`ADD PNFDNN`)**: Defines each Data Network Name (e.g., `internet`, `ims`, `mec.factory`), allowed PDU session types (`IPv4`, `IPv6`, `IPv4v6`, `Ethernet`), SSC mode (`SSC1/2/3`), default 5QI/ARP, and UE IP allocation method (SMF local pool vs UPF pool vs DHCP/RADIUS).
4. **N4 PFCP Peer (`ADD N4PEER` / `ADD PFCPNODE`)**: Configures the UPF Node ID (IPv4/IPv6/FQDN) and PFCP heartbeat interval over UDP 8805.

```mml
/* Step 1: Configure 5G Network Slice (S-NSSAI: SST=1 eMBB, SD=010203) */
ADD PNFNS: NSNAME="NS_EMBB_01", SST=1, SD="010203";

/* Step 2: Configure User Plane Service Area bound to TAC/TAI range */
ADD UPAREA: UPAREANAME="UPA_METRO_EAST", MCC="460", MNC="00", TAC="000101", UPFNAME="UPF_EAST_01";

/* Step 3: Configure DNN (internet) linked to IP pool and slice */
ADD PNFDNN: DNNNAME="internet", PDUTYPE="IPV4V6", SSCMODE="SSC1", IPALLOCMODE="SMF_POOL", POOLNAME="POOL_INET_V4", NSNAME="NS_EMBB_01";

/* Step 4: Configure N4 PFCP Association to UDG UPF */
ADD N4PEER: PEERNAME="UPF_EAST_01", LOCALIPNAME="SMF_N4_IP1", PEERIP="10.10.40.10", PEERPORT=8805, HBTIMER=10;

/* Step 5: Verify PFCP Association and SMF objects */
LST PNFNS:;
LST UPAREA:;
LST PNFDNN:;
DSP PFCPNODE:;
```

## 2. Huawei UDG (UPF) Commissioning Sequence

On CloudUDG, configure N3 (toward gNodeB, UDP 2152), N4 (toward SMF, UDP 8805), and N6 (toward external Data Network / Gi-LAN), plus UE IP pools (if UPF-allocated) and return routes for the UE subnet!

```mml
/* 1. Logical IPs on UDG for N3, N4, and N6 */
ADD IPADDR: IPNAME="UPF_N3_IP1", VPNNAME="VPN_N3", IPADDR="10.10.30.10", MASK="255.255.255.0", INTERFACE="N3";
ADD IPADDR: IPNAME="UPF_N4_IP1", VPNNAME="VPN_N4", IPADDR="10.10.40.10", MASK="255.255.255.0", INTERFACE="N4";
ADD IPADDR: IPNAME="UPF_N6_IP1", VPNNAME="VPN_N6", IPADDR="10.10.60.10", MASK="255.255.255.0", INTERFACE="N6";

/* 2. Configure SMF N4 Peer on UDG */
ADD PFCPPEER: PEERNAME="SMF_UNC_01", LOCALIPNAME="UPF_N4_IP1", PEERIP="10.10.4.10", PEERPORT=8805;

/* 3. Configure N6 default route and UE IP Pool */
ADD IPPOOL: POOLNAME="POOL_INET_V4", STARTIP="100.64.0.1", ENDIP="100.64.255.254", MASK="255.255.0.0", DNN="internet";
ADD IPRT: VPNNAME="VPN_N6", DSTIP="0.0.0.0", DSTMASK="0.0.0.0", NEXTHOP="10.10.60.1";

/* 4. Check PFCP association and GTP-U health */
DSP PFCPPEER:;
DSP GTPU:;
```

## 3. PFCP Rules Installed per PDU Session (`TS 29.244`)
- **PDR (Packet Detection Rule)**: Matches packets via PDI (Source Interface `ACCESS`/`CORE`, F-TEID, UE IP, QFI, SDF filter) and points to FAR/QER/URR/BAR IDs.
- **FAR (Forwarding Action Rule)**: Apply Action (`FORW`, `DROP`, `BUFF`, `NOCP` Notify CP, `DUPL`), Outer Header Creation (GTP-U encapsulation on DL), Outer Header Removal (on UL).
- **QER (QoS Enforcement Rule)**: Gate Status (`OPEN`/`CLOSED`), MBR (UL/DL), GBR (UL/DL), and **QFI** marking for GTP-U Extension Header.
- **URR (Usage Reporting Rule)**: Volume/time/event thresholds triggering PFCP Session Report to SMF for N40/CHF charging.
- **BAR (Buffering Action Rule)**: Instructs UPF how to buffer downlink packets when UE is in `CM-IDLE` and trigger Downlink Data Notification (`NOCP`).
""",
        "exam_callout": "Top Commissioning Pitfall: If PFCP Association is UP and PDU Session Establishment succeeds, but UE has zero internet ping/throughput, check: (1) N3 GTP-U route between gNB and UPF_N3_IP1, (2) N6 default route on UDG, and (3) return route on the N6 firewall/router pointing back to UPF_N6_IP1 for the UE IP pool subnet!",
        "checkpoint_q": "Which PFCP rule instructs the UPF to mark the QFI in the GTP-U header and enforce UL/DL MBR/GBR?",
        "checkpoint_a": "QER (QoS Enforcement Rule) per 3GPP TS 29.244.",
    },
    {
        "id": "L06",
        "domain_id": "D1",
        "order_index": 6,
        "title": "UDM/AUSF Commissioning & Subscriber Provisioning (ADD KI, SUCI, 5G Subscription)",
        "subtitle": "Milenage/TUAK K/OPc provisioning, SUCI Home Network Keys, and 5G AM/SM subscription templates",
        "est_minutes": 30,
        "diagram_type": "REGISTRATION",
        "markdown_body": """# CloudUDM / AUSF Commissioning & Subscriber Provisioning

CloudUDM integrates **UDM**, **AUSF**, **ARPF** (Authentication Credential Repository and Processing Function), **SIDF** (Subscription Identifier De-concealing Function), and **UDR**. Every 5G SA UE requires two layers of subscriber data before it can register: **Authentication Credentials (`ADD KI`)** and **5G Service Subscription Data (AM + SM + Slice/DNN profiles)**.

## 1. SUCI De-Concealment Keys (SIDF, 3GPP TS 33.501)

Unlike 4G LTE (which transmits plaintext IMSI during Initial Attach), 5G SA conceals the MSIN portion of the **SUPI** into a **SUCI** using the Home Network Public Key stored on the USIM. The UDM's **SIDF** holds the matching **Home Network Private Key** identified by `Home Network Public Key ID` (`0..255`):
- **Null Scheme (`0`)**: No encryption (used for emergency/unauthenticated or test SIMs only).
- **Profile A (`1`)**: ECIES with **Curve25519** (X25519) + AES-128-CTR + HMAC-SHA-256.
- **Profile B (`2`)**: ECIES with **secp256r1 (NIST P-256)** + AES-128-CTR + HMAC-SHA-256.

```mml
/* Configure Home Network Private Key for SUCI Profile A (Curve25519) */
ADD HNKEY: KEYID=1, SCHEME="PROFILE_A", PRIVKEY="<64-hex-char-private-key>";
LST HNKEY:;
```

## 2. Provisioning Authentication Credentials (`ADD KI`)

Every USIM shares a 128-bit (or 256-bit) long-term secret key **K (Ki)** and operator constant **OP / OPc** with the ARPF/AuC using the **Milenage** (AES-based) or **TUAK** (Keccak-based) algorithm.

```mml
/* Add Subscriber Authentication Key (Ki) with Milenage and OPc */
ADD KI: IMSI="460001234567890", KIVALUE="00112233445566778899AABBCCDDEEFF", KTYPE="MILENAGE", OPCTYPE="OPC", OPCVALUE="A1B2C3D4E5F60718293A4B5C6D7E8F90", SQN="000000000000";

/* Query or modify subscriber Ki parameters */
LST KI: IMSI="460001234567890";
MOD KI: IMSI="460001234567890", SQN="000000000020";
```

## 3. Provisioning 5G Access/Mobility & Session Management Subscription

After `ADD KI`, provision the subscriber's **SUPI (IMSI)**, **GPSI (MSISDN)**, subscribed **S-NSSAIs** (marking at least one as `DEFAULT=YES`), **Subscribed UE-AMBR**, and per-slice **DNN** profiles (`default 5QI`, `ARP`, `Session-AMBR`):

```mml
/* 1. Create base 5G subscriber record */
ADD 5GSUB: SUPI="imsi-460001234567890", GPSI="msisdn-8613900000001", UEAMBRUL=500000, UEAMBRDL=1000000;

/* 2. Bind subscribed S-NSSAI and DNNs (internet + ims) */
ADD SMDATA: SUPI="imsi-460001234567890", SST=1, SD="010203", DEFAULTSLICE="YES", DNN="internet", DEFAULTDNN="YES", DEF5QI=9, ARP=8, SESSAMBRUL=500000, SESSAMBRDL=1000000;
ADD SMDATA: SUPI="imsi-460001234567890", SST=1, SD="010203", DEFAULTSLICE="NO", DNN="ims", DEFAULTDNN="NO", DEF5QI=5, ARP=1, SESSAMBRUL=50000, SESSAMBRDL=50000;

/* 3. Audit subscription data */
LST SMDATA: SUPI="imsi-460001234567890";
```

## 4. Critical Commissioning Trap
- If `K` or `OPc` mismatches between USIM and `ADD KI`, UE responds with **5GMM Authentication Failure Cause #20 (`MAC failure`)**.
- If `SQN` on ARPF falls behind the USIM's sequence window, UE responds with **5GMM Cause #21 (`Synch failure`)** carrying `AUTS` so ARPF resynchronizes SQN automatically!
""",
        "exam_callout": "Distinguish 5GMM Cause #20 vs #21: Cause #20 (MAC failure) = wrong K/Ki or OP/OPc provisioned via ADD KI; Cause #21 (Synch failure) = SQN out of range (recoverable via AUTS resync). Wrong HNKEY ID causes SIDF de-concealment failure before authentication even starts!",
        "checkpoint_q": "What 5GMM Authentication Failure cause code does the UE return if the Ki or OPc provisioned with ADD KI does not match the USIM?",
        "checkpoint_a": "5GMM Cause #20 (MAC failure).",
    },
    {
        "id": "L07",
        "domain_id": "D1",
        "order_index": 7,
        "title": "UPCF (PCF) & SPS (SCP/BSF/DRA) Commissioning: Diameter & SBI",
        "subtitle": "Configuring Diameter peers/linksets/links (DMPEER, DMLKS, DMLNK), PCC rules, and SCP/BSF routing",
        "est_minutes": 30,
        "diagram_type": "PDU_SESSION",
        "markdown_body": """# UPCF (PCF) & SPS (SCP/SEPP/BSF/DRA) Commissioning

Huawei **CloudUPCF** enforces 5G policies (`N7` SM Policy, `N15` AM/UE Policy, `N5` AF Policy) and 4G/IMS Diameter policies (`Gx`/`Rx`). Huawei **CloudSPS** provides **SCP** (SBI indirect HTTP/2 routing), **SEPP** (N32 roaming security), **BSF** (binding UE IP + DNN + S-NSSAI to the serving PCF instance so AF/P-CSCF finds the right PCF for VoNR/QoS), and **DRA** (Diameter Routing Agent).

## 1. Diameter Transport Commissioning Hierarchy (`DMPEER -> DMLKS -> DMLNK -> DMRT`)

Whether on UPCF, SPS (DRA), or UNC (S6a/Gx/Gy interworking), Huawei Diameter commissioning obeys a strict **4-step hierarchy**:
1. **`ADD DMPEER`**: Defines remote Diameter Peer (`HostName` FQDN, `Realm`, product/role).
2. **`ADD DMLKS`**: Defines a **Diameter Link Set** grouping one or more links toward a peer/realm for redundancy and load sharing.
3. **`ADD DMLNK`**: Defines individual TCP or SCTP **Diameter Links** (RFC 6733 port **3868**) binding local IP, remote IP, and link set.
4. **`ADD DMRT`**: Defines **Diameter Routes** mapping Destination Realm / Application ID (e.g., `16777238` Gx, `16777236` Rx, `16777251` S6a) to a Link Set.

```mml
/* Step 1: Add remote Diameter Peer (e.g., P-CSCF or OCS/DRA) */
ADD DMPEER: PEERNAME="DRA_CORE_01", HOSTNAME="dra01.epc.mnc000.mcc460.3gppnetwork.org", REALM="epc.mnc000.mcc460.3gppnetwork.org";

/* Step 2: Create Diameter Link Set referencing the peer */
ADD DMLKS: LKSNAME="LKS_DRA_01", PEERNAME="DRA_CORE_01", WORKMODE="LOADSHARE";

/* Step 3: Create redundant Diameter Links (SCTP port 3868) */
ADD DMLNK: LNKNAME="LNK_DRA_01A", LKSNAME="LKS_DRA_01", PROTOCOL="SCTP", LOCALIP="10.10.50.10", LOCALPORT=3868, PEERIP="10.10.51.10", PEERPORT=3868, ROLE="CLIENT";
ADD DMLNK: LNKNAME="LNK_DRA_01B", LKSNAME="LKS_DRA_01", PROTOCOL="SCTP", LOCALIP="10.10.50.11", LOCALPORT=3868, PEERIP="10.10.51.11", PEERPORT=3868, ROLE="CLIENT";

/* Step 4: Add Diameter Route for Rx (App-ID 16777236) */
ADD DMRT: RTNAME="RT_RX_IMS", DSTREALM="ims.mnc000.mcc460.3gppnetwork.org", APPID=16777236, LKSNAME="LKS_DRA_01", PRIORITY=1;

/* Step 5: Verify link negotiation (CER/CEA & DWR/DWA) */
LST DMPEER:;
LST DMLKS:;
DSP DMLNK:;
```

## 2. UPCF PCC Rules & BSF Binding for VoNR / Dedicated QoS Flows

During PDU Session Establishment for DNN `ims`:
1. SMF queries NRF/SCP to select a PCF and invokes `Npcf_SMPolicyControl_Create` (`N7`).
2. PCF registers the binding `(UE IP, DNN="ims", S-NSSAI, SUPI) -> PCF Instance ID` in **BSF** (`Nbsf_Management_Register`).
3. When a VoNR call starts, P-CSCF (AF) sends `Npcf_PolicyAuthorization_Create` (`N5`) or Diameter `Rx AAR` via BSF/SPS.
4. BSF resolves the exact PCF serving that UE IP, allowing PCF to push a **5QI=1 (GBR conversational voice)** PCC rule over `N7` to SMF -> N4 QER to UPF -> N2 QoS Flow Setup to gNodeB!

```mml
/* Configure a dynamic VoNR 5QI=1 PCC Rule on CloudUPCF */
ADD PCCRULE: RULENAME="PCC_VONR_VOICE", QOS5QI=1, ARP=2, GBRUL=64, GBRDL=64, MBRUL=128, MBRDL=128, PRECEDENCE=10;
LST PCCRULE:;
```
""",
        "exam_callout": "Mandatory Deletion Reverse Order: Creation is IPADDR -> DMPEER -> DMLKS -> DMLNK -> DMRT. Deletion MUST run in exact reverse order: RMV DMRT -> RMV DMLNK -> RMV DMLKS -> RMV DMPEER -> RMV IPADDR! Skipping reverse order fails with object-in-use errors.",
        "checkpoint_q": "Why is the BSF (Binding Support Function on CloudSPS) essential in a multi-PCF 5G SA network for VoNR calls?",
        "checkpoint_a": "BSF stores the mapping of (UE IP, DNN, S-NSSAI) to the specific PCF instance handling the PDU session so that the AF/P-CSCF can discover and route N5/Rx voice policy requests to the exact PCF.",
    },
    {
        "id": "L08",
        "domain_id": "D1",
        "order_index": 8,
        "title": "5G SA End-to-End Acceptance Testing & Service Verification",
        "subtitle": "ATP checklist across Registration, PDU Session, Data Throughput, Mobility, Vo5G, and Redundancy Failover",
        "est_minutes": 20,
        "diagram_type": "PDU_SESSION",
        "markdown_body": """# 5G SA Commissioning Acceptance Testing (ATP)

Before commercial cutover, Huawei 5GC deployments undergo structured **Acceptance Test Procedures (ATP)** validating control-plane signaling, user-plane forwarding, charging, voice, and HA failover.

## 1. Six Mandatory ATP Verification Stages

1. **Interface & Registration Readiness**:
   - `DSP NGAP:;` shows all gNodeBs `NORMAL`.
   - `DSP NRFREG:;` shows AMF, SMF, UDM, AUSF, PCF, NSSF all `REGISTERED`.
   - `DSP PFCPNODE:;` shows all N4 associations `NORMAL` with active Heartbeat exchange.
   - `DSP DMLNK:;` shows `ACTIVE/OPEN` (CER/CEA + DWR/DWA succeeded).
2. **Initial Registration & 5G-AKA Verification**:
   - Test UE powers on -> SUCI transmitted -> SIDF de-conceals -> 5G-AKA completes -> Security Mode Complete -> Registration Accept with valid 5G-GUTI and Allowed NSSAI.
   - Verify via `DSP USRNUM:;` on UNC.
3. **PDU Session Establishment & User-Plane Validation**:
   - Default PDU session to `internet` (`5QI=9`) receives IP from SMF/UPF pool; verify bidirectional ping, DNS resolution, HTTP download, and expected peak throughput (DL/UL).
   - Verify active sessions via `DSP SESSION:;` on UNC and UDG.
4. **Mobility & Handover Verification**:
   - Intra-AMF Xn handover (gNB1 -> gNB2) with Path Switch Request/Ack on N2 and zero packet loss.
   - Inter-gNB N2 handover (when Xn is unavailable) and N26 5GS <-> EPS handover (idle + connected mode).
5. **Voice & Policy/Charging Verification**:
   - IMS PDU session (`DNN=ims`, `5QI=5`), SIP registration, and VoNR call (`5QI=1` dedicated QoS flow) OR EPS Fallback redirection/handover to VoLTE.
   - Confirm N40/CHF CDR generation (`Nchf_ConvergedCharging`) and online quota enforcement.
6. **Reliability & Failover Testing**:
   - Active/standby pod switchover, NRF primary/secondary failover, and N4 PFCP heartbeat timeout detection.
""",
        "exam_callout": "ATP Sequence Rule: Always verify interface links (NGAP/PFCP/HTTP2/Diameter) and NRF registration FIRST, then Initial Registration (5G-AKA), then PDU Session + User-Plane ping/throughput, then Mobility/Voice/Charging, and finally HA failover.",
        "checkpoint_q": "Which Huawei MML commands verify active registered UE count on UNC and active user-plane sessions on UDG during ATP?",
        "checkpoint_a": "DSP USRNUM:; on UNC and DSP SESSION:; on UDG (and UNC).",
    },
    {
        "id": "L09",
        "domain_id": "D2",
        "order_index": 9,
        "title": "Alarm Handling & Systematic 5GC Fault Locating Methodology",
        "subtitle": "Huawei MAE/MML alarm severity levels, fault isolation workflow, and root-cause triage",
        "est_minutes": 25,
        "diagram_type": "N4_PFCP",
        "markdown_body": """# 5G SA Core Alarm Handling & Fault Isolation

Effective Huawei 5GC troubleshooting relies on disciplined triage rather than random parameter changes.

## 1. Huawei Alarm Severity & Inspection Commands

| Severity | Meaning | Immediate Action |
| :--- | :--- | :--- |
| **Critical** | Total NE/service outage or major link/node loss (e.g., all N4 PFCP links down, license expired, DB cluster split) | Escalate immediately; isolate root cause; restore service before deep RCA |
| **Major** | Degraded redundancy or significant KPI drop (e.g., single SCTP path down, CPU > 85%, partial UPF pool exhaustion) | Investigate within SLA; prevent cascading failure |
| **Minor** | Localized non-service-affecting anomaly (e.g., single NTP peer unreachable, standby port link flap) | Schedule remediation during maintenance window |
| **Warning** | Preventive threshold crossing (e.g., disk usage 75%, license capacity 80%) | Plan capacity expansion or cleanup |

```mml
/* Inspect active alarms, historical alarm logs, and system health */
LST ALM:;
LST ALMLOG: STARTTIME="2026-12-19 00:00:00", ENDTIME="2026-12-19 23:59:59";
DSP CPU:;
DSP MEM:;
DSP SYS:;
```

## 2. Five-Step Fault Locating Methodology
1. **Define Scope & Impact**: Single UE (subscription/SIM/handset), single gNB/TAC (N2/TAI/N3 route), single DNN/Slice (PNFDNN/PNFNS/UPF/N6), or whole NE (NRF/UDM/NFVI/License).
2. **Check Alarms & Recent Changes**: Correlate timestamps in `LST ALM:;` and operation logs (`LST OPTLOG:;`). Over 60% of sudden 5GC faults follow recent MML/routing/firewall changes.
3. **Separate Control Plane vs User Plane vs Infrastructure**:
   - Can UE register? If NO -> check N2, AMF, NRF, AUSF/UDM, SIDF, `ADD KI`.
   - Can UE establish PDU Session? If NO -> check AMF->SMF N11, SMF->UDM N10, SMF->PCF N7, SMF->UPF N4 PFCP, IP pool, `PNFDNN`/`UPAREA`.
   - PDU Session UP, no data? -> check N3 GTP-U, N6 routing/NAT/firewall, QER gate status, MTU/fragmentation.
4. **Capture Targeted Signaling Trace**: Start a subscriber trace (`ADD USRTRACE` by SUPI/IMSI or GPSI) or interface trace (`ADD IFTRACE` on N2/N4/SBI) on UNC/UDG/MAE.
5. **Analyze Exact Cause Codes & Verify Fix**: Never guess—inspect NAS 5GMM/5GSM cause, NGAP cause, PFCP cause, and HTTP/2 status + `ProblemDetails.cause`!
""",
        "exam_callout": "Scope Isolation Shortcut: If ONLY one UE fails Registration, suspect UDM subscription/Ki/SIM/handset. If ALL UEs under one gNB fail, suspect N2 SCTP/TAC/S-NSSAI mismatch or N3 route. If ALL UEs fail across all gNBs for one DNN, suspect SMF PNFDNN, IP pool exhaustion, N4 PFCP, or N6 firewall.",
        "checkpoint_q": "Why should you always check LST OPTLOG and LST ALM before modifying any configuration during a 5GC outage?",
        "checkpoint_a": "To identify recent configuration changes or underlying infrastructure/link alarms (root alarms) rather than chasing secondary symptom alarms.",
    },
    {
        "id": "L10",
        "domain_id": "D2",
        "order_index": 10,
        "title": "N1/N2/N11/SBI Signaling Trace Diagnosis (Registration & Authentication Faults)",
        "subtitle": "Correlating NAS 5GMM causes, HTTP/2 status codes, ProblemDetails, and 5G-AKA failures",
        "est_minutes": 35,
        "diagram_type": "REGISTRATION",
        "markdown_body": """# Registration & SBI Signaling Trace Diagnosis

## 1. End-to-End Initial Registration Call Flow (3GPP TS 23.502 §4.2.2.2.2)
1. **UE -> gNB -> AMF (N2 Initial UE Message)**: Contains `Registration Request` (SUCI, Requested NSSAI, 5GMM Capability).
2. **AMF -> NRF (`Nnrf_NFDiscovery`)**: Discovers AUSF and UDM for the UE's SUPI/SUCI routing indicator.
3. **AMF -> AUSF (`Nausf_UEAuthentication_Authenticate`) -> UDM (`Nudm_UEAuthentication_Get`)**:
   - UDM SIDF de-conceals SUCI -> SUPI.
   - UDM ARPF computes **5G HE AV** (`RAND`, `AUTN`, `XRES*`, `K_AUSF`).
   - AUSF hashes `XRES*` into `HXRES*`, derives `K_SEAF`, stores `XRES*`, and sends `RAND, AUTN, HXRES*` to AMF.
4. **AMF <-> UE (NAS Authentication Request / Response)**: UE verifies `AUTN` (MAC + SQN), computes `RES*`, returns `RES*`.
5. **AMF compares `HRES* == HXRES*`** (serving-network check), then forwards `RES*` to AUSF (`PUT .../5g-aka-confirm`). AUSF compares `RES* == XRES*` and returns `SUPI + K_SEAF`.
6. **NAS Security Mode Command / Complete** (integrity + optional ciphering using `K_NASint`/`K_NASenc`).
7. **AMF -> UDM (`Nudm_UECM_Registration` + `Nudm_SDM_Get`)**: Registers serving AMF and fetches AM/SM/Slice subscription data.
8. **AMF -> PCF (`Npcf_AMPolicyControl_Create`)**: Fetches AM policies (RFSP, Service Area Restrictions).
9. **AMF -> gNB (`N2 Initial Context Setup Request`) -> UE (`Registration Accept`)**: Delivers `5G-GUTI`, `Allowed NSSAI`, `TAI List`, `T3512`.

## 2. Diagnostic Cause-Code Correlation Table

| Observed Failure / Cause | Interface | Root Cause | Remediation |
| :--- | :--- | :--- | :--- |
| **5GMM #20 (MAC failure)** | N1 NAS | `Ki` or `OPc` mismatch between USIM and UDM `ADD KI` | Verify & update `MOD KI` on UDM |
| **5GMM #21 (Synch failure)** | N1 NAS | USIM SQN ahead of UDM ARPF SQN | Check AUTS resync path to UDM; verify Milenage AMF/SQN config |
| **HTTP 404 `USER_NOT_FOUND`** | N12/N13/N8 SBI | SUPI not provisioned on UDM or wrong UDM routing indicator | Provision subscriber (`ADD KI` + `ADD 5GSUB`) or fix NRF SUPI range |
| **HTTP 401 `UNAUTHORIZED` / 403** | Any SBI | Expired/invalid OAuth 2.0 JWT token or untrusted TLS cert | Sync NTP clocks across NFs; verify NRF OAuth2 certs & scopes |
| **HTTP 503 `SERVICE_UNAVAILABLE`** | SBI | Producer NF overloaded, `SUSPENDED` in NRF, or HTTP/2 link down | Check `DSP NRFREG`, `DSP HTTP2LNK`, `DSP CPU`, SCP routes |
| **5GMM #11 (PLMN not allowed)** | N1 NAS | Roaming agreement/PLMN disabled or missing in UDM/AMF | Add PLMN to allowed roaming list / `ADD TAI` |
| **5GMM #12 (TA not allowed)** | N1 NAS | UE's TAC not configured on AMF or barred in UDM Service Area Restriction | Execute `ADD TAI` on UNC or update UDM AM restriction |
| **5GMM #62 (No network slices available)** | N1 NAS | Requested S-NSSAI not in UDM subscribed list, NSSF, or AMF `PNFNS` | Align S-NSSAI across gNB, AMF (`ADD PNFNS`), NSSF, and UDM (`ADD SMDATA`) |
""",
        "exam_callout": "5G-AKA Dual Verification Rule: AMF verifies HRES* against HXRES* locally, and AUSF verifies RES* against XRES* in the home network (unlike 4G EPS-AKA where MME alone verified RES==XRES). This gives the home network explicit confirmation of UE presence in the serving network!",
        "checkpoint_q": "In a 5G-AKA signaling trace, what does an HTTP 404 with ProblemDetails cause USER_NOT_FOUND from UDM/AUSF indicate?",
        "checkpoint_a": "The subscriber's SUPI (de-concealed from SUCI) is not provisioned in UDM/UDR or the NRF routed the query to the wrong UDM instance/SUPI range.",
    },
    {
        "id": "L11",
        "domain_id": "D2",
        "order_index": 11,
        "title": "N4 PFCP, PDU Session & KPI Optimization Troubleshooting",
        "subtitle": "Diagnosing 5GSM causes, PFCP failures, N3/N6 data stalls, and optimizing 5GC KPIs",
        "est_minutes": 30,
        "diagram_type": "PDU_SESSION",
        "markdown_body": """# PDU Session, N4 PFCP & KPI Troubleshooting

## 1. PDU Session Establishment Failure Pinpointing

When a UE sends `PDU Session Establishment Request` (piggybacked in `UL NAS Transport` over N1/N2):
1. **AMF selects SMF** via NRF/NSSF using `(S-NSSAI, DNN, TAI)` -> sends `Nsmf_PDUSession_CreateSMContext` (N11).
   - *Failure here*: HTTP 404/503 from NRF or SMF -> UE gets **5GSM #27 (Missing or unknown DNN)** or **#67 (Insufficient resources for specific slice and DNN)**.
2. **SMF fetches SM Subscription** from UDM (`Nudm_SDM_Get`, N10) and **SM Policy** from PCF (`Npcf_SMPolicyControl_Create`, N7).
   - *Failure here*: DNN not subscribed in UDM -> **5GSM #27** or **#29 (User authentication/authorization failed)**; PCF unreachable -> check fallback local policy on SMF.
3. **SMF selects UPF** based on `UPAREA` (TAI/DNAI), S-NSSAI, and DNN -> sends **PFCP Session Establishment Request** (N4, UDP 8805).
   - *PFCP Cause 77 (`No established PFCP Association`)*: N4 association dropped or never established (`DSP PFCPNODE`).
   - *PFCP Cause 73 (`No resources available`)*: UPF session capacity or IP pool exhausted -> UE gets **5GSM #26 (Insufficient resources)**.
   - *PFCP Cause 66 (`Mandatory IE missing`)* or *70 (`Mandatory IE incorrect`)*: Protocol version or IE mismatch between SMF and UPF.
4. **SMF -> AMF (`Namf_Communication_N1N2MessageTransfer`) -> gNB (`N2 PDU Session Resource Setup Request`)**:
   - Carries UPF's N3 GTP-U TEID/IP, QoS Profile (5QI, ARP), and NAS `PDU Session Establishment Accept`.
   - *Failure here*: gNB replies `PDU Session Resource Setup Unsuccessful Transfer` (e.g., NGAP Cause `Unknown PDU Session ID`, `Multiple PDU Session ID Instances`, or radio resource shortage).
5. **SMF -> UPF (`PFCP Session Modification Request`)**: Installs gNB's DL N3 GTP-U TEID into the Downlink FAR.
   - *Failure here*: Uplink works, **Downlink completely dead** because UPF lacks gNB DL TEID!

## 2. User-Plane Throughput & Data-Stall Troubleshooting
- **MTU / Fragmentation**: N3 GTP-U adds 36 bytes overhead (20B IPv4 + 8B UDP + 8B GTP-U, or +4–12B with PDU Session Container extension header for QFI). If transport underlay MTU is 1500 without jumbo frames (recommended ≥ 1600B), MSS clamping on UPF/SMF (`1360–1400B`) prevents TCP blackholing.
- **Session-AMBR / UE-AMBR Bottleneck**: Low DL speed despite strong 5G NR radio signal is frequently caused by a low `SESSAMBRDL` provisioned on UDM (`LST SMDATA`) or an active PCF rate-limit PCC rule!
- **KPI Optimization Targets (Typical Operator SLAs)**:
  - Registration Success Rate ≥ 99.0%
  - PDU Session Establishment Success Rate ≥ 99.0%
  - N2/Xn Handover Success Rate ≥ 98.5%
  - Paging Success Rate ≥ 95.0% (tune paging retransmission policy: 1st attempt last-known gNB/TA -> 2nd TA List -> 3rd AMF-wide).
""",
        "exam_callout": "Classic H35-651 Fault Scenario: UE registers and establishes a PDU Session successfully, UPF sees Uplink packets leaving N6, N6 replies arrive at UPF, but UE receives ZERO Downlink packets. Root cause: PFCP Session Modification (step 2 of N4) failed to update the Downlink FAR with gNodeB's DL TEID, OR N3 downlink route from UPF to gNodeB is missing!",
        "checkpoint_q": "What does PFCP Cause value 77 returned by UDG (UPF) to UNC (SMF) signify per 3GPP TS 29.244?",
        "checkpoint_a": "Cause 77 = 'No established PFCP Association' (the SMF sent a PFCP Session request before completing PFCP Association Setup or after heartbeat timeout tore down the association).",
    },
    {
        "id": "L12",
        "domain_id": "D3",
        "order_index": 12,
        "title": "5G Key Technologies: Network Slicing, MEC & Vo5G / EPS Fallback",
        "subtitle": "S-NSSAI/NSSF selection, UL CL & IPv6 Multi-Homing local breakout, and VoNR vs EPS Fallback flows",
        "est_minutes": 30,
        "diagram_type": "EPS_FALLBACK",
        "markdown_body": """# 5G Core Evolution & Key Technologies

## 1. End-to-End Network Slicing (3GPP TS 23.501 §5.15)
- **S-NSSAI** uniquely identifies a network slice:
  - **SST (Slice/Service Type, 8 bits, mandatory)**: `1` = eMBB, `2` = URLLC, `3` = MIoT, `4` = V2X, `5` = HMTC, `6` = HDLLC.
  - **SD (Slice Differentiator, 24 bits / 6 hex digits, optional)**: Differentiates multiple slices sharing the same SST (e.g., `SST=1, SD=000001` for consumer eMBB vs `SST=1, SD=000002` for enterprise VIP eMBB).
- **NSSAI Lifecycle**:
  - **Configured NSSAI** (stored in UE) -> **Requested NSSAI** (sent in Registration Request) -> compared with **Subscribed S-NSSAIs** (from UDM) + TA availability -> AMF/NSSF returns **Allowed NSSAI** (max **8** S-NSSAIs simultaneously per UE!).
- **NSSF (`Nnssf_NSSelection`)**: Invoked when the initial AMF cannot serve all requested slices; returns Candidate AMF Set, Target NRF URI, and Allowed/Rejected NSSAI.

## 2. Multi-Access Edge Computing (MEC) Local Breakout
To achieve ultra-low latency (<10 ms) and keep enterprise traffic on-premise, SMF inserts an **Edge UPF** using two 3GPP mechanisms:
1. **UL CL (Uplink Classifier)** — for **IPv4, IPv6, or IPv4v6** PDU sessions:
   - SMF inserts an **I-UPF (UL CL)** on the N3/N9 path and downloads traffic-detection filters (`PDRs`).
   - Matching local enterprise/MEC traffic breaks out directly to **Local PSA-UPF (N6 local)**; non-matching internet traffic continues over N9 to **Central PSA-UPF**. Transparent to the UE!
2. **IPv6 Multi-Homing (Branching Point, BP)** — for **IPv6** PDU sessions only:
   - UE receives multiple IPv6 prefixes (one per PSA-UPF) via Router Advertisements; UE chooses source prefix based on policy, and the **BP UPF** routes uplink by source IPv6 prefix.
- **LADN (Local Area Data Network)**: A DNN accessible only inside specific TAIs (e.g., a smart factory campus). When the UE leaves the LADN Service Area, SMF releases or deactivates the LADN PDU session.

## 3. Vo5G Evolution: VoNR vs EPS Fallback (3GPP TS 23.502 §4.13.6)

| Feature | **VoNR (Voice over New Radio)** | **EPS Fallback (EPS FB)** |
| :--- | :--- | :--- |
| **Voice Bearer** | Stays on 5G NR (`5QI=1` GBR QoS Flow) | Moves UE from 5G SA to 4G LTE (`QCI=1` VoLTE bearer) |
| **Trigger Point** | P-CSCF -> PCF (N5/Rx) -> SMF (N7) -> N2 QoS Flow Setup (`5QI=1`) | gNodeB rejects `5QI=1` setup (`IMS voice EPS fallback`) and triggers 5G->4G handover/redirection |
| **With N26** | N/A | **PS Handover via N26** (AMF <-> MME GTPv2-C): lower call setup delay (~0.5–1s faster), IP preserved |
| **Without N26** | N/A | **RRC Release with Redirection** to E-UTRA: UE re-attaches on 4G and re-establishes IMS PDN (higher delay) |
| **Return to 5G** | Already on 5G | Fast Return to 5G NR after voice call ends |
""",
        "exam_callout": "Critical Slicing & MEC Distinctions: (1) Maximum Allowed S-NSSAIs per UE simultaneously = 8. (2) UL CL works for IPv4/IPv6 and is transparent to the UE; Branching Point (BP) requires IPv6 Multi-Homing. (3) EPS Fallback is triggered ONLY when the 5QI=1 dedicated QoS flow setup reaches gNodeB—SIP signaling (5QI=5) ALWAYS happens on 5G SA first!",
        "checkpoint_q": "During EPS Fallback, does SIP signaling (5QI=5) execute on 5G NR or does the UE fall back to 4G before SIP INVITE?",
        "checkpoint_a": "SIP signaling (5QI=5) executes on 5G NR first; EPS Fallback is triggered by the gNodeB only when the core attempts to establish the 5QI=1 dedicated voice media QoS flow.",
    },
    {
        "id": "L13",
        "domain_id": "D4",
        "order_index": 13,
        "title": "5G Core Principles: SBA, NSA vs SA, and 5QI QoS Flow Architecture",
        "subtitle": "Option 3x vs Option 2, 5QI resource types, QFI marking, and reflective QoS",
        "est_minutes": 25,
        "diagram_type": "PDU_SESSION",
        "markdown_body": """# 5G Core Basic Principles

## 1. NSA (Option 3x) vs SA (Option 2)

| Dimension | **NSA Option 3x (EN-DC)** | **SA Option 2 (5GC + NR)** |
| :--- | :--- | :--- |
| **Core Network** | 4G **EPC** (MME, SGW, PGW) | 5G **5GC** (AMF, SMF, UPF, UDM, PCF, NRF, NSSF) |
| **Control Plane Anchor** | 4G **eNodeB** (S1-MME to MME) | 5G **gNodeB** (N2 NGAP to AMF) |
| **User Plane Anchor** | 5G **gNodeB** splits DL traffic (S1-U directly to gNB, X2-U overflow to eNB) | 5G **gNodeB** (N3 GTP-U directly to UPF) |
| **5G Native Features** | Higher eMBB peak throughput only | Full Network Slicing, URLLC, Native MEC, SBA, VoNR, 5QI QoS Flows |

## 2. 5G QoS Flow Model vs 4G EPS Bearer Model (3GPP TS 23.501 §5.7)
- In **4G EPC**, QoS granularity is the **EPS Bearer** (each QCI requires a separate S1-U GTP-U tunnel).
- In **5G 5GC**, QoS granularity is the **QoS Flow** identified by a **6-bit QFI (QoS Flow Identifier, 0..63)** inside the GTP-U Extension Header (`PDU Session Container`). Multiple QoS Flows share a **single N3 GTP-U tunnel** per PDU Session!
- **Three 5QI Resource Types**:
  1. **GBR (Guaranteed Bit Rate)**: e.g., `5QI=1` (Conversational Voice, PDB 100ms, PER $10^{-2}$), `5QI=2` (Conversational Video, 150ms), `5QI=3` (Real-time Gaming, 50ms), `5QI=4` (Non-conv Video, 300ms), `5QI=65/66/67` (Mission Critical PTT/Video).
  2. **Non-GBR**: e.g., `5QI=5` (IMS Signaling, PDB 100ms, PER $10^{-6}$, Priority 10), `5QI=6/7/8/9` (Buffered streaming / default internet best-effort `5QI=9`, PDB 300ms, Priority 90), `5QI=69/70/79/80`.
  3. **Delay-Critical GBR (New in 5G!)**: `5QI=82` (Discrete Automation, PDB **10ms**, PER $10^{-4}$, MDBV 255B), `5QI=83` (Discrete Automation, PDB **10ms**, MDBV 1354B), `5QI=84` (Intelligent Transport, PDB **30ms**, PER $10^{-5}$), `5QI=85` (Electricity Distribution HV, PDB **5ms**, PER $10^{-5}$). Requires **MDBV (Maximum Data Burst Volume)**!

## 3. SSC Modes (Session and Service Continuity)
- **SSC Mode 1**: Network preserves the same PSA-UPF and UE IP address throughout the PDU Session lifetime (mandatory default for VoNR/IMS).
- **SSC Mode 2**: **Break-before-make**—network releases old PDU session and instructs UE to establish a new one on a closer PSA-UPF.
- **SSC Mode 3**: **Make-before-break**—network establishes a new PDU session on a new PSA-UPF before releasing the old one (zero-downtime MEC mobility).
""",
        "exam_callout": "5G QoS Favorite: Delay-Critical GBR (5QI 82, 83, 84, 85, 86) is brand new in 5G and introduces MDBV (Maximum Data Burst Volume) + Averaging Window. Also remember: 5QI=5 (IMS Signaling) is Non-GBR (NOT GBR!), despite having the highest default priority level (10) among standard 5QIs 1-9!",
        "checkpoint_q": "Which QoS parameter is unique to Delay-Critical GBR 5QIs (82-86) in 3GPP TS 23.501?",
        "checkpoint_a": "MDBV (Maximum Data Burst Volume), specifying the largest amount of data the 5G-AN must serve within the Packet Delay Budget.",
    },
    {
        "id": "L14",
        "domain_id": "D4",
        "order_index": 14,
        "title": "Mobility Management & N26 4G/5G Interworking Procedures",
        "subtitle": "Xn vs N2 handover, RM/CM state transitions, and 5GS <-> EPS context mapping over N26",
        "est_minutes": 25,
        "diagram_type": "XN_N2_HANDOVER",
        "markdown_body": """# Mobility Management & N26 Interworking

## 1. 5G UE States (3GPP TS 23.501 §5.3.3)
- **Registration Management (RM)**: `RM-DEREGISTERED` <-> `RM-REGISTERED`.
- **Connection Management (CM)**: `CM-IDLE` (no N1/N2 signaling connection; UE tracks mobility via Registration Area / TAI List; periodic update timer `T3512`) <-> `CM-CONNECTED` (active N1/N2 signaling).
- **RRC_INACTIVE** (Radio layer optimization): Core sees UE as `CM-CONNECTED` (N2 & N3 stay UP!), while RAN suspends radio resources to save battery and cut resume latency.

## 2. Xn-Based vs N2-Based Handover (3GPP TS 23.502 §4.9.1)

| Criteria | **Xn-Based Handover** | **N2-Based Handover** |
| :--- | :--- | :--- |
| **Prerequisite** | Direct Xn interface exists between Source gNB & Target gNB, same AMF | No Xn interface OR Inter-AMF / Inter-RAT handover |
| **Preparation** | Direct gNB-to-gNB (`XnAP Handover Request/Ack`)—AMF NOT involved during prep | Core-mediated (`NGAP Handover Required -> AMF -> Handover Request -> Target gNB -> Handover Command`) |
| **Core Update** | Target gNB sends `N2 Path Switch Request` to AMF AFTER UE switches radio | AMF updates SMF (`Nsmf_PDUSession_UpdateSMContext`) during preparation & execution |
| **UPF Switch** | Optional I-UPF insertion/change if target gNB outside old UPF service area | Supports full AMF relocation and UPF relocation |

## 3. N26 Interface: Seamless 4G/5G Interworking (3GPP TS 23.501 §5.17.2)
- **Protocol**: **GTPv2-C** over **UDP port 2123** between **AMF** and **MME** (equivalent to S10 between MMEs).
- **Combo Nodes**: Huawei CloudUNC co-locates **SMF+PGW-C** and CloudUDG co-locates **UPF+PGW-U** so the UE keeps its exact **IP address** when moving between 5G SA and 4G LTE!
- **Identifier Mapping**:
  - `5G-GUTI` <-> `4G GUTI` (AMF Region/Set/Pointer <-> MMEGI/MMEC; 5G-TMSI <-> M-TMSI).
  - `PDU Session ID` <-> `EPS Bearer ID (EBI)` (allocated by SMF+PGW-C via AMF during PDU session establishment when N26 interworking is supported).
  - `5QI` <-> `QCI` (1-to-1 standardized mapping for values 1–9, 65–67, 69–76, 79–80).
  - `DNN` <-> `APN`.
""",
        "exam_callout": "High-Yield Interworking Fact: On N26, AMF and MME communicate using GTPv2-C (UDP 2123), NOT HTTP/2 SBI! And during RRC_INACTIVE, the 5GC (AMF/SMF/UPF) still considers the UE in CM-CONNECTED state!",
        "checkpoint_q": "What transport protocol and UDP port does the N26 interface between AMF and MME use?",
        "checkpoint_a": "GTPv2-C (3GPP TS 29.274) over UDP port 2123.",
    },
    {
        "id": "L15",
        "domain_id": "D5",
        "order_index": 15,
        "title": "5G SA Core Routine O&M & Preventive Inspections",
        "subtitle": "Daily/weekly/monthly inspection checklists, KPI health baselines, license audits, and backup routines",
        "est_minutes": 20,
        "diagram_type": "NRF_DISCOVERY",
        "markdown_body": """# 5G SA Core Routine O&M (UNC, UDG, UDM, UPCF, SPS)

Proactive O&M prevents silent degradation (slow memory leaks, expiring certificates, creeping license utilization, or standby link failures) from turning into P1 outages.

## 1. Routine Inspection Cadence

| Cadence | Scope | Key Huawei MML / MAE Checks |
| :--- | :--- | :--- |
| **Daily** | Active alarms, link status, key KPIs, CPU/MEM peak | `LST ALM:;`, `DSP NGAP:;`, `DSP PFCPNODE:;`, `DSP NRFREG:;`, `DSP HTTP2LNK:;`, `DSP DMLNK:;`, `DSP CPU:;`, `DSP MEM:;` |
| **Weekly** | KPI trends (7-day), license utilization, disk/log growth, NTP sync, CDR transfer | `DSP LICENSE:;`, `DSP USRNUM:;`, `DSP SESSION:;`, `DSP NTP:;`, disk space audit on OMU/MAE |
| **Monthly** | Configuration backup integrity, TLS/OAuth2 cert expiry audit, database consistency, HA standby readiness | `BKP DB:;`, `LST CERT:;` (renew > 60 days before expiry), `LST VER:;`, patch baseline compliance |

## 2. Critical Routine Thresholds (Red-Flag Action Triggers)
- **CPU / Memory Usage**: Sustained > **70%** triggers capacity investigation; > **80–85%** triggers overload/alarm action.
- **UE IP Pool Utilization**: > **80%** on any DNN triggers immediate pool expansion (`ADD IPSEG` / `MOD IPPOOL`) before new PDU Sessions fail with `5GSM #26`.
- **License Capacity**: > **80%** of licensed attached users, PDU sessions, or UDG forwarding throughput (Gbps) triggers procurement expansion.
- **TLS / SBI Certificates**: Expired SBI/OAuth2 TLS certificates cause **instant total control-plane outage** across all NFs—always audit certificate validity monthly!
- **Configuration Backup Discipline**: Always execute a verified DB/config backup (`BKP DB`) **before** any software patch, upgrade, or bulk MML cutover, and export the backup off-box to MAE/SFTP.
""",
        "exam_callout": "O&M Exam Golden Rule: Never run bulk configuration changes or patches without first verifying (1) zero Critical/Major alarms, (2) active configuration/database backup exported off-NE, and (3) a tested rollback script ready.",
        "checkpoint_q": "What catastrophic failure occurs if SBI TLS/OAuth2 certificates on NRF or UNC expire without monthly routine checks?",
        "checkpoint_a": "All inter-NF HTTPS/2 connections and OAuth 2.0 JWT token validations fail, causing a complete control-plane registration and PDU session outage.",
    },
    {
        "id": "L16",
        "domain_id": "D6",
        "order_index": 16,
        "title": "NFV Solution, OpenStack VIM, Containers & ETSI MANO Basics",
        "subtitle": "NFVI, OpenStack core services, Kubernetes CNFs, and ETSI MANO lifecycle orchestration",
        "est_minutes": 25,
        "diagram_type": "NRF_DISCOVERY",
        "markdown_body": """# NFV Solution, Cloud-Native Containers & MANO

Huawei 5GC CloudCore runs on telecom-grade **NFVI** (Huawei FusionSphere OpenStack for VNFs and Cloud Container Engine / Kubernetes for CNFs), orchestrated by **ETSI MANO**.

## 1. ETSI NFV Architecture (ETSI GS NFV-MAN 001)
1. **NFVI (NFV Infrastructure)**: COTS x86/ARM servers (Compute), distributed SAN/Ceph (Storage), SDN switches/TOR (Network), plus the Virtualization Layer (KVM hypervisor / Container Runtime).
2. **VNF / CNF**: Virtualized / Cloud-Native Network Functions (CloudUNC, CloudUDG, CloudUDM, CloudUPCF, CloudSPS).
3. **EMS**: Element Management System (Huawei MAE / U2020) managing FCAPS (Fault, Config, Accounting, Performance, Security).
4. **NFV-MANO (Management and Orchestration)**:
   - **NFVO (NFV Orchestrator)**: End-to-end Network Service (NS) lifecycle management & global resource orchestration across multiple VIMs.
   - **VNFM (VNF Manager)**: VNF lifecycle management (**Instantiation, Scaling in/out, Healing, Upgrading, Termination**).
   - **VIM (Virtualized Infrastructure Manager)**: Manages NFVI compute, storage, and network resources (e.g., **OpenStack**).

### Mandatory ETSI Reference Points
- **Or-Vnfm**: NFVO <-> VNFM
- **Or-Vi**: NFVO <-> VIM
- **Vi-Vnfm**: VIM <-> VNFM
- **Ve-Vnfm**: VNF/EMS <-> VNFM
- **Os-Ma-nfvo**: OSS/BSS <-> NFVO
- **Nf-Vi**: NFVI <-> VIM

## 2. OpenStack Core Components (VIM)

| Service | Function |
| :--- | :--- |
| **Keystone** | Identity, authentication, and token issuance |
| **Nova** | Compute service (VM scheduling & KVM lifecycle) |
| **Neutron** | Virtual networking (vSwitch, VLAN/VXLAN, SR-IOV, Security Groups) |
| **Cinder** | Persistent **Block** storage volumes |
| **Swift** | Distributed **Object** storage |
| **Glance** | VM image registry and retrieval |
| **Heat** | Template-based orchestration (HOT) |

## 3. Telecom Acceleration & Cloud-Native CNF Advantages
- **Data-Plane Acceleration (UDG/UPF)**: **DPDK** (user-space poll-mode drivers bypassing Linux kernel TCP/IP stack), **SR-IOV** (direct PCIe Virtual Function passthrough to VM/Pod), **NUMA Affinity** (pinning vCPUs, memory, and NIC to the same CPU socket), and **HugePages (2MB/1GB)** (reducing TLB misses).
- **VM (VNF) vs Container (CNF)**: Containers share the host Linux kernel (no guest OS overhead), start in seconds, enable fine-grained microservice auto-scaling (HPA) and rolling canary upgrades via Kubernetes (`Pod`, `Deployment`, `StatefulSet`, `Service`, `ConfigMap`, `Ingress`).
""",
        "exam_callout": "MANO Interface Favorite: VNF lifecycle operations (instantiate, scale, heal, terminate) belong to VNFM (NOT NFVO and NOT VIM!). OpenStack storage trap: Cinder = Block storage; Swift = Object storage; Glance = Image storage.",
        "checkpoint_q": "Which ETSI NFV-MANO component is directly responsible for VNF scaling, healing, and instantiation, and which reference point connects it to the VIM?",
        "checkpoint_a": "The VNFM (VNF Manager), connected to the VIM via the Vi-Vnfm reference point.",
    },
]


QUESTIONS: list[dict] = [
    # ===================== DOMAIN D1 (60% -> 75 questions: Q001-Q075) =====================
    {
        "id": "Q001",
        "domain_id": "D1",
        "item_type": "MCQ",
        "stem": "In Huawei 5G SA CloudCore deployments, which Network Element integrates the 3GPP AMF, SMF, NRF, and NSSF control-plane functions while supporting 4G MME/SGW-C/PGW-C convergence?",
        "options": [
            "CloudUDG (Unified Data Gateway)",
            "CloudUNC (Unified Network Controller)",
            "CloudSPS (Signaling Proxy System)",
            "CloudUPCF (Unified Policy Control Function)",
        ],
        "correct_indices": [1],
        "explanation_right": "Huawei CloudUNC is the converged Control Plane NE integrating 5G AMF, SMF, NRF, and NSSF alongside legacy 4G MME, SGW-C, and PGW-C microservices under CUPS.",
        "distractor_analysis": {
            "0": "Incorrect: CloudUDG is the User Plane gateway (UPF / SGW-U / PGW-U) and never hosts AMF/SMF control plane functions.",
            "1": "Correct: CloudUNC integrates AMF, SMF, NRF, and NSSF (plus legacy MME/SGW-C/PGW-C).",
            "2": "Incorrect: CloudSPS integrates signaling proxy and routing functions (SCP, SEPP, BSF, DRA).",
            "3": "Incorrect: CloudUPCF integrates Policy Control (5G PCF + 4G PCRF).",
        },
        "official_citation": "Huawei CloudCore 5GC Architecture Guide (UNC/UDG/UDM/UPCF/SPS); 3GPP TS 23.501 §4.2",
        "community_trap_warning": "",
        "community_key_corrected": False,
        "provenance": "OFFICIAL_SAMPLE",
        "difficulty": 2,
        "tags": ["UNC", "CloudCore", "architecture", "CUPS"],
    },
    {
        "id": "Q002",
        "domain_id": "D1",
        "item_type": "MCQ",
        "stem": "When commissioning a new CloudUNC N2 interface toward gNodeBs, which SCTP destination port and Payload Protocol Identifier (PPID) must be configured according to 3GPP TS 38.412/38.413?",
        "options": [
            "SCTP port 36412, PPID 18",
            "SCTP port 38412, PPID 60",
            "UDP port 2152, PPID 60",
            "SCTP port 3868, PPID 46",
        ],
        "correct_indices": [1],
        "explanation_right": "3GPP TS 38.412 specifies SCTP port 38412 and IANA-assigned PPID 60 for NGAP signaling over the 5G N2 interface between NG-RAN (gNodeB) and AMF.",
        "distractor_analysis": {
            "0": "Incorrect: SCTP port 36412 and PPID 18 belong to 4G LTE S1-MME (S1AP), not 5G N2 NGAP.",
            "1": "Correct: 5G N2 NGAP uses SCTP port 38412 and PPID 60.",
            "2": "Incorrect: UDP port 2152 is GTPv1-U on N3/N9 user plane, and UDP has no SCTP PPID.",
            "3": "Incorrect: Port 3868 (PPID 46) is Diameter (RFC 6733) used on S6a/Gx/Rx, not N2.",
        },
        "official_citation": "3GPP TS 38.412 §7; IANA SCTP Payload Protocol Identifiers (PPID 60 = NGAP)",
        "community_trap_warning": "Public dumps frequently confuse S1AP (36412 / PPID 18) with NGAP (38412 / PPID 60). Always verify 5G N2 uses 38412 and PPID 60.",
        "community_key_corrected": True,
        "provenance": "PUBLIC_WEB_VERIFIED",
        "difficulty": 2,
        "tags": ["N2", "NGAP", "SCTP", "UNC"],
    },
    {
        "id": "Q003",
        "domain_id": "D1",
        "item_type": "DRAG_DROP",
        "stem": "Place the Huawei CloudUNC/CloudSPS Diameter transport commissioning MML commands in the mandatory bottom-up dependency order from logical IP creation to route activation:",
        "options": [
            "ADD IPADDR -> ADD DMPEER -> ADD DMLKS -> ADD DMLNK -> ADD DMRT",
            "ADD IPADDR -> ADD DMLNK -> ADD DMLKS -> ADD DMPEER -> ADD DMRT",
            "ADD DMPEER -> ADD IPADDR -> ADD DMLNK -> ADD DMLKS -> ADD DMRT",
            "ADD DMLKS -> ADD DMPEER -> ADD IPADDR -> ADD DMLNK -> ADD DMRT",
        ],
        "correct_indices": [0],
        "explanation_right": "Huawei Diameter commissioning strictly follows bottom-up object references: Logical IP (ADD IPADDR) -> Peer definition (ADD DMPEER) -> Link Set referencing Peer (ADD DMLKS) -> Transport Link referencing Link Set & Local IP (ADD DMLNK) -> Route referencing Link Set (ADD DMRT).",
        "distractor_analysis": {
            "0": "Correct: Every object references the previously created parent object without dependency errors.",
            "1": "Incorrect: ADD DMLNK cannot execute before ADD DMLKS exists, and ADD DMLKS requires ADD DMPEER.",
            "2": "Incorrect: ADD DMLNK requires ADD DMLKS first; IPADDR should also be established at the transport foundation.",
            "3": "Incorrect: ADD DMLKS references PEERNAME from ADD DMPEER and will fail if DMPEER is absent.",
        },
        "official_citation": "Huawei CloudSPS / CloudUNC MML Commissioning Guide — Diameter Transport Configuration; RFC 6733",
        "community_trap_warning": "Many exam dumps swap ADD DMLKS and ADD DMLNK. Remember: Link Set (DMLKS) is the container created BEFORE individual Links (DMLNK) are added into it.",
        "community_key_corrected": True,
        "provenance": "PUBLIC_WEB_VERIFIED",
        "difficulty": 3,
        "tags": ["MML", "DMPEER", "DMLKS", "DMLNK", "Diameter"],
    },
    {
        "id": "Q004",
        "domain_id": "D1",
        "item_type": "MCQ",
        "stem": "When executing subscriber authentication provisioning on Huawei CloudUDM using `ADD KI`, which two parameters MUST match the physical USIM card to prevent 5GMM Cause #20 (MAC failure)?",
        "options": [
            "GUAMI and TAI",
            "K (Ki) value and OP/OPc algorithm constant",
            "SUPI and 5G-TMSI",
            "S-NSSAI and DNN",
        ],
        "correct_indices": [1],
        "explanation_right": "During 5G-AKA (3GPP TS 33.501), Milenage/TUAK derives MAC-A/XMAC from the shared 128-bit/256-bit key K (Ki) and operator variant OP/OPc. Any mismatch between USIM and UDM ARPF produces an invalid XMAC and triggers 5GMM Cause #20 (MAC failure).",
        "distractor_analysis": {
            "0": "Incorrect: GUAMI and TAI are serving-network mobility identifiers, not USIM cryptographic secrets.",
            "1": "Correct: K (Ki) and OP/OPc directly feed the Milenage f1 function that computes MAC inside AUTN.",
            "2": "Incorrect: 5G-TMSI is dynamically assigned by AMF after authentication completes.",
            "3": "Incorrect: S-NSSAI and DNN govern slice/session authorization, not AKA MAC calculation.",
        },
        "official_citation": "3GPP TS 33.501 §6.1.3; Huawei CloudUDM MML Command Reference (ADD KI)",
        "community_trap_warning": "",
        "community_key_corrected": False,
        "provenance": "OFFICIAL_SAMPLE",
        "difficulty": 2,
        "tags": ["UDM", "ADD KI", "5G-AKA", "Milenage"],
    },
    {
        "id": "Q005",
        "domain_id": "D1",
        "item_type": "MCQ",
        "stem": "In 3GPP TS 29.510, which HTTP/2 method and NRF service operation does a newly commissioned CloudUNC AMF invoke to register its NFProfile for the first time?",
        "options": [
            "POST via Nnrf_NFDiscovery",
            "PUT via Nnrf_NFManagement (NFRegister)",
            "PATCH via Nnrf_NFManagement (NFUpdate)",
            "GET via Nnrf_AccessToken",
        ],
        "correct_indices": [1],
        "explanation_right": "Per 3GPP TS 29.510 §5.2.2.2, NFRegister uses HTTP PUT to `/nnrf-nfm/v1/nf-instances/{nfInstanceId}` because the NF supplies its own UUID (`nfInstanceId`) and registration is idempotent.",
        "distractor_analysis": {
            "0": "Incorrect: Nnrf_NFDiscovery uses HTTP GET to discover other NFs, not POST to register.",
            "1": "Correct: NFRegister is HTTP PUT on Nnrf_NFManagement.",
            "2": "Incorrect: HTTP PATCH is used for subsequent partial NFProfile updates and periodic heartbeats, not initial registration.",
            "3": "Incorrect: Nnrf_AccessToken uses HTTP POST (`/oauth2/token`) to obtain OAuth 2.0 JWTs.",
        },
        "official_citation": "3GPP TS 29.510 §5.2.2.2 (NFRegister)",
        "community_trap_warning": "Dump trap: Several online banks erroneously answer POST for NFRegister because standard REST creation often uses POST. 3GPP TS 29.510 explicitly mandates PUT because nfInstanceId is client-generated.",
        "community_key_corrected": True,
        "provenance": "PUBLIC_WEB_VERIFIED",
        "difficulty": 3,
        "tags": ["NRF", "SBI", "HTTP2", "TS29.510"],
    },
    {
        "id": "Q006",
        "domain_id": "D1",
        "item_type": "MCQ",
        "stem": "What is the primary purpose of executing `ADD UPAREA` on Huawei CloudUNC (SMF) during 5G SA commissioning?",
        "options": [
            "To assign a 128-bit Milenage authentication key to a subscriber",
            "To map geographic Tracking Areas (TAC/TAI) or DNAIs to candidate UPFs for optimal user-plane selection",
            "To create a Diameter Link Set toward the P-CSCF",
            "To allocate the AMF Region ID and AMF Set ID for GUAMI generation",
        ],
        "correct_indices": [1],
        "explanation_right": "`ADD UPAREA` defines User Plane Service Areas on the SMF (UNC) by associating Tracking Areas / Location Ranges with target UPF nodes (UDG), enabling topology-aware UPF selection (including regional and MEC edge UPFs).",
        "distractor_analysis": {
            "0": "Incorrect: Subscriber keys are configured on CloudUDM via `ADD KI`.",
            "1": "Correct: `ADD UPAREA` binds serving TAI/location areas to candidate UPFs on SMF.",
            "2": "Incorrect: Diameter Link Sets are created with `ADD DMLKS`.",
            "3": "Incorrect: AMF GUAMI identifiers are configured via `ADD GUAMI`.",
        },
        "official_citation": "Huawei CloudUNC 5GC Commissioning Guide (ADD UPAREA); 3GPP TS 23.501 §6.3.3",
        "community_trap_warning": "",
        "community_key_corrected": False,
        "provenance": "OFFICIAL_SAMPLE",
        "difficulty": 2,
        "tags": ["MML", "UPAREA", "SMF", "UPF selection"],
    },
    {
        "id": "Q007",
        "domain_id": "D1",
        "item_type": "MCQ",
        "stem": "Which Huawei UNC MML command configures a Data Network Name (DNN) such as `internet` or `ims` along with its allowed PDU session type, SSC mode, and UE IP allocation policy?",
        "options": [
            "ADD PNFNS",
            "ADD PNFDNN",
            "ADD UPAREA",
            "ADD DMPEER",
        ],
        "correct_indices": [1],
        "explanation_right": "`ADD PNFDNN` creates the Packet Network Function DNN configuration on UNC SMF, defining PDU session types (`IPv4`, `IPv6`, `IPv4v6`, `Ethernet`), SSC modes, IP pool binding, and slice association.",
        "distractor_analysis": {
            "0": "Incorrect: `ADD PNFNS` configures 5G Network Slices (S-NSSAI: SST + SD), not DNN attributes.",
            "1": "Correct: `ADD PNFDNN` configures DNN parameters on CloudUNC.",
            "2": "Incorrect: `ADD UPAREA` maps TAIs/locations to UPF nodes.",
            "3": "Incorrect: `ADD DMPEER` configures remote Diameter peer host/realm.",
        },
        "official_citation": "Huawei CloudUNC MML Reference (ADD PNFDNN); 3GPP TS 23.501 §5.6.1",
        "community_trap_warning": "",
        "community_key_corrected": False,
        "provenance": "OFFICIAL_SAMPLE",
        "difficulty": 2,
        "tags": ["MML", "PNFDNN", "DNN", "SMF"],
    },
    {
        "id": "Q008",
        "domain_id": "D1",
        "item_type": "MCQ",
        "stem": "On Huawei CloudUNC, which MML command defines a 5G Network Slice identifier (S-NSSAI consisting of mandatory 8-bit SST and optional 24-bit SD)?",
        "options": [
            "ADD PNFDNN",
            "ADD PNFNS",
            "ADD UPAREA",
            "ADD GUAMI",
        ],
        "correct_indices": [1],
        "explanation_right": "`ADD PNFNS` defines the Network Slice (S-NSSAI = SST + optional SD) on Huawei CloudUNC so AMF, SMF, and NSSF recognize and authorize the slice during Registration and PDU Session Establishment.",
        "distractor_analysis": {
            "0": "Incorrect: `ADD PNFDNN` configures Data Network Names (APNs/DNNs).",
            "1": "Correct: `ADD PNFNS` creates Network Slice definitions (SST/SD).",
            "2": "Incorrect: `ADD UPAREA` configures UPF geographic serving areas.",
            "3": "Incorrect: `ADD GUAMI` defines the AMF global identifier.",
        },
        "official_citation": "Huawei CloudUNC MML Reference (ADD PNFNS); 3GPP TS 23.501 §5.15.2",
        "community_trap_warning": "",
        "community_key_corrected": False,
        "provenance": "OFFICIAL_SAMPLE",
        "difficulty": 2,
        "tags": ["MML", "PNFNS", "S-NSSAI", "slicing"],
    },
    {
        "id": "Q009",
        "domain_id": "D1",
        "item_type": "MCQ",
        "stem": "Which transport protocol and well-known port carry N4 PFCP signaling between CloudUNC (SMF) and CloudUDG (UPF) per 3GPP TS 29.244?",
        "options": [
            "SCTP port 38412",
            "UDP port 8805",
            "UDP port 2152",
            "TCP port 3868",
        ],
        "correct_indices": [1],
        "explanation_right": "3GPP TS 29.244 §6.2 mandates PFCP (Packet Forwarding Control Protocol) over UDP port 8805 for the N4 (and Sxa/Sxb/Sxc) control-to-user-plane interface.",
        "distractor_analysis": {
            "0": "Incorrect: SCTP port 38412 is N2 NGAP.",
            "1": "Correct: PFCP on N4 uses UDP port 8805.",
            "2": "Incorrect: UDP port 2152 is GTPv1-U user plane on N3/N9.",
            "3": "Incorrect: TCP/SCTP port 3868 is Diameter.",
        },
        "official_citation": "3GPP TS 29.244 §6.2 (PFCP Transport over UDP 8805)",
        "community_trap_warning": "",
        "community_key_corrected": False,
        "provenance": "OFFICIAL_SAMPLE",
        "difficulty": 1,
        "tags": ["N4", "PFCP", "UDP 8805", "SMF", "UPF"],
    },
    {
        "id": "Q010",
        "domain_id": "D1",
        "item_type": "MCQ",
        "stem": "Per 3GPP TS 23.003, what is the exact bit structure of the 24-bit AMF Identifier inside a 5G GUAMI?",
        "options": [
            "16-bit AMF Region ID + 8-bit AMF Pointer",
            "8-bit AMF Region ID + 10-bit AMF Set ID + 6-bit AMF Pointer",
            "10-bit AMF Region ID + 8-bit AMF Set ID + 6-bit AMF Pointer",
            "8-bit AMF Region ID + 8-bit AMF Set ID + 8-bit AMF Pointer",
        ],
        "correct_indices": [1],
        "explanation_right": "3GPP TS 23.003 §2.10.1 defines the 24-bit AMF ID as: AMF Region ID (8 bits, 0–255) + AMF Set ID (10 bits, 0–1023) + AMF Pointer (6 bits, 0–63).",
        "distractor_analysis": {
            "0": "Incorrect: 16+8 bits describes 4G MMEGI (16 bits) + MMEC (8 bits), not 5G AMF ID.",
            "1": "Correct: 8 + 10 + 6 = 24 bits per TS 23.003.",
            "2": "Incorrect: Region ID is 8 bits and Set ID is 10 bits, not swapped.",
            "3": "Incorrect: Equal 8/8/8 splits are not used in 3GPP TS 23.003.",
        },
        "official_citation": "3GPP TS 23.003 §2.10.1 (GUAMI and AMF Identifier)",
        "community_trap_warning": "Very common dump error: candidates swap 8-bit Region ID and 10-bit Set ID. Memorize 8-10-6 (Region-Set-Pointer)!",
        "community_key_corrected": True,
        "provenance": "PUBLIC_WEB_VERIFIED",
        "difficulty": 3,
        "tags": ["GUAMI", "AMF", "TS23.003", "identifiers"],
    },
    {
        "id": "Q011",
        "domain_id": "D1",
        "item_type": "TRUE_FALSE",
        "stem": "True or False: In 5G SA (3GPP TS 23.003), the Tracking Area Code (TAC) is 16 bits long, identical to 4G LTE EPC.",
        "options": ["True", "False"],
        "correct_indices": [1],
        "explanation_right": "False. In 5G NR/5GC, TAC was expanded to 24 bits (3 octets, hex 000000–FFFFFF), whereas 4G E-UTRA LTE uses a 16-bit (2-octet) TAC.",
        "distractor_analysis": {
            "0": "Incorrect: 16-bit TAC applies to 4G LTE only; 5G NR uses 24-bit TAC.",
            "1": "Correct: 5G TAC is 24 bits (3 bytes) per 3GPP TS 23.003 §19.4.2.3 and TS 38.413.",
        },
        "official_citation": "3GPP TS 23.003 §19.4.2.3; 3GPP TS 38.413 §9.3.3.10",
        "community_trap_warning": "Classic exam trap: migrating LTE engineers assume TAC is still 2 bytes (16 bits). Entering a 4-hex-digit TAC without padding to 6 hex digits fails 5G TAI alignment.",
        "community_key_corrected": True,
        "provenance": "PUBLIC_WEB_VERIFIED",
        "difficulty": 2,
        "tags": ["TAC", "TAI", "TS23.003", "N2"],
    },
    {
        "id": "Q012",
        "domain_id": "D1",
        "item_type": "MULTI_SELECT",
        "stem": "Which THREE Network Functions are integrated into Huawei CloudSPS (Signaling Proxy System) in a 5G SA / converged 4G+5G core deployment? (Select 3)",
        "options": [
            "SCP (Service Communication Proxy)",
            "SEPP (Security Edge Protection Proxy)",
            "BSF (Binding Support Function)",
            "UPF (User Plane Function)",
            "ARPF (Authentication Credential Repository and Processing Function)",
        ],
        "correct_indices": [0, 1, 2],
        "explanation_right": "Huawei CloudSPS consolidates 5G signaling proxy/routing NFs—SCP, SEPP, and BSF—together with legacy 4G DRA.",
        "distractor_analysis": {
            "0": "Correct: SCP for SBA Models C/D HTTP/2 indirect routing is hosted on CloudSPS.",
            "1": "Correct: SEPP for N32 inter-PLMN roaming protection is hosted on CloudSPS.",
            "2": "Correct: BSF for PCF session binding is hosted on CloudSPS.",
            "3": "Incorrect: UPF is hosted on CloudUDG.",
            "4": "Incorrect: ARPF is hosted on CloudUDM.",
        },
        "official_citation": "Huawei CloudSPS Product Documentation; 3GPP TS 23.501 §6.2",
        "community_trap_warning": "",
        "community_key_corrected": False,
        "provenance": "OFFICIAL_SAMPLE",
        "difficulty": 2,
        "tags": ["SPS", "SCP", "SEPP", "BSF"],
    },
    {
        "id": "Q013",
        "domain_id": "D1",
        "item_type": "MCQ",
        "stem": "During CloudUDM commissioning for 5G SA privacy protection, which ECIES cryptographic curve corresponds to 3GPP SUCI Protection Scheme Profile A?",
        "options": [
            "secp256r1 (NIST P-256)",
            "Curve25519 (X25519)",
            "RSA-2048",
            "Ed448",
        ],
        "correct_indices": [1],
        "explanation_right": "3GPP TS 33.501 Annex C.3 defines Profile A using Curve25519 (X25519) ECDH + ANSI-X9.63-KDF + AES-128-CTR + HMAC-SHA-256, and Profile B using secp256r1 (NIST P-256).",
        "distractor_analysis": {
            "0": "Incorrect: secp256r1 (NIST P-256) is ECIES Profile B, not Profile A.",
            "1": "Correct: Profile A uses Curve25519.",
            "2": "Incorrect: RSA is not used for 3GPP SUCI concealment.",
            "3": "Incorrect: Ed448 is not a 3GPP TS 33.501 SUCI ECIES profile.",
        },
        "official_citation": "3GPP TS 33.501 Annex C.3 (ECIES Profile A & Profile B)",
        "community_trap_warning": "Dump trap: Many dumps reverse Profile A and Profile B. Mnemonic: Profile A = 25519 (A comes first, 25519 is the modern Curve); Profile B = NIST P-256 (secp256r1).",
        "community_key_corrected": True,
        "provenance": "PUBLIC_WEB_VERIFIED",
        "difficulty": 3,
        "tags": ["SUCI", "SIDF", "UDM", "TS33.501"],
    },
    {
        "id": "Q014",
        "domain_id": "D1",
        "item_type": "LABLET",
        "stem": "On Huawei CloudUNC, an engineer needs to delete an obsolete Diameter peer `DRA_OLD_01` and its logical IP `10.10.50.99`. Attempting `RMV DMPEER: PEERNAME=\"DRA_OLD_01\";` returns `ERR: Object is referenced by DMLKS`. Which exact reverse-order MML sequence cleanly removes all dependent objects?",
        "options": [
            "RMV DMRT -> RMV DMLNK -> RMV DMLKS -> RMV DMPEER -> RMV IPADDR",
            "RMV IPADDR -> RMV DMPEER -> RMV DMLKS -> RMV DMLNK -> RMV DMRT",
            "RMV DMLKS -> RMV DMRT -> RMV DMLNK -> RMV DMPEER -> RMV IPADDR",
            "RMV DMLNK -> RMV DMPEER -> RMV DMLKS -> RMV DMRT -> RMV IPADDR",
        ],
        "correct_indices": [0],
        "explanation_right": "Huawei MML enforces referential integrity: top-level references must be removed first (`RMV DMRT`), then links (`RMV DMLNK`), then link sets (`RMV DMLKS`), then peers (`RMV DMPEER`), and finally the underlying logical IP (`RMV IPADDR`).",
        "distractor_analysis": {
            "0": "Correct: Exact reverse of the creation hierarchy (IPADDR -> DMPEER -> DMLKS -> DMLNK -> DMRT).",
            "1": "Incorrect: Removing IPADDR first fails because DMLNK references it.",
            "2": "Incorrect: Removing DMLKS before DMRT and DMLNK fails because both reference DMLKS.",
            "3": "Incorrect: Removing DMPEER before DMLKS fails because DMLKS references DMPEER.",
        },
        "official_citation": "Huawei CloudUNC / CloudSPS MML Reference — RMV DMRT/DMLNK/DMLKS/DMPEER/IPADDR",
        "community_trap_warning": "",
        "community_key_corrected": False,
        "provenance": "BLUEPRINT_SCENARIO",
        "difficulty": 3,
        "tags": ["MML", "RMV", "Diameter", "dependency"],
    },
    {
        "id": "Q015",
        "domain_id": "D1",
        "item_type": "MCQ",
        "stem": "During initial NG Setup on N2, which parameter sent by the AMF in `NG Setup Response` allows a gNodeB to distribute new UE registrations proportionally across multiple AMFs in an AMF Set?",
        "options": [
            "AMF Pointer",
            "Relative AMF Capacity (0..255)",
            "Default Paging DRX",
            "UE-AMBR",
        ],
        "correct_indices": [1],
        "explanation_right": "3GPP TS 38.413 §9.2.6.2 includes `Relative AMF Capacity` (integer 0–255) in NG Setup Response and AMF Configuration Update. The gNodeB uses this weight during NAS Node Selection Function (NNSF) load balancing.",
        "distractor_analysis": {
            "0": "Incorrect: AMF Pointer identifies a specific AMF within an AMF Set inside GUAMI, not its load weight.",
            "1": "Correct: Relative AMF Capacity (0–255) drives weighted NNSF load distribution by the gNodeB.",
            "2": "Incorrect: Default Paging DRX is sent by the gNodeB in NG Setup Request for paging cycles.",
            "3": "Incorrect: UE-AMBR is a per-subscriber aggregate bit rate, not an AMF node weight.",
        },
        "official_citation": "3GPP TS 38.413 §9.2.6.2 & §9.3.3.12 (Relative AMF Capacity)",
        "community_trap_warning": "",
        "community_key_corrected": False,
        "provenance": "OFFICIAL_SAMPLE",
        "difficulty": 3,
        "tags": ["NGAP", "AMF", "NNSF", "load balancing"],
    },
    {
        "id": "Q016",
        "domain_id": "D1",
        "item_type": "MCQ",
        "stem": "In 3GPP SBA Indirect Communication **Model D** (deployed with Huawei CloudSPS acting as SCP), which entity performs NRF service discovery (`Nnrf_NFDiscovery`) and selects the target Producer NF?",
        "options": [
            "The NF Service Consumer queries NRF directly and inserts the Producer IP in the HTTP/2 `:authority` header",
            "The SCP performs delegated NRF discovery using `3gpp-Sbi-Discovery-*` headers sent by the Consumer",
            "The UDM performs discovery on behalf of all control-plane NFs",
            "The UPF resolves Producer FQDNs over N4 PFCP",
        ],
        "correct_indices": [1],
        "explanation_right": "3GPP TS 23.501 Annex E defines Model D as Indirect Communication **with Delegated Discovery**: the Consumer forwards the request to the SCP with discovery parameters (`3gpp-Sbi-Discovery-*`), and the SCP queries NRF, selects a healthy Producer, and routes/retries transparently.",
        "distractor_analysis": {
            "0": "Incorrect: That describes Model C (Indirect without Delegated Discovery), where Consumer queries NRF itself.",
            "1": "Correct: Model D delegates NRF discovery and Producer selection to the SCP.",
            "2": "Incorrect: UDM handles subscription data, never SBI discovery routing.",
            "3": "Incorrect: UPF is user-plane only and does not participate in SBI HTTP/2 routing.",
        },
        "official_citation": "3GPP TS 23.501 Annex E; 3GPP TS 29.500 §6.10 (Indirect Communication Models C & D)",
        "community_trap_warning": "Exam dumps frequently mix up Model C and Model D. Remember: C = Consumer discovers (indirect routing only); D = Delegated discovery (SCP discovers + routes).",
        "community_key_corrected": True,
        "provenance": "PUBLIC_WEB_VERIFIED",
        "difficulty": 3,
        "tags": ["SBA", "SCP", "Model D", "SPS"],
    },
    {
        "id": "Q017",
        "domain_id": "D1",
        "item_type": "MCQ",
        "stem": "When commissioning a standalone CloudUDG (UPF) to handle N3, N4, and N6 interfaces, which UDP port must be permitted across the transport network between the gNodeB and CloudUDG's N3 logical IP?",
        "options": [
            "UDP port 8805",
            "UDP port 2152",
            "UDP port 2123",
            "SCTP port 38412",
        ],
        "correct_indices": [1],
        "explanation_right": "The N3 interface carries user-plane packets encapsulated in GTPv1-U (3GPP TS 29.281) over UDP port 2152.",
        "distractor_analysis": {
            "0": "Incorrect: UDP 8805 is N4 PFCP control signaling between SMF and UPF.",
            "1": "Correct: UDP 2152 is GTPv1-U used on N3 (gNB-UPF) and N9 (UPF-UPF).",
            "2": "Incorrect: UDP 2123 is GTPv2-C used on N26 (AMF-MME) and S11/S5-C.",
            "3": "Incorrect: SCTP 38412 is N2 NGAP between gNB and AMF.",
        },
        "official_citation": "3GPP TS 29.281 §4.4.2 (GTP-U UDP Port 2152)",
        "community_trap_warning": "",
        "community_key_corrected": False,
        "provenance": "OFFICIAL_SAMPLE",
        "difficulty": 1,
        "tags": ["UDG", "N3", "GTP-U", "UDP 2152"],
    },
    {
        "id": "Q018",
        "domain_id": "D1",
        "item_type": "MULTI_SELECT",
        "stem": "Which THREE commissioning parameters must match or intersect between a gNodeB and CloudUNC (AMF) for `NG Setup Request` to succeed with `NG Setup Response`? (Select 3)",
        "options": [
            "PLMN ID (MCC + MNC)",
            "Supported S-NSSAI (SST + SD) list",
            "Tracking Area Code (24-bit TAC)",
            "UPF N6 default gateway IP",
            "Subscriber Ki / OPc value",
        ],
        "correct_indices": [0, 1, 2],
        "explanation_right": "NG Setup validates PLMN ID, Supported TACs, and Supported S-NSSAIs between NG-RAN and AMF. At least one common PLMN + S-NSSAI must match (and TAC must align for subsequent UE Registration).",
        "distractor_analysis": {
            "0": "Correct: Zero common PLMN causes NG Setup Failure (`Unknown PLMN`).",
            "1": "Correct: Slice support lists are exchanged in NG Setup Request/Response.",
            "2": "Correct: Supported TA list carries 24-bit TACs per PLMN/slice.",
            "3": "Incorrect: N6 gateway IP is configured on CloudUDG (UPF) and invisible to N2 NG Setup.",
            "4": "Incorrect: Subscriber Ki/OPc resides on CloudUDM and is only used during UE 5G-AKA.",
        },
        "official_citation": "3GPP TS 38.413 §8.7.1 (NG Setup Procedure)",
        "community_trap_warning": "",
        "community_key_corrected": False,
        "provenance": "OFFICIAL_SAMPLE",
        "difficulty": 2,
        "tags": ["N2", "NG Setup", "PLMN", "TAC", "S-NSSAI"],
    },
    {
        "id": "Q019",
        "domain_id": "D1",
        "item_type": "MCQ",
        "stem": "During CloudUDM subscriber provisioning, at least one subscribed S-NSSAI for a UE should be flagged as `Default S-NSSAI`. What happens during Initial Registration if the UE omits `Requested NSSAI` and no Default S-NSSAI is configured in UDM?",
        "options": [
            "AMF automatically creates a temporary SST=99 slice",
            "AMF cannot derive an Allowed NSSAI and rejects Registration (typically 5GMM Cause #62 No network slices available)",
            "UPF assigns a default slice over N4",
            "UE immediately falls back to 2G GSM",
        ],
        "correct_indices": [1],
        "explanation_right": "Per 3GPP TS 23.501 §5.15.5.2.1, when a UE provides no Requested NSSAI, the AMF selects the Subscribed S-NSSAIs marked as default in UDM. If none is marked default (or none is supported in the current TA), the network cannot build an Allowed NSSAI and rejects registration with 5GMM Cause #62.",
        "distractor_analysis": {
            "0": "Incorrect: AMF never invents unsubscribed SST values.",
            "1": "Correct: Missing default S-NSSAI when UE sends no Requested NSSAI causes slice selection failure (Cause #62).",
            "2": "Incorrect: UPF is not involved during Initial Registration.",
            "3": "Incorrect: 5GC does not mandate 2G GSM fallback on slice misconfiguration.",
        },
        "official_citation": "3GPP TS 23.501 §5.15.5.2.1; 3GPP TS 24.501 §5.5.1.2.5",
        "community_trap_warning": "Field & exam trap: Leaving DEFAULTSLICE=NO on all slices in UDM causes clean UEs with empty Configured NSSAI to fail Initial Registration even though the slice exists!",
        "community_key_corrected": True,
        "provenance": "BLUEPRINT_SCENARIO",
        "difficulty": 3,
        "tags": ["UDM", "S-NSSAI", "Default Slice", "Cause #62"],
    },
    {
        "id": "Q020",
        "domain_id": "D1",
        "item_type": "MCQ",
        "stem": "When configuring N4 interconnection between CloudUNC (SMF) and CloudUDG (UPF), which PFCP procedure MUST complete before any `PFCP Session Establishment Request` can be accepted by the UPF?",
        "options": [
            "PFCP Session Modification",
            "PFCP Association Setup",
            "PFCP Node Report",
            "PFCP PFD Management",
        ],
        "correct_indices": [1],
        "explanation_right": "3GPP TS 29.244 §6.2.6 mandates that CP (SMF) and UP (UPF) establish a PFCP Association (`PFCP Association Setup Request/Response`, exchanging Node ID, Recovery Time Stamp, and UP/CP Function Features) before any session-level PFCP messages. Otherwise UPF rejects with Cause 77.",
        "distractor_analysis": {
            "0": "Incorrect: Session Modification updates an existing PDU session.",
            "1": "Correct: PFCP Association Setup establishes the node-level N4 relationship first.",
            "2": "Incorrect: Node Report notifies CP of UPF load/path failures after association exists.",
            "3": "Incorrect: PFD Management downloads Packet Flow Descriptions after association exists.",
        },
        "official_citation": "3GPP TS 29.244 §6.2.6 & §7.4.4 (PFCP Association Setup)",
        "community_trap_warning": "",
        "community_key_corrected": False,
        "provenance": "OFFICIAL_SAMPLE",
        "difficulty": 2,
        "tags": ["PFCP", "N4", "Association Setup", "TS29.244"],
    },
    {
        "id": "Q021",
        "domain_id": "D1",
        "item_type": "MCQ",
        "stem": "On Huawei CloudUNC, which MML command checks whether the local AMF and SMF instances have successfully registered their NFProfiles with the NRF?",
        "options": [
            "DSP PFCPNODE:;",
            "DSP NRFREG:;",
            "DSP DMLNK:;",
            "LST KI:;",
        ],
        "correct_indices": [1],
        "explanation_right": "`DSP NRFREG:;` displays live NRF registration status (REGISTERED / REGISTERING / FAILED), assigned NF Instance ID, and heartbeat status on Huawei CloudUNC/CloudUDM/CloudUPCF.",
        "distractor_analysis": {
            "0": "Incorrect: `DSP PFCPNODE:;` inspects N4 PFCP association status with UPF.",
            "1": "Correct: `DSP NRFREG:;` displays real-time NRF registration state.",
            "2": "Incorrect: `DSP DMLNK:;` inspects Diameter link state.",
            "3": "Incorrect: `LST KI:;` lists subscriber authentication keys on CloudUDM.",
        },
        "official_citation": "Huawei CloudUNC MML Command Reference (DSP NRFREG)",
        "community_trap_warning": "",
        "community_key_corrected": False,
        "provenance": "OFFICIAL_SAMPLE",
        "difficulty": 2,
        "tags": ["MML", "DSP", "NRF", "UNC"],
    },
    {
        "id": "Q022",
        "domain_id": "D1",
        "item_type": "MCQ",
        "stem": "Which 3GPP TS 29.510 parameter inside an `NFProfile` informs the NRF how frequently an NF will send `PATCH` heartbeats before the NRF marks that NF `SUSPENDED`?",
        "options": [
            "T3512",
            "heartBeatTimer",
            "Recovery Time Stamp",
            "Relative AMF Capacity",
        ],
        "correct_indices": [1],
        "explanation_right": "During `NFRegister`, the NF proposes (and NRF confirms/overrides) `heartBeatTimer` (in seconds). If the NRF receives no `PATCH` heartbeat before the timer (+ grace period) expires, it transitions `nfStatus` to `SUSPENDED` and excludes the NF from discovery responses.",
        "distractor_analysis": {
            "0": "Incorrect: T3512 is the UE NAS Periodic Registration Update timer (TS 24.501).",
            "1": "Correct: `heartBeatTimer` governs NRF liveness detection in TS 29.510.",
            "2": "Incorrect: Recovery Time Stamp is a PFCP/GTP restart counter IE, not an NRF heartbeat timer.",
            "3": "Incorrect: Relative AMF Capacity is an NGAP load-balancing weight on N2.",
        },
        "official_citation": "3GPP TS 29.510 §5.2.2.2 & §6.1.6.2.2 (NFProfile.heartBeatTimer)",
        "community_trap_warning": "",
        "community_key_corrected": False,
        "provenance": "OFFICIAL_SAMPLE",
        "difficulty": 2,
        "tags": ["NRF", "heartBeatTimer", "SUSPENDED", "TS29.510"],
    },
    {
        "id": "Q023",
        "domain_id": "D1",
        "item_type": "MCQ",
        "stem": "In a multi-PCF 5G SA network using CloudUPCF and CloudSPS, which SBI service does PCF invoke immediately after creating an SM Policy Association (`N7`) so that an Application Function (e.g., P-CSCF for VoNR) can locate the correct PCF?",
        "options": [
            "Nnssf_NSSelection_Get",
            "Nbsf_Management_Register",
            "Nudm_UECM_Registration",
            "Nausf_UEAuthentication_Authenticate",
        ],
        "correct_indices": [1],
        "explanation_right": "Per 3GPP TS 29.521, PCF registers the session binding `(UE IPv4/IPv6, DNN, S-NSSAI, SUPI) -> PCF FQDN/IP` with the BSF via `Nbsf_Management_Register` (`POST /nbsf-management/v1/pcfBindings`). The AF later queries `Nbsf_Management_Discovery` to route N5/Rx requests to that exact PCF.",
        "distractor_analysis": {
            "0": "Incorrect: Nnssf_NSSelection selects network slices/AMF sets during registration.",
            "1": "Correct: `Nbsf_Management_Register` binds the PDU session IP to the serving PCF in BSF.",
            "2": "Incorrect: Nudm_UECM_Registration registers serving AMF/SMF in UDM.",
            "3": "Incorrect: Nausf_UEAuthentication handles UE 5G-AKA authentication.",
        },
        "official_citation": "3GPP TS 29.521 §5.2.2 (Nbsf_Management_Register); 3GPP TS 23.503 §6.1.1.2",
        "community_trap_warning": "Dump trap: Some outdated 4G-adapted banks claim DRA handles 5G PCF discovery natively without BSF. In 5G SA multi-PCF deployments, BSF (`Nbsf_Management`) is the standardized binding registry.",
        "community_key_corrected": True,
        "provenance": "PUBLIC_WEB_VERIFIED",
        "difficulty": 3,
        "tags": ["BSF", "PCF", "UPCF", "SPS", "VoNR"],
    },
    {
        "id": "Q024",
        "domain_id": "D1",
        "item_type": "MCQ",
        "stem": "During CloudUDG (UPF) commissioning, why is a static or BGP return route on the external N6 router pointing back to `UPF_N6_IP` for the UE IP Pool subnet (`e.g., 100.64.0.0/16`) mandatory?",
        "options": [
            "Without it, N4 PFCP Association Setup cannot complete",
            "Without it, external servers cannot route downlink reply packets back to the UPF for UE-destined flows (unless UPF performs SNAT to UPF_N6_IP)",
            "Without it, gNodeB cannot establish N2 SCTP to AMF",
            "Without it, UDM cannot de-conceal SUCI",
        ],
        "correct_indices": [1],
        "explanation_right": "When UE IP addresses are routed directly (without NAT on UPF), external N6 routers must have a route for the UE IP pool subnet pointing to UDG's N6 interface; otherwise uplink packets exit N6 but downlink return traffic is blackholed.",
        "distractor_analysis": {
            "0": "Incorrect: N4 PFCP uses the N4 VPN/interface between SMF and UPF, independent of N6 routing.",
            "1": "Correct: Bidirectional IP routing across N6 requires external routers to know how to reach the UE pool via UDG N6.",
            "2": "Incorrect: N2 SCTP is between gNodeB and AMF on UNC.",
            "3": "Incorrect: SUCI de-concealment is internal to UDM SIDF.",
        },
        "official_citation": "Huawei CloudUDG Commissioning Guide — N6 Interface & IP Pool Routing",
        "community_trap_warning": "",
        "community_key_corrected": False,
        "provenance": "BLUEPRINT_SCENARIO",
        "difficulty": 2,
        "tags": ["UDG", "N6", "routing", "IP pool"],
    },
    {
        "id": "Q025",
        "domain_id": "D1",
        "item_type": "MCQ",
        "stem": "Which 3GPP security mechanism protects inter-PLMN SBI roaming traffic between the visited PLMN SEPP (vSEPP) and home PLMN SEPP (hSEPP) across the **N32-f** forwarding interface?",
        "options": [
            "Plaintext HTTP/1.1 over GRE tunnel",
            "PRINS (Protocol for N32 Interconnect Security) using JSON Web Encryption / JWS (JOSE) or end-to-end TLS",
            "Diameter IPSec ESP only",
            "GTPv1-U encryption",
        ],
        "correct_indices": [1],
        "explanation_right": "3GPP TS 33.501 §13.1 and TS 29.573 define N32-c (TLS handshake for security capability negotiation & key exchange) and N32-f (application-layer protection using PRINS / JOSE JWE+JWS so IPX intermediaries can inspect/modify only authorized IEs while preserving end-to-end confidentiality/integrity, or end-to-end TLS when no IPX modification is needed).",
        "distractor_analysis": {
            "0": "Incorrect: Plaintext HTTP/1.1 is strictly forbidden on 5GC SBI and N32.",
            "1": "Correct: N32-f uses PRINS (JOSE JWE/JWS) or TLS per TS 29.573 and TS 33.501.",
            "2": "Incorrect: Diameter is 4G S6a roaming, not 5G N32 SBI roaming.",
            "3": "Incorrect: GTP-U is user plane (N9), not SEPP N32 control plane.",
        },
        "official_citation": "3GPP TS 33.501 §13.1; 3GPP TS 29.573 §5 (N32-c / N32-f PRINS)",
        "community_trap_warning": "Dump trap: Candidates confuse N32-c (TLS control handshake) with N32-f (PRINS/JOSE payload protection allowing controlled IPX mediation).",
        "community_key_corrected": True,
        "provenance": "PUBLIC_WEB_VERIFIED",
        "difficulty": 4,
        "tags": ["SEPP", "N32", "PRINS", "roaming", "SPS"],
    },
    {
        "id": "Q026",
        "domain_id": "D1",
        "item_type": "MCQ",
        "stem": "When commissioning Huawei CloudUNC to assign UE IP addresses from an SMF-managed pool, what happens if you set `IPALLOCMODE=\"SMF_POOL\"` in `ADD PNFDNN` but forget to configure the matching IP pool or exceed its address capacity?",
        "options": [
            "UE silently reuses the AMF N2 IP address",
            "SMF rejects PDU Session Establishment with 5GSM Cause #26 (Insufficient resources)",
            "UPF automatically bridges Layer 2 Ethernet frames instead",
            "UDM generates a random public IPv4 address",
        ],
        "correct_indices": [1],
        "explanation_right": "When SMF cannot allocate an IPv4/IPv6 address from the configured pool for a requested DNN, PDU Session Establishment fails and SMF returns **5GSM Cause #26 (Insufficient resources)** (3GPP TS 24.501).",
        "distractor_analysis": {
            "0": "Incorrect: Infrastructure N2 IPs are never assigned to UEs.",
            "1": "Correct: IP pool missing or exhausted triggers 5GSM Cause #26.",
            "2": "Incorrect: PDU session type does not silently downgrade from IPv4 to Ethernet.",
            "3": "Incorrect: UDM only stores static UE IP subscriptions if explicitly configured, never dynamic pools.",
        },
        "official_citation": "3GPP TS 24.501 Annex D (5GSM Cause #26); Huawei CloudUNC MML Guide (ADD PNFDNN)",
        "community_trap_warning": "",
        "community_key_corrected": False,
        "provenance": "BLUEPRINT_SCENARIO",
        "difficulty": 3,
        "tags": ["SMF", "PNFDNN", "IP pool", "Cause #26"],
    },
    {
        "id": "Q027",
        "domain_id": "D1",
        "item_type": "MCQ",
        "stem": "Which 3GPP OAuth 2.0 grant type does an NF Service Consumer use when requesting an access token from NRF (`POST /oauth2/token`) per TS 33.501 §13.4.1?",
        "options": [
            "Authorization Code Grant",
            "Client Credentials Grant (`grant_type=client_credentials`)",
            "Implicit Grant",
            "Resource Owner Password Credentials Grant",
        ],
        "correct_indices": [1],
        "explanation_right": "3GPP TS 33.501 §13.4.1 and TS 29.510 §5.4.2.2 mandate OAuth 2.0 **Client Credentials Grant** (RFC 6749 §4.4) for machine-to-machine NF-to-NF service authorization, issuing a signed JWT (`JWS`) scoped to the target NF type and service names.",
        "distractor_analysis": {
            "0": "Incorrect: Authorization Code Grant requires interactive human browser redirection.",
            "1": "Correct: SBA uses OAuth 2.0 `client_credentials` grant.",
            "2": "Incorrect: Implicit Grant is deprecated and unused in 3GPP SBA.",
            "3": "Incorrect: Password grant is not used between 5GC Network Functions.",
        },
        "official_citation": "3GPP TS 33.501 §13.4.1; 3GPP TS 29.510 §5.4.2.2; RFC 6749 §4.4",
        "community_trap_warning": "",
        "community_key_corrected": False,
        "provenance": "OFFICIAL_SAMPLE",
        "difficulty": 3,
        "tags": ["OAuth2", "NRF", "SBI", "TS33.501"],
    },
    {
        "id": "Q028",
        "domain_id": "D1",
        "item_type": "TRUE_FALSE",
        "stem": "True or False: In Huawei CloudUNC MML, `MOD` commands can modify non-key attributes of an existing object (such as `PNFDNN` or `DMPEER`), whereas changing a primary key field requires removing (`RMV`) and re-adding (`ADD`) the object.",
        "options": ["True", "False"],
        "correct_indices": [0],
        "explanation_right": "True. Across Huawei CloudCore MML (UNC/UDG/UDM/UPCF/SPS), `MOD` updates mutable parameters keyed by the immutable primary identifier (e.g., `DNNNAME`, `PEERNAME`, `IMSI`). Renaming a primary key requires `RMV` (respecting reverse dependencies) followed by `ADD`.",
        "distractor_analysis": {
            "0": "Correct: Primary keys are immutable in `MOD` commands and require `RMV` + `ADD`.",
            "1": "Incorrect: `MOD` cannot alter primary key columns in Huawei MML schemas.",
        },
        "official_citation": "Huawei CloudCore MML Command Conventions (ADD/MOD/RMV/LST/DSP)",
        "community_trap_warning": "",
        "community_key_corrected": False,
        "provenance": "OFFICIAL_SAMPLE",
        "difficulty": 2,
        "tags": ["MML", "MOD", "RMV", "ADD"],
    },
    {
        "id": "Q029",
        "domain_id": "D1",
        "item_type": "MCQ",
        "stem": "What is the functional distinction between `LST` and `DSP` commands in Huawei 5GC MML?",
        "options": [
            "`LST` modifies configuration data while `DSP` deletes it",
            "`LST` queries static configured database records, whereas `DSP` displays dynamic real-time operational/runtime status",
            "`DSP` only works on CloudUDG while `LST` only works on CloudUNC",
            "There is no difference; they are strict aliases",
        ],
        "correct_indices": [1],
        "explanation_right": "In Huawei MML conventions, **LST (List)** queries static configured data stored in the NE database (e.g., `LST IPADDR`, `LST PNFDNN`, `LST DMPEER`), while **DSP (Display)** queries live runtime operational state (e.g., `DSP SCTPLNK`, `DSP PFCPNODE`, `DSP DMLNK`, `DSP CPU`, `DSP USRNUM`).",
        "distractor_analysis": {
            "0": "Incorrect: Neither `LST` nor `DSP` modifies or deletes configuration—both are read-only.",
            "1": "Correct: `LST` = static config DB; `DSP` = live dynamic runtime state.",
            "2": "Incorrect: Both `LST` and `DSP` exist across UNC, UDG, UDM, UPCF, and SPS.",
            "3": "Incorrect: Knowing whether an object is configured (`LST`) vs operationally UP (`DSP`) is vital in commissioning and troubleshooting.",
        },
        "official_citation": "Huawei CloudCore 5GC MML Operations Manual",
        "community_trap_warning": "Classic exam trap: When asked how to verify whether an N4 PFCP link or Diameter link is actually UP/ACTIVE right now, choose `DSP PFCPNODE` / `DSP DMLNK`, NOT `LST`!",
        "community_key_corrected": True,
        "provenance": "PUBLIC_WEB_VERIFIED",
        "difficulty": 2,
        "tags": ["MML", "LST", "DSP", "commissioning"],
    },
    {
        "id": "Q030",
        "domain_id": "D1",
        "item_type": "MCQ",
        "stem": "When commissioning CloudUNC for 4G/5G interworking over the N26 interface, which peer NF does the AMF connect to and which protocol is configured?",
        "options": [
            "SGW-C using PFCP over UDP 8805",
            "MME using GTPv2-C over UDP 2123",
            "HSS using Diameter S6a over SCTP 3868",
            "eNodeB using S1AP over SCTP 36412",
        ],
        "correct_indices": [1],
        "explanation_right": "Per 3GPP TS 23.501 §5.17.2 and TS 29.274, the N26 interface connects **AMF** to **4G MME** using **GTPv2-C** over **UDP port 2123** for idle/connected mobility context transfer and EPS Fallback handover.",
        "distractor_analysis": {
            "0": "Incorrect: SMF connects to UPF via N4 PFCP, not AMF to SGW-C.",
            "1": "Correct: N26 connects AMF <-> MME using GTPv2-C (UDP 2123).",
            "2": "Incorrect: S6a connects MME <-> HSS, not AMF via N26.",
            "3": "Incorrect: eNodeB connects to MME via S1-MME, never directly to AMF.",
        },
        "official_citation": "3GPP TS 23.501 §5.17.2; 3GPP TS 29.274 (GTPv2-C N26)",
        "community_trap_warning": "",
        "community_key_corrected": False,
        "provenance": "OFFICIAL_SAMPLE",
        "difficulty": 2,
        "tags": ["N26", "AMF", "MME", "GTPv2-C"],
    },
    {
        "id": "Q031",
        "domain_id": "D1",
        "item_type": "MCQ",
        "stem": "On Huawei CloudUDM, which internal functional entity is responsible for decrypting a UE's SUCI back into the cleartext SUPI during Initial Registration?",
        "options": [
            "ARPF",
            "SIDF (Subscription Identifier De-concealing Function)",
            "AUSF",
            "NSSF",
        ],
        "correct_indices": [1],
        "explanation_right": "Per 3GPP TS 33.501 §5.2.5, **SIDF** resides within UDM and holds the Home Network Private Key (`ADD HNKEY`) to de-conceal SUCI into SUPI before ARPF looks up the subscriber's authentication vector.",
        "distractor_analysis": {
            "0": "Incorrect: ARPF computes authentication vectors (`RAND`, `AUTN`, `XRES*`, `K_AUSF`) after SIDF reveals the SUPI.",
            "1": "Correct: SIDF performs SUCI-to-SUPI de-concealment.",
            "2": "Incorrect: AUSF computes `HXRES*` and `K_SEAF` and verifies `RES*`, without holding the Home Network Private Key.",
            "3": "Incorrect: NSSF handles network slice selection, not subscriber identity privacy.",
        },
        "official_citation": "3GPP TS 33.501 §5.2.5 & §6.12 (SIDF & SUCI De-concealment)",
        "community_trap_warning": "Dump trap: Many candidates answer AUSF because AUSF receives SUCI from AMF first. AUSF forwards SUCI to UDM, where **SIDF** actually performs the decryption!",
        "community_key_corrected": True,
        "provenance": "PUBLIC_WEB_VERIFIED",
        "difficulty": 3,
        "tags": ["SIDF", "SUCI", "UDM", "TS33.501"],
    },
    {
        "id": "Q032",
        "domain_id": "D1",
        "item_type": "MCQ",
        "stem": "In a Huawei CloudCore Diameter configuration (`ADD DMLNK`), both sides of a TCP/SCTP Diameter link are mistakenly configured with `ROLE=\"CLIENT\"`. What is the immediate result?",
        "options": [
            "Diameter CER/CEA completes twice as fast",
            "Neither side listens passively on port 3868, so transport connection setup fails and `DSP DMLNK` remains DOWN",
            "The link automatically promotes the higher IP address to SERVER",
            "Traffic switches automatically to HTTP/2 SBI",
        ],
        "correct_indices": [1],
        "explanation_right": "In TCP/SCTP transport setup (RFC 6733), one peer must act as Server (passive listen on port 3868) and the other as Client (active connect), or both must support dual client/server election. If both are strictly `CLIENT`-only, TCP SYN / SCTP INIT receives RST/ABORT and the link stays DOWN.",
        "distractor_analysis": {
            "0": "Incorrect: Transport handshake cannot even establish.",
            "1": "Correct: Both sides send active connect requests with no listening socket, leaving `DSP DMLNK` DOWN.",
            "2": "Incorrect: RFC 6733 peer election resolves simultaneous dual-open collisions only when both sides also listen as servers.",
            "3": "Incorrect: Diameter links never auto-convert to HTTP/2.",
        },
        "official_citation": "RFC 6733 §5.6 (Peer State Machine); Huawei CloudSPS MML Reference (ADD DMLNK)",
        "community_trap_warning": "",
        "community_key_corrected": False,
        "provenance": "BLUEPRINT_SCENARIO",
        "difficulty": 3,
        "tags": ["DMLNK", "Diameter", "CLIENT", "SERVER"],
    },
    {
        "id": "Q033",
        "domain_id": "D1",
        "item_type": "MCQ",
        "stem": "When configuring `ADD DMRT` on CloudSPS or CloudUPCF for IMS VoNR/VoLTE policy authorization over Diameter Rx, which standardized 3GPP Diameter Application ID must be specified?",
        "options": [
            "16777251",
            "16777236",
            "16777238",
            "16777216",
        ],
        "correct_indices": [1],
        "explanation_right": "3GPP standardized Diameter Application IDs: **Rx = 16777236** (TS 29.214), **Gx = 16777238** (TS 29.212), **S6a/S6d = 16777251** (TS 29.272), **Cx/Dx = 16777216** (TS 29.229).",
        "distractor_analysis": {
            "0": "Incorrect: 16777251 is S6a/S6d (MME <-> HSS).",
            "1": "Correct: 16777236 is 3GPP Rx (P-CSCF/AF <-> PCRF/UPCF).",
            "2": "Incorrect: 16777238 is 3GPP Gx (PGW-C <-> PCRF).",
            "3": "Incorrect: 16777216 is 3GPP Cx/Dx (I/S-CSCF <-> HSS).",
        },
        "official_citation": "3GPP TS 29.214 §4.2 (Rx Application ID 16777236); IANA Diameter Application IDs",
        "community_trap_warning": "Common exam mix-up: 16777236 (Rx) vs 16777238 (Gx) vs 16777251 (S6a). Remember '6 is Rx, 8 is Gx, 51 is S6a'!",
        "community_key_corrected": True,
        "provenance": "PUBLIC_WEB_VERIFIED",
        "difficulty": 4,
        "tags": ["Diameter", "Rx", "AppID", "UPCF", "SPS"],
    },
    {
        "id": "Q034",
        "domain_id": "D1",
        "item_type": "MCQ",
        "stem": "Which PFCP rule type downloaded by CloudUNC (SMF) to CloudUDG (UPF) during PDU Session Establishment defines the matching criteria (Source Interface, F-TEID, UE IP, QFI, SDF filter) for incoming packets?",
        "options": [
            "FAR (Forwarding Action Rule)",
            "PDR (Packet Detection Rule)",
            "QER (QoS Enforcement Rule)",
            "BAR (Buffering Action Rule)",
        ],
        "correct_indices": [1],
        "explanation_right": "Per 3GPP TS 29.244 §5.2, a **PDR** contains the Packet Detection Information (PDI) used by the UPF to match uplink (`ACCESS`) or downlink (`CORE`) packets, along with Precedence and pointers to associated FAR, QER, and URR IDs.",
        "distractor_analysis": {
            "0": "Incorrect: FAR specifies what forwarding/encapsulation/buffering action to take AFTER a PDR matches.",
            "1": "Correct: PDR performs packet detection/classification.",
            "2": "Incorrect: QER enforces QoS gating, MBR/GBR policing, and QFI marking.",
            "3": "Incorrect: BAR configures downlink buffering parameters for idle UEs.",
        },
        "official_citation": "3GPP TS 29.244 §5.2.1 (Packet Detection Rule)",
        "community_trap_warning": "",
        "community_key_corrected": False,
        "provenance": "OFFICIAL_SAMPLE",
        "difficulty": 2,
        "tags": ["PFCP", "PDR", "UPF", "TS29.244"],
    },
    {
        "id": "Q035",
        "domain_id": "D1",
        "item_type": "MCQ",
        "stem": "In 3GPP TS 29.244, which FAR `Apply Action` flags does the SMF set on the Downlink FAR when a UE transitions from `CM-CONNECTED` to `CM-IDLE` so that arriving downlink data triggers paging?",
        "options": [
            "FORW only",
            "BUFF + NOCP (Buffer and Notify Control Plane)",
            "DROP only",
            "DUPL + FORW",
        ],
        "correct_indices": [1],
        "explanation_right": "When a UE enters `CM-IDLE`, the N3 AN tunnel is released. SMF sends `PFCP Session Modification` changing the Downlink FAR action from `FORW` to `BUFF + NOCP` (referencing a BAR). When downlink packets arrive at UPF, UPF buffers them and sends a `PFCP Session Report Request` (Downlink Data Report) to SMF -> AMF -> gNB Paging.",
        "distractor_analysis": {
            "0": "Incorrect: `FORW` attempts to forward packets into a released N3 GTP-U tunnel.",
            "1": "Correct: `BUFF` + `NOCP` buffers packets and notifies SMF to initiate Network Triggered Service Request (Paging).",
            "2": "Incorrect: `DROP` discards downlink traffic without paging the UE.",
            "3": "Incorrect: `DUPL` is used for Lawful Interception / traffic duplication, not idle-mode paging.",
        },
        "official_citation": "3GPP TS 29.244 §5.2.3 & §8.2.26 (FAR Apply Action); 3GPP TS 23.502 §4.2.3.3",
        "community_trap_warning": "",
        "community_key_corrected": False,
        "provenance": "OFFICIAL_SAMPLE",
        "difficulty": 3,
        "tags": ["PFCP", "FAR", "BUFF", "NOCP", "Paging"],
    },
    {
        "id": "Q036",
        "domain_id": "D1",
        "item_type": "MULTI_SELECT",
        "stem": "During Huawei CloudUNC commissioning of `ADD PNFDNN`, which THREE parameters can be defined directly for a 5G DNN profile? (Select 3)",
        "options": [
            "Allowed PDU Session Type (IPv4, IPv6, IPv4v6, Ethernet, Unstructured)",
            "Allowed SSC Mode (SSC Mode 1, 2, or 3)",
            "UE IP Address Allocation Method / IP Pool reference",
            "gNodeB PCI (Physical Cell Identity)",
            "USIM Home Network Private Key",
        ],
        "correct_indices": [0, 1, 2],
        "explanation_right": "SMF DNN configuration (`ADD PNFDNN`) specifies PDU Session Types, SSC Modes, IP allocation policy/pool, default QoS, and slice mapping.",
        "distractor_analysis": {
            "0": "Correct: PDU Session Type is a core DNN attribute per TS 23.501 §5.6.1.",
            "1": "Correct: SSC Mode (1/2/3) is configured per DNN/slice.",
            "2": "Correct: IP allocation mode (SMF pool, UPF pool, DHCP/RADIUS) is bound at the DNN level.",
            "3": "Incorrect: PCI is an NR radio cell parameter configured on gNodeB.",
            "4": "Incorrect: Home Network Private Key is configured on CloudUDM SIDF (`ADD HNKEY`).",
        },
        "official_citation": "Huawei CloudUNC MML Reference (ADD PNFDNN); 3GPP TS 23.501 §5.6",
        "community_trap_warning": "",
        "community_key_corrected": False,
        "provenance": "OFFICIAL_SAMPLE",
        "difficulty": 2,
        "tags": ["PNFDNN", "PDU Session Type", "SSC Mode", "UNC"],
    },
    {
        "id": "Q037",
        "domain_id": "D1",
        "item_type": "MCQ",
        "stem": "Which standardized 3GPP SST (Slice/Service Type) values represent eMBB, URLLC, MIoT, and V2X respectively per TS 23.501 §5.15.2.2?",
        "options": [
            "eMBB=0, URLLC=1, MIoT=2, V2X=3",
            "eMBB=1, URLLC=2, MIoT=3, V2X=4",
            "eMBB=1, URLLC=3, MIoT=2, V2X=5",
            "eMBB=9, URLLC=1, MIoT=5, V2X=82",
        ],
        "correct_indices": [1],
        "explanation_right": "3GPP TS 23.501 Table 5.15.2.2-1 standardizes SSTs: `1` = eMBB, `2` = URLLC, `3` = MIoT, `4` = V2X, `5` = HMTC (High-Performance Machine-Type Communications), `6` = HDLLC.",
        "distractor_analysis": {
            "0": "Incorrect: SST 0 is reserved/non-standard; standardized values start at 1.",
            "1": "Correct: 1=eMBB, 2=URLLC, 3=MIoT, 4=V2X.",
            "2": "Incorrect: URLLC is 2 and MIoT is 3 (not swapped), and V2X is 4.",
            "3": "Incorrect: 9, 1, 5, 82 are 5QI QoS values, not SST slice types.",
        },
        "official_citation": "3GPP TS 23.501 Table 5.15.2.2-1 (Standardized SST Values)",
        "community_trap_warning": "",
        "community_key_corrected": False,
        "provenance": "OFFICIAL_SAMPLE",
        "difficulty": 1,
        "tags": ["S-NSSAI", "SST", "slicing", "TS23.501"],
    },
    {
        "id": "Q038",
        "domain_id": "D1",
        "item_type": "MCQ",
        "stem": "When provisioning a new subscriber in CloudUDM with `ADD 5GSUB` and `ADD SMDATA`, what is the difference between `Subscribed UE-AMBR` and `Subscribed Session-AMBR`?",
        "options": [
            "UE-AMBR applies to GBR flows while Session-AMBR applies to Non-GBR flows",
            "UE-AMBR caps aggregate Non-GBR bit rate across ALL PDU sessions of the UE (enforced by gNodeB), whereas Session-AMBR caps aggregate Non-GBR bit rate of a SINGLE PDU session (enforced by UPF)",
            "UE-AMBR is enforced by UPF while Session-AMBR is enforced by AMF",
            "They are identical synonyms",
        ],
        "correct_indices": [1],
        "explanation_right": "Per 3GPP TS 23.501 §5.7.2.6, **UE-AMBR** limits total Non-GBR bandwidth across all active PDU sessions of a UE and is enforced by the **NG-RAN (gNodeB)**. **Session-AMBR** limits total Non-GBR bandwidth of a single PDU session and is enforced by the **UPF** (downlink and uplink, plus UE uplink).",
        "distractor_analysis": {
            "0": "Incorrect: Both UE-AMBR and Session-AMBR apply strictly to Non-GBR QoS flows (GBR flows are bounded by GFBR/MFBR).",
            "1": "Correct: UE-AMBR = per-UE across all sessions (enforced at RAN); Session-AMBR = per-PDU-session (enforced at UPF).",
            "2": "Incorrect: AMF never forwards user-plane packets and cannot enforce AMBR; UPF enforces Session-AMBR and gNB enforces UE-AMBR.",
            "3": "Incorrect: They operate at different scopes and enforcement points.",
        },
        "official_citation": "3GPP TS 23.501 §5.7.2.6 (Session-AMBR and UE-AMBR)",
        "community_trap_warning": "High-frequency exam trap: Dumps often claim UPF enforces UE-AMBR. Wrong! Because one UE can have multiple PDU sessions on DIFFERENT UPFs, only the gNodeB sees all sessions together and enforces UE-AMBR!",
        "community_key_corrected": True,
        "provenance": "PUBLIC_WEB_VERIFIED",
        "difficulty": 4,
        "tags": ["UE-AMBR", "Session-AMBR", "QoS", "UDM", "UPF"],
    },
    {
        "id": "Q039",
        "domain_id": "D1",
        "item_type": "MCQ",
        "stem": "Why does Huawei recommend configuring dual-homed SCTP (`IP1` and `IP2` on separate subnets/TOR paths) inside `ADD SCTPHOST` for the N2 interface on CloudUNC?",
        "options": [
            "To double the N2 NGAP encryption key length",
            "To provide seamless transport-layer path failover via SCTP multi-homing without dropping active NGAP associations if one physical path fails",
            "Because NGAP requires IPv4 on IP1 and IPv6 on IP2 simultaneously",
            "To allow UPF GTP-U traffic to traverse N2",
        ],
        "correct_indices": [1],
        "explanation_right": "SCTP (RFC 9260) natively supports multi-homing: an association binds primary and secondary IP paths monitored by SCTP HEARTBEAT chunks. If the primary transport path fails, SCTP switches seamlessly to the secondary path without resetting the NGAP association or dropping UE contexts.",
        "distractor_analysis": {
            "0": "Incorrect: SCTP multi-homing provides transport redundancy, not encryption.",
            "1": "Correct: Multi-homing enables sub-second path failover without tearing down NGAP.",
            "2": "Incorrect: Dual-homed IPs are typically two redundant IPv4 (or two IPv6) paths.",
            "3": "Incorrect: User-plane GTP-U runs over N3 (UDP 2152), never N2 SCTP.",
        },
        "official_citation": "RFC 9260 (SCTP Multi-homing); Huawei CloudUNC N2 Commissioning Guide",
        "community_trap_warning": "",
        "community_key_corrected": False,
        "provenance": "OFFICIAL_SAMPLE",
        "difficulty": 2,
        "tags": ["SCTP", "multihoming", "N2", "UNC"],
    },
    {
        "id": "Q040",
        "domain_id": "D1",
        "item_type": "MCQ",
        "stem": "In Huawei 5GC commissioning, what is the role of the **N35** and **N36** SBI reference points?",
        "options": [
            "N35 connects UDM to UDR; N36 connects PCF to UDR",
            "N35 connects AMF to SMF; N36 connects SMF to UPF",
            "N35 connects gNB to AMF; N36 connects gNB to UPF",
            "N35 connects SEPP to SEPP; N36 connects SCP to NRF",
        ],
        "correct_indices": [0],
        "explanation_right": "Per 3GPP TS 23.501 §4.2.5, **UDR (Unified Data Repository)** exposes `Nudr_DataRepository` over **N35** to UDM (subscription data), **N36** to PCF (policy data), and **N37** to NEF (structured data for exposure).",
        "distractor_analysis": {
            "0": "Correct: N35 = UDM <-> UDR, N36 = PCF <-> UDR (and N37 = NEF <-> UDR).",
            "1": "Incorrect: AMF <-> SMF is N11; SMF <-> UPF is N4.",
            "2": "Incorrect: gNB <-> AMF is N2; gNB <-> UPF is N3.",
            "3": "Incorrect: SEPP <-> SEPP is N32.",
        },
        "official_citation": "3GPP TS 23.501 §4.2.5 (Data Storage Architecture: N35, N36, N37)",
        "community_trap_warning": "Dump trap: N35/N36/N37 are often skipped in quick study guides, causing wrong guesses on UDR interface questions. Remember 35=UDM, 36=PCF, 37=NEF -> UDR.",
        "community_key_corrected": True,
        "provenance": "PUBLIC_WEB_VERIFIED",
        "difficulty": 3,
        "tags": ["UDR", "N35", "N36", "UDM", "PCF"],
    },
    {
        "id": "Q041",
        "domain_id": "D1",
        "item_type": "MCQ",
        "stem": "When commissioning a converged Huawei CloudUNC hosting both AMF and SMF, what happens to the **N11** interface (`Nsmf_PDUSession` / `Namf_Communication`)?",
        "options": [
            "N11 is replaced by Diameter S6a",
            "N11 can run internally between AMF and SMF microservices inside the same UNC (or externally via SBI/SCP to peer UNCs)",
            "N11 is removed from the 5G architecture because AMF directly controls UPF over N4",
            "N11 switches to UDP port 2152",
        ],
        "correct_indices": [1],
        "explanation_right": "When AMF and SMF are co-deployed on CloudUNC, internal microservice communication handles N11 locally with ultra-low latency while still exposing standard HTTP/2 SBI N11 endpoints toward peer AMFs/SMFs or SCP.",
        "distractor_analysis": {
            "0": "Incorrect: Diameter S6a is 4G MME <-> HSS, unrelated to N11.",
            "1": "Correct: Converged CloudUNC supports both local intra-NE N11 and standard external SBI N11.",
            "2": "Incorrect: AMF never speaks N4 PFCP directly to UPF; SMF always controls UPF.",
            "3": "Incorrect: UDP 2152 is user-plane GTP-U (N3/N9).",
        },
        "official_citation": "Huawei CloudUNC Converged Deployment Guide; 3GPP TS 23.501 §4.2.3",
        "community_trap_warning": "",
        "community_key_corrected": False,
        "provenance": "OFFICIAL_SAMPLE",
        "difficulty": 2,
        "tags": ["UNC", "N11", "AMF", "SMF"],
    },
    {
        "id": "Q042",
        "domain_id": "D1",
        "item_type": "MCQ",
        "stem": "Which 3GPP interface connects SMF to the Converged Charging System (CHF) for online/offline 5G SA usage charging?",
        "options": [
            "N40 (Nchf_ConvergedCharging over HTTP/2 SBI)",
            "N14 (Namf_Communication)",
            "N22 (Nnssf_NSSelection)",
            "N12 (Nausf_UEAuthentication)",
        ],
        "correct_indices": [0],
        "explanation_right": "3GPP TS 32.290 & TS 23.501 define **N40** (`Nchf_ConvergedCharging` over HTTP/2 SBI) between SMF (CTF) and CHF for unified online quota reservation and offline CDR reporting, replacing separate 4G Gy (online) and Gz (offline) interfaces.",
        "distractor_analysis": {
            "0": "Correct: N40 is the 5G SBI converged charging interface from SMF to CHF.",
            "1": "Incorrect: N14 is AMF-to-AMF inter-mobility context transfer.",
            "2": "Incorrect: N22 is AMF-to-NSSF slice selection.",
            "3": "Incorrect: N12 is AMF-to-AUSF authentication.",
        },
        "official_citation": "3GPP TS 32.290 §4.2; 3GPP TS 32.255 (5G Data Connectivity Charging — N40)",
        "community_trap_warning": "Dump trap: Some candidates confuse N40 (SMF-CHF) with N4 (SMF-UPF) or Gy (4G PGW-OCS). Remember: N40 = 5G Converged Charging over HTTP/2!",
        "community_key_corrected": True,
        "provenance": "PUBLIC_WEB_VERIFIED",
        "difficulty": 3,
        "tags": ["N40", "CHF", "charging", "SMF"],
    },
    {
        "id": "Q043",
        "domain_id": "D1",
        "item_type": "LABLET",
        "stem": "You are commissioning an enterprise MEC slice (`SST=2, SD=AA0011`) on Huawei CloudUNC. You already ran `ADD PNFNS: NSNAME=\"NS_URLLC_01\", SST=2, SD=\"AA0011\";` and `ADD UPAREA: UPAREANAME=\"UPA_FACTORY\", MCC=\"460\", MNC=\"00\", TAC=\"000201\", UPFNAME=\"UPF_EDGE_01\";`. Which MML command binds DNN `mec.factory` to slice `NS_URLLC_01` with SSC Mode 3 and SMF-managed IP pool `POOL_MEC`?",
        "options": [
            "ADD PNFDNN: DNNNAME=\"mec.factory\", PDUTYPE=\"IPV4\", SSCMODE=\"SSC3\", IPALLOCMODE=\"SMF_POOL\", POOLNAME=\"POOL_MEC\", NSNAME=\"NS_URLLC_01\";",
            "ADD UPAREA: DNNNAME=\"mec.factory\", SSCMODE=\"SSC3\", POOLNAME=\"POOL_MEC\";",
            "ADD PNFNS: DNNNAME=\"mec.factory\", SST=2, SD=\"AA0011\", POOLNAME=\"POOL_MEC\";",
            "ADD KI: DNNNAME=\"mec.factory\", POOLNAME=\"POOL_MEC\";",
        ],
        "correct_indices": [0],
        "explanation_right": "`ADD PNFDNN` is the exact CloudUNC MML command that defines a DNN (`mec.factory`), its PDU Session Type, SSC Mode (`SSC3` for make-before-break MEC continuity), IP allocation mode/pool, and bound Network Slice (`NSNAME`).",
        "distractor_analysis": {
            "0": "Correct: Uses `ADD PNFDNN` with all required DNN, SSC3, IP pool, and NSNAME parameters.",
            "1": "Incorrect: `ADD UPAREA` maps TAI/location to UPF, not DNN parameters.",
            "2": "Incorrect: `ADD PNFNS` only defines the S-NSSAI (SST/SD), not DNN or IP pools.",
            "3": "Incorrect: `ADD KI` is a CloudUDM subscriber key command.",
        },
        "official_citation": "Huawei CloudUNC MML Commissioning Guide (ADD PNFDNN / ADD PNFNS / ADD UPAREA)",
        "community_trap_warning": "",
        "community_key_corrected": False,
        "provenance": "BLUEPRINT_SCENARIO",
        "difficulty": 3,
        "tags": ["MML", "PNFDNN", "MEC", "SSC3", "URLLC"],
    },
    {
        "id": "Q044",
        "domain_id": "D1",
        "item_type": "MCQ",
        "stem": "During CloudUDM commissioning, what is the maximum length of an IMSI-based SUPI (`imsi-<MCC><MNC><MSIN>`) digits portion per 3GPP TS 23.003?",
        "options": [
            "12 digits",
            "15 digits",
            "16 digits",
            "24 digits",
        ],
        "correct_indices": [1],
        "explanation_right": "Per 3GPP TS 23.003 §2.2, an IMSI consists of a 3-digit MCC + 2- or 3-digit MNC + MSIN, totaling **at most 15 decimal digits**.",
        "distractor_analysis": {
            "0": "Incorrect: 12 digits is too short for standard 15-digit IMSIs.",
            "1": "Correct: IMSI is up to 15 digits (MCC 3 + MNC 2/3 + MSIN up to 10/9).",
            "2": "Incorrect: 16 digits is IMEISV (14-digit TAC/SNR + 2-digit SV = 16 digits), not IMSI!",
            "3": "Incorrect: 24 is the bit length of 5G TAC or AMF ID, not IMSI digits.",
        },
        "official_citation": "3GPP TS 23.003 §2.2 (IMSI) & §6.2.2 (IMEISV)",
        "community_trap_warning": "Dump trap: Candidates confuse IMSI max length (15 digits) with PEI/IMEISV length (16 digits)!",
        "community_key_corrected": True,
        "provenance": "PUBLIC_WEB_VERIFIED",
        "difficulty": 2,
        "tags": ["SUPI", "IMSI", "PEI", "TS23.003"],
    },
    {
        "id": "Q045",
        "domain_id": "D1",
        "item_type": "MCQ",
        "stem": "In 5G SA, which NF is responsible for allocating the **5G-GUTI** to a UE upon successful Registration?",
        "options": [
            "UDM",
            "AMF",
            "SMF",
            "AUSF",
        ],
        "correct_indices": [1],
        "explanation_right": "The **AMF** allocates the **5G-GUTI** (`GUAMI + 32-bit 5G-TMSI`) and delivers it encrypted inside `Registration Accept` (or `Configuration Update Command`) to prevent SUCI/SUPI tracking over the air.",
        "distractor_analysis": {
            "0": "Incorrect: UDM stores permanent SUPI/GPSI, never temporary serving 5G-GUTI.",
            "1": "Correct: AMF allocates and refreshes 5G-GUTI.",
            "2": "Incorrect: SMF allocates PDU session parameters (IP address, Session ID), not 5G-GUTI.",
            "3": "Incorrect: AUSF handles authentication only.",
        },
        "official_citation": "3GPP TS 23.501 §5.9.4; 3GPP TS 23.003 §2.10.1 (5G-GUTI)",
        "community_trap_warning": "",
        "community_key_corrected": False,
        "provenance": "OFFICIAL_SAMPLE",
        "difficulty": 1,
        "tags": ["5G-GUTI", "AMF", "Registration"],
    },
    {
        "id": "Q046",
        "domain_id": "D1",
        "item_type": "MCQ",
        "stem": "When commissioning a Huawei CloudUDG UPF with `ADD IPPOOL`, what happens if the same UE IP subnet is simultaneously assigned to two different UPFs in the same N6 routing domain without distinct subnet slicing?",
        "options": [
            "N6 routers suffer asymmetric/ambiguous return routing, causing intermittent downlink packet blackholing across both UPFs",
            "UPFs automatically coordinate IP leases over N3",
            "SMF merges both pools into an anycast tunnel",
            "Nothing; overlapping UE IP pools are recommended for load sharing",
        ],
        "correct_indices": [0],
        "explanation_right": "Each PSA-UPF must own non-overlapping IP pool CIDR blocks advertised to the N6 routing domain (unless performing per-UPF SNAT with unique NAT pools). Overlapping IP pools across two UPFs cause N6 routers to send downlink return packets to the wrong UPF.",
        "distractor_analysis": {
            "0": "Correct: Overlapping UE IP pools break N6 downlink routing back to the correct PSA-UPF.",
            "1": "Incorrect: N3 is strictly between gNodeB and UPF; UPFs do not sync IP leases over N3.",
            "2": "Incorrect: SMF cannot fix overlapping N6 routing prefixes via anycast.",
            "3": "Incorrect: Non-overlapping IP pool planning per UPF is a mandatory HLD/LLD rule.",
        },
        "official_citation": "Huawei CloudUDG IP Planning & Commissioning Guide",
        "community_trap_warning": "",
        "community_key_corrected": False,
        "provenance": "BLUEPRINT_SCENARIO",
        "difficulty": 3,
        "tags": ["UDG", "IPPOOL", "N6", "LLD"],
    },
    {
        "id": "Q047",
        "domain_id": "D1",
        "item_type": "TRUE_FALSE",
        "stem": "True or False: In 3GPP 5G SA, an AMF communicates directly with the UPF over the N4 interface to install user-plane forwarding rules.",
        "options": ["True", "False"],
        "correct_indices": [1],
        "explanation_right": "False. Only the **SMF** communicates with the **UPF** over the **N4 (PFCP)** interface. AMF has zero direct interface to UPF; AMF coordinates session setup with SMF via **N11**.",
        "distractor_analysis": {
            "0": "Incorrect: AMF has no N4 interface.",
            "1": "Correct: SMF exclusively controls UPF via N4.",
        },
        "official_citation": "3GPP TS 23.501 §4.2.3 (Reference Point Representation)",
        "community_trap_warning": "",
        "community_key_corrected": False,
        "provenance": "OFFICIAL_SAMPLE",
        "difficulty": 1,
        "tags": ["AMF", "SMF", "UPF", "N4", "N11"],
    },
    {
        "id": "Q048",
        "domain_id": "D1",
        "item_type": "MCQ",
        "stem": "Which Huawei CloudCore NE handles **N15** (AM Policy & UE Policy Control) and **N7** (SM Policy Control) interfaces in a 5G SA deployment?",
        "options": [
            "CloudUDM",
            "CloudUPCF",
            "CloudUDG",
            "CloudSPS",
        ],
        "correct_indices": [1],
        "explanation_right": "Huawei **CloudUPCF** implements the 3GPP **PCF**, exposing `Npcf_AMPolicyControl` & `Npcf_UEPolicyControl` over **N15** (to AMF) and `Npcf_SMPolicyControl` over **N7** (to SMF), plus `Npcf_PolicyAuthorization` over **N5** (to AF/P-CSCF).",
        "distractor_analysis": {
            "0": "Incorrect: CloudUDM implements UDM/AUSF/UDR (N8, N10, N12, N13).",
            "1": "Correct: CloudUPCF implements PCF (N7, N15, N5, N36).",
            "2": "Incorrect: CloudUDG implements UPF (N3, N4, N6, N9).",
            "3": "Incorrect: CloudSPS implements SCP, SEPP, BSF, and DRA.",
        },
        "official_citation": "Huawei CloudUPCF Product Overview; 3GPP TS 23.501 §6.2.14",
        "community_trap_warning": "",
        "community_key_corrected": False,
        "provenance": "OFFICIAL_SAMPLE",
        "difficulty": 2,
        "tags": ["UPCF", "PCF", "N7", "N15"],
    },
    {
        "id": "Q049",
        "domain_id": "D1",
        "item_type": "MCQ",
        "stem": "During 5GC SBI commissioning with HTTPS/TLS, why is accurate **NTP (Network Time Protocol)** synchronization mandatory across UNC, UDG, UDM, UPCF, and SPS?",
        "options": [
            "Only to make MML command prompts display local time",
            "Because X.509 TLS certificate validity windows, OAuth 2.0 JWT `exp`/`nbf` timestamps, CDR billing records, and multi-NE trace correlation all break on clock skew",
            "Because SCTP packets contain mandatory GPS timestamps",
            "Because GTP-U drops packets if clocks differ by 1 millisecond",
        ],
        "correct_indices": [1],
        "explanation_right": "Clock drift across 5GC NFs breaks **OAuth 2.0 JWT token validation** (`iat`/`nbf`/`exp` claims -> HTTP 401), **TLS certificate validity**, **CHF charging CDR accuracy**, and cross-NE signaling trace correlation in MAE.",
        "distractor_analysis": {
            "0": "Incorrect: NTP is mission-critical for security and billing, far beyond prompt timestamps.",
            "1": "Correct: OAuth2 JWTs, TLS certs, CDRs, and cross-NE trace timestamps depend directly on synchronized NTP.",
            "2": "Incorrect: SCTP headers do not carry mandatory GPS timestamps.",
            "3": "Incorrect: GTP-U forwarding does not drop user packets on 1ms clock differences.",
        },
        "official_citation": "3GPP TS 33.501 §13.4; Huawei CloudCore Commissioning Prerequisites (NTP)",
        "community_trap_warning": "Field & exam favorite: Sudden HTTP 401 `INVALID_TOKEN` across an entire NF right after reboot is frequently caused by NTP clock skew making NRF-issued JWT `nbf`/`exp` timestamps invalid!",
        "community_key_corrected": True,
        "provenance": "BLUEPRINT_SCENARIO",
        "difficulty": 3,
        "tags": ["NTP", "OAuth2", "JWT", "TLS", "commissioning"],
    },
    {
        "id": "Q050",
        "domain_id": "D1",
        "item_type": "MCQ",
        "stem": "When commissioning subscriber data on CloudUDM for a VoNR-capable UE, which DNN and default 5QI MUST be included in `ADD SMDATA` for IMS SIP registration?",
        "options": [
            "DNN=`ims` with Default `5QI=1`",
            "DNN=`ims` with Default `5QI=5`",
            "DNN=`internet` with Default `5QI=1`",
            "DNN=`ims` with Default `5QI=82`",
        ],
        "correct_indices": [1],
        "explanation_right": "IMS SIP signaling always rides on the default QoS flow of the `ims` PDU session using **5QI=5** (Non-GBR, Priority 10, PDB 100ms, PER $10^{-6}$). **5QI=1** (GBR Conversational Voice) is dynamically created ONLY when an active voice call is set up via P-CSCF -> PCF -> SMF!",
        "distractor_analysis": {
            "0": "Incorrect: Never set 5QI=1 as the default QoS flow of DNN `ims`—5QI=1 is a dedicated GBR media flow created per call.",
            "1": "Correct: Default QoS flow for `ims` PDU session is `5QI=5` (IMS Signaling).",
            "2": "Incorrect: Voice signaling uses DNN `ims`, not `internet`, and never defaults to GBR 5QI=1.",
            "3": "Incorrect: 5QI=82 is Delay-Critical GBR for industrial discrete automation.",
        },
        "official_citation": "3GPP TS 23.501 Table 5.7.4-1; GSMA NG.114 (IMS Profile for Voice, Video and Messaging over 5GS)",
        "community_trap_warning": "Notorious dump error: Many dumps answer 5QI=1 for the default IMS PDU session QoS. WRONG! Default IMS flow = 5QI=5 (SIP signaling); dedicated call flow = 5QI=1 (RTP voice).",
        "community_key_corrected": True,
        "provenance": "PUBLIC_WEB_VERIFIED",
        "difficulty": 3,
        "tags": ["VoNR", "IMS", "5QI=5", "UDM", "SMDATA"],
    },
    {
        "id": "Q051",
        "domain_id": "D1",
        "item_type": "MCQ",
        "stem": "Which 3GPP NF service interface is used by the **AMF** to retrieve a subscriber's Access and Mobility Subscription Data (`AMData`) and Subscribed S-NSSAIs from **UDM** over N8?",
        "options": [
            "Nudm_UEAuthentication (Nudm_UEAU)",
            "Nudm_SubscriberDataManagement (Nudm_SDM)",
            "Nudm_EventExposure (Nudm_EE)",
            "Nudm_ParameterProvisioning (Nudm_PP)",
        ],
        "correct_indices": [1],
        "explanation_right": "Per 3GPP TS 29.503 §5.2, **Nudm_SDM** (`Nudm_SubscriberDataManagement`) is invoked by AMF (over N8) and SMF (over N10) to GET subscription datasets (`am-data`, `smf-select-data`, `sm-data`, `nssai`) and subscribe to data change notifications.",
        "distractor_analysis": {
            "0": "Incorrect: `Nudm_UEAU` is invoked by AUSF over N13 for 5G-AKA authentication vectors.",
            "1": "Correct: `Nudm_SDM` retrieves subscriber AM/SM/Slice data.",
            "2": "Incorrect: `Nudm_EE` exposes mobility/roaming events to NEF/AF.",
            "3": "Incorrect: `Nudm_PP` allows external AF/NEF provisioning of UE parameters.",
        },
        "official_citation": "3GPP TS 29.503 §5.2 (Nudm_SDM Service); 3GPP TS 23.502 §4.2.2.2.2",
        "community_trap_warning": "",
        "community_key_corrected": False,
        "provenance": "OFFICIAL_SAMPLE",
        "difficulty": 2,
        "tags": ["N8", "UDM", "Nudm_SDM", "SBI"],
    },
    {
        "id": "Q052",
        "domain_id": "D1",
        "item_type": "MCQ",
        "stem": "What is the purpose of `Nudm_UECM_Registration` invoked by AMF right before `Nudm_SDM_Get` during Initial Registration?",
        "options": [
            "To register the serving AMF Instance ID for that SUPI in UDM so UDM knows which AMF currently serves the UE (and can deregister any old AMF)",
            "To download Milenage Ki directly to the AMF",
            "To create a GTP-U tunnel on UPF",
            "To register the AMF's IP address in NRF",
        ],
        "correct_indices": [0],
        "explanation_right": "`Nudm_UECM` (UE Context Management, TS 29.503 §5.3) registers the current serving AMF (`3gpp-access`) in UDM/UDR. If a previous AMF was registered for that SUPI, UDM sends `Nudm_UECM_DeregistrationNotification` to the old AMF to purge stale UE context.",
        "distractor_analysis": {
            "0": "Correct: Registers serving AMF in UDM and triggers old-AMF deregistration if applicable.",
            "1": "Incorrect: Long-term secret Ki NEVER leaves UDM/ARPF.",
            "2": "Incorrect: GTP-U tunnels are created by SMF/UPF during PDU Session Establishment.",
            "3": "Incorrect: NF registration in NRF uses `Nnrf_NFManagement`, not `Nudm_UECM`.",
        },
        "official_citation": "3GPP TS 29.503 §5.3 (Nudm_UECM); 3GPP TS 23.502 §4.2.2.2.2 Step 14a",
        "community_trap_warning": "",
        "community_key_corrected": False,
        "provenance": "OFFICIAL_SAMPLE",
        "difficulty": 3,
        "tags": ["Nudm_UECM", "AMF", "UDM", "Registration"],
    },
    {
        "id": "Q053",
        "domain_id": "D1",
        "item_type": "MCQ",
        "stem": "When commissioning Huawei CloudUNC for **NRF Redundancy**, what does the `PRIORITY` parameter in `ADD NRFCLIENT` control?",
        "options": [
            "The 5QI QoS priority of user-plane traffic",
            "Which NRF instance is preferred as primary (lowest numerical value = highest priority) vs standby failover target",
            "The Linux nice value of the MML shell",
            "The SCTP stream count on N2",
        ],
        "correct_indices": [1],
        "explanation_right": "In `ADD NRFCLIENT` (and standard 3GPP `NFProfile` priority conventions), a smaller integer `PRIORITY` (e.g., `1` vs `2`) designates the primary NRF; if the primary NRF becomes unreachable or returns 5xx, the NF fails over automatically to the secondary NRF.",
        "distractor_analysis": {
            "0": "Incorrect: 5QI priority is configured in QoS/PCC profiles, not `ADD NRFCLIENT`.",
            "1": "Correct: Lower numerical value indicates higher priority (Primary vs Secondary NRF failover).",
            "2": "Incorrect: Unrelated to OS scheduling.",
            "3": "Incorrect: SCTP stream count belongs to N2 transport, not NRF HTTP/2 clients.",
        },
        "official_citation": "Huawei CloudUNC MML Reference (ADD NRFCLIENT); 3GPP TS 29.510 §6.1.6.2.2",
        "community_trap_warning": "Reminder across 3GPP SBA & Huawei MML: Lower priority integer = HIGHER preference (Priority 1 beats Priority 10, just like 5QI Priority Level and BGP/DNS SRV priority).",
        "community_key_corrected": True,
        "provenance": "PUBLIC_WEB_VERIFIED",
        "difficulty": 2,
        "tags": ["NRF", "NRFCLIENT", "redundancy", "priority"],
    },
    {
        "id": "Q054",
        "domain_id": "D1",
        "item_type": "MCQ",
        "stem": "On Huawei CloudUDG (UPF), which PFCP rule must be provisioned by SMF so the UPF reports consumed bytes and elapsed duration back to SMF for online/offline charging (`N40`)?",
        "options": [
            "BAR (Buffering Action Rule)",
            "URR (Usage Reporting Rule)",
            "QER (QoS Enforcement Rule)",
            "MAR (Multi-Access Rule)",
        ],
        "correct_indices": [1],
        "explanation_right": "Per 3GPP TS 29.244 §5.2.2, a **URR (Usage Reporting Rule)** instructs the UPF what volume/time/event thresholds to measure and when to emit `PFCP Session Report Request` usage reports to SMF (which then updates CHF over N40).",
        "distractor_analysis": {
            "0": "Incorrect: BAR controls idle-mode downlink packet buffering.",
            "1": "Correct: URR controls traffic measurement and usage reporting triggers.",
            "2": "Incorrect: QER controls QoS gating, MBR/GBR, and QFI.",
            "3": "Incorrect: MAR controls ATSSS multi-access steering/splitting/switching (3GPP + Non-3GPP).",
        },
        "official_citation": "3GPP TS 29.244 §5.2.2 (Usage Reporting Rule)",
        "community_trap_warning": "",
        "community_key_corrected": False,
        "provenance": "OFFICIAL_SAMPLE",
        "difficulty": 2,
        "tags": ["PFCP", "URR", "charging", "UDG"],
    },
    {
        "id": "Q055",
        "domain_id": "D1",
        "item_type": "DRAG_DROP",
        "stem": "Select the correct end-to-end commissioning sequence for bringing up a greenfield Huawei 5G SA Core (CloudUNC + CloudUDG + CloudUDM + CloudUPCF) ready for its first commercial PDU Session:",
        "options": [
            "1. Logical IPs & Routes (ADD IPADDR/IPRT) -> 2. NRF/SBI & NF Profiles (ADD NFPROFILE/SBISRV/NRFCLIENT) -> 3. N2 SCTP & TAI/GUAMI + N4 PFCP (ADD SCTPHOST/N4PEER) -> 4. Slice/Area/DNN/IP Pool (ADD PNFNS/UPAREA/PNFDNN/IPPOOL) -> 5. UDM Subscriber & Keys (ADD HNKEY/KI/5GSUB/SMDATA)",
            "1. UDM Subscriber (ADD KI) -> 2. Logical IPs (ADD IPADDR) -> 3. DNN (ADD PNFDNN) -> 4. NRF -> 5. Routes",
            "1. N4 PFCP (ADD N4PEER) -> 2. Logical IPs (ADD IPADDR) -> 3. Slice (ADD PNFNS) -> 4. Routes -> 5. NRF",
            "1. Slice & DNN -> 2. N2 SCTP -> 3. Logical IPs -> 4. UDM Subscriber -> 5. NRF",
        ],
        "correct_indices": [0],
        "explanation_right": "Commissioning always builds from the transport layer upward: IP/Routing -> SBI/NRF registration -> N2 & N4 transport/associations -> Service Data (Slices, UP Areas, DNNs, IP Pools, PCC Rules) -> Subscriber Provisioning & ATP verification.",
        "distractor_analysis": {
            "0": "Correct: Follows strict layer-by-layer dependency order with zero broken references.",
            "1": "Incorrect: Adding subscribers before transport/IP/NRF/DNN leaves no functional network to test and violates transport-first methodology.",
            "2": "Incorrect: `ADD N4PEER` cannot reference `LOCALIPNAME` before `ADD IPADDR` is executed.",
            "3": "Incorrect: `ADD SCTPHOST` cannot execute before logical IPs are created.",
        },
        "official_citation": "Huawei 5G SA Core End-to-End Commissioning Workflow (H35-651 Blueprint D1)",
        "community_trap_warning": "",
        "community_key_corrected": False,
        "provenance": "BLUEPRINT_SCENARIO",
        "difficulty": 3,
        "tags": ["commissioning", "workflow", "MML", "end-to-end"],
    },
    {
        "id": "Q056",
        "domain_id": "D1",
        "item_type": "MCQ",
        "stem": "When provisioning a subscriber on CloudUDM using `ADD KI`, which two standardized 3GPP cryptographic algorithm suites are supported for 5G-AKA Milenage/Next-Gen authentication?",
        "options": [
            "MD5 and DES",
            "Milenage (AES-128 based) and TUAK (Keccak-based)",
            "RC4 and SHA-1",
            "COMP128v1 and A5/1",
        ],
        "correct_indices": [1],
        "explanation_right": "3GPP TS 35.206 (Milenage, based on AES-128) and TS 35.231 (TUAK, based on Keccak permutation supporting 128-bit and 256-bit keys) are the standardized 3GPP 5G-AKA cryptographic algorithm suites.",
        "distractor_analysis": {
            "0": "Incorrect: MD5/DES are obsolete and forbidden in 3GPP AKA.",
            "1": "Correct: Milenage and TUAK are the two standardized 3GPP 5G-AKA algorithms.",
            "2": "Incorrect: RC4/SHA-1 are not 3GPP AKA algorithms.",
            "3": "Incorrect: COMP128v1 and A5/1 are legacy 2G GSM algorithms.",
        },
        "official_citation": "3GPP TS 35.206 (Milenage); 3GPP TS 35.231 (TUAK); 3GPP TS 33.501 §6.1",
        "community_trap_warning": "",
        "community_key_corrected": False,
        "provenance": "OFFICIAL_SAMPLE",
        "difficulty": 2,
        "tags": ["Milenage", "TUAK", "ADD KI", "UDM", "security"],
    },
    {
        "id": "Q057",
        "domain_id": "D1",
        "item_type": "MCQ",
        "stem": "During CloudUNC N2 commissioning, what is the role of the **AMF Set** (identified by `MCC + MNC + AMF Region ID + AMF Set ID`)?",
        "options": [
            "It groups multiple UPFs sharing the same N6 subnet",
            "It groups multiple AMF instances that serve the same Tracking Areas and share UE contexts (via UDSF) for high availability and load balancing",
            "It binds a single UE to a static IPv4 address",
            "It defines the Diameter Realm of CloudSPS",
        ],
        "correct_indices": [1],
        "explanation_right": "Per 3GPP TS 23.501 §5.21.2.2, an **AMF Set** comprises one or more AMF instances serving a given area and slice set; they share a common UDSF state store so if one AMF fails or scales in, another AMF in the same Set seamlessly assumes its UE contexts without re-registration!",
        "distractor_analysis": {
            "0": "Incorrect: UPFs are grouped by UP Area / DNAI, not AMF Set.",
            "1": "Correct: AMF Set provides pooling, context sharing via UDSF, and seamless failover.",
            "2": "Incorrect: UE IPs are managed by SMF/UPF.",
            "3": "Incorrect: Diameter Realm belongs to Diameter peers/SPS.",
        },
        "official_citation": "3GPP TS 23.501 §5.21.2.2 (AMF Set and AMF Region)",
        "community_trap_warning": "",
        "community_key_corrected": False,
        "provenance": "OFFICIAL_SAMPLE",
        "difficulty": 2,
        "tags": ["AMF Set", "UDSF", "HA", "GUAMI"],
    },
    {
        "id": "Q058",
        "domain_id": "D1",
        "item_type": "MCQ",
        "stem": "Which 5G Core interface is used between **AMF** and **NSSF** to obtain the Allowed NSSAI, Candidate AMF Set, and target NRF URI when the initial AMF cannot serve all slices requested by a UE?",
        "options": [
            "N11",
            "N22 (`Nnssf_NSSelection`)",
            "N15",
            "N10",
        ],
        "correct_indices": [1],
        "explanation_right": "3GPP TS 23.501 §4.2.3 and TS 29.531 define **N22** as the reference point between AMF and NSSF, using the `Nnssf_NSSelection` service (`GET /nnssf-nsselection/v2/network-slice-information`).",
        "distractor_analysis": {
            "0": "Incorrect: N11 is AMF <-> SMF.",
            "1": "Correct: N22 is AMF <-> NSSF (`Nnssf_NSSelection`).",
            "2": "Incorrect: N15 is AMF <-> PCF.",
            "3": "Incorrect: N10 is SMF <-> UDM.",
        },
        "official_citation": "3GPP TS 23.501 §4.2.3; 3GPP TS 29.531 §5.2 (Nnssf_NSSelection)",
        "community_trap_warning": "",
        "community_key_corrected": False,
        "provenance": "OFFICIAL_SAMPLE",
        "difficulty": 2,
        "tags": ["N22", "NSSF", "AMF", "slicing"],
    },
    {
        "id": "Q059",
        "domain_id": "D1",
        "item_type": "MCQ",
        "stem": "In Huawei CloudUNC, you want to modify the heartbeat timer of an existing N4 PFCP peer `UPF_EAST_01` from `10` seconds to `5` seconds without deleting the peer. Which MML command verb should you use?",
        "options": [
            "ADD N4PEER",
            "MOD N4PEER",
            "DSP PFCPNODE",
            "RMV N4PEER",
        ],
        "correct_indices": [1],
        "explanation_right": "`MOD N4PEER` modifies mutable non-key parameters (such as `HBTIMER`) on an existing N4 PFCP peer configuration in place.",
        "distractor_analysis": {
            "0": "Incorrect: `ADD N4PEER` fails with duplicate-record error because `UPF_EAST_01` already exists.",
            "1": "Correct: `MOD N4PEER` updates the timer parameter on the existing peer.",
            "2": "Incorrect: `DSP PFCPNODE` is read-only runtime status display.",
            "3": "Incorrect: `RMV N4PEER` deletes the peer and disrupts active sessions.",
        },
        "official_citation": "Huawei CloudUNC MML Command Reference (MOD N4PEER)",
        "community_trap_warning": "",
        "community_key_corrected": False,
        "provenance": "OFFICIAL_SAMPLE",
        "difficulty": 1,
        "tags": ["MML", "MOD", "N4PEER", "PFCP"],
    },
    {
        "id": "Q060",
        "domain_id": "D1",
        "item_type": "MULTI_SELECT",
        "stem": "Which THREE pieces of information are sent by the SMF to the UPF inside a `PFCP Session Establishment Request` during PDU Session setup? (Select 3)",
        "options": [
            "CP F-SEID (Control Plane Fully Qualified Session Endpoint Identifier)",
            "Create PDR (Packet Detection Rule) IEs for Uplink and Downlink traffic",
            "Create FAR (Forwarding Action Rule) and Create QER (QoS Enforcement Rule) IEs",
            "Subscriber's plaintext Milenage Ki key",
            "gNodeB's N2 SCTP port 38412 configuration",
        ],
        "correct_indices": [0, 1, 2],
        "explanation_right": "Per 3GPP TS 29.244 §7.5.2, `PFCP Session Establishment Request` carries Node ID, CP F-SEID, Create PDR, Create FAR, optional Create QER / URR / BAR, and PDN Type (`IPv4`/`IPv6`/`IPv4v6`/`Ethernet`).",
        "distractor_analysis": {
            "0": "Correct: CP F-SEID uniquely identifies the PFCP session on the SMF.",
            "1": "Correct: Create PDR installs UL/DL packet matching rules.",
            "2": "Correct: Create FAR and Create QER define forwarding and QoS enforcement.",
            "3": "Incorrect: Ki never leaves UDM/ARPF.",
            "4": "Incorrect: UPF never touches N2 SCTP.",
        },
        "official_citation": "3GPP TS 29.244 §7.5.2 (PFCP Session Establishment Request)",
        "community_trap_warning": "",
        "community_key_corrected": False,
        "provenance": "OFFICIAL_SAMPLE",
        "difficulty": 2,
        "tags": ["PFCP", "F-SEID", "PDR", "FAR", "QER"],
    },
    {
        "id": "Q061",
        "domain_id": "D1",
        "item_type": "MCQ",
        "stem": "When commissioning a 5G SA roaming interconnect on CloudSPS (SEPP), what is the function of the **N32-c** interface compared to **N32-f**?",
        "options": [
            "N32-c carries user-plane GTP-U roaming packets; N32-f carries SIP voice",
            "N32-c is the TLS control-plane handshake channel between vSEPP and hSEPP to negotiate N32-f security parameters, cipher suites, and protection policies",
            "N32-c connects AMF to gNodeB; N32-f connects SMF to UPF",
            "N32-c is used only for 4G Diameter S6a roaming",
        ],
        "correct_indices": [1],
        "explanation_right": "Per 3GPP TS 29.573 §5, **N32-c** (`N32 Handshake` over mutual TLS) establishes the N32-f context ID, security capability (PRINS vs TLS), IPX protection policy, and key material before **N32-f** forwards actual inter-PLMN SBI HTTP/2 traffic.",
        "distractor_analysis": {
            "0": "Incorrect: User-plane roaming traffic traverses N9 (GTP-U), never N32.",
            "1": "Correct: N32-c is the control/negotiation handshake channel for N32-f forwarding.",
            "2": "Incorrect: gNB-AMF is N2; SMF-UPF is N4.",
            "3": "Incorrect: 4G Diameter roaming uses S6a/S8 via DRA/DEA, not N32.",
        },
        "official_citation": "3GPP TS 29.573 §5.2 (N32-c Handshake Procedure)",
        "community_trap_warning": "",
        "community_key_corrected": False,
        "provenance": "OFFICIAL_SAMPLE",
        "difficulty": 3,
        "tags": ["SEPP", "N32-c", "N32-f", "SPS", "roaming"],
    },
    {
        "id": "Q062",
        "domain_id": "D1",
        "item_type": "MCQ",
        "stem": "During PDU Session Establishment for an IPv4v6 or IPv6-only DNN configured via `ADD PNFDNN`, how does the UE receive its **IPv6 prefix** in 3GPP 5GS?",
        "options": [
            "The SMF sends a full 128-bit static IPv6 address inside NGAP Initial Context Setup Request only",
            "SMF allocates an IPv6 Interface Identifier in `PDU Session Establishment Accept`, and after user plane is up, SMF/UPF sends an **ICMPv6 Router Advertisement (RA)** containing the `/64` IPv6 prefix over the user plane",
            "UDM pushes the IPv6 prefix via SMS",
            "AMF assigns the IPv6 prefix via SCTP",
        ],
        "correct_indices": [1],
        "explanation_right": "Per 3GPP TS 23.501 §5.8.2.2.1 and TS 23.502 §4.3.2.2.1, for IPv6 SLAAC in 5GS: SMF sends the 64-bit link-local Interface Identifier in NAS `PDU Session Establishment Accept`, then after the N3 user plane is established, UE sends Router Solicitation (or SMF initiates unsolicited) and SMF/UPF replies with **ICMPv6 Router Advertisement (RA)** carrying the `/64` IPv6 prefix!",
        "distractor_analysis": {
            "0": "Incorrect: NAS PDU Session Establishment Accept carries the 64-bit IID, not the full `/64` prefix for SLAAC.",
            "1": "Correct: Standard 3GPP IPv6 stateless autoconfiguration delivers the `/64` prefix via ICMPv6 RA over the user plane.",
            "2": "Incorrect: SMS is never used for IPv6 address assignment.",
            "3": "Incorrect: AMF does not assign UE IP addresses.",
        },
        "official_citation": "3GPP TS 23.501 §5.8.2.2.1 (IPv6 Prefix Allocation via Router Advertisement)",
        "community_trap_warning": "Classic field & exam trap: If UE gets IPv4 successfully on an `IPv4v6` DNN but has NO IPv6 address, check whether UPF/SMF is forwarding ICMPv6 RS/RA (N4 PDR for ICMPv6)!",
        "community_key_corrected": True,
        "provenance": "PUBLIC_WEB_VERIFIED",
        "difficulty": 4,
        "tags": ["IPv6", "SLAAC", "RA", "PDU Session", "SMF"],
    },
    {
        "id": "Q063",
        "domain_id": "D1",
        "item_type": "MCQ",
        "stem": "On Huawei CloudUNC, what does the `WORKMODE=\"LOADSHARE\"` parameter in `ADD DMLKS` accomplish when two Diameter links (`LNK_A` and `LNK_B`) are bound to that Link Set?",
        "options": [
            "It keeps `LNK_B` permanently shut down until an engineer manually activates it",
            "It distributes active Diameter transactions across both active links simultaneously and automatically shifts 100% traffic to the surviving link on failure",
            "It sends every Diameter message in duplicate over both links",
            "It restricts the link set to IPv6 only",
        ],
        "correct_indices": [1],
        "explanation_right": "`WORKMODE=\"LOADSHARE\"` enables active-active load sharing across all healthy `DMLNK` members of the `DMLKS` with automatic failover; `ACTIVE_STANDBY` uses only the primary link until failure.",
        "distractor_analysis": {
            "0": "Incorrect: That describes manual standby, not `LOADSHARE`.",
            "1": "Correct: Active-active load sharing with automatic failover on single link failure.",
            "2": "Incorrect: Diameter transactions are load-balanced per session/message, not duplicated.",
            "3": "Incorrect: Unrelated to IP version.",
        },
        "official_citation": "Huawei CloudSPS / CloudUNC MML Reference (ADD DMLKS)",
        "community_trap_warning": "",
        "community_key_corrected": False,
        "provenance": "OFFICIAL_SAMPLE",
        "difficulty": 2,
        "tags": ["DMLKS", "LOADSHARE", "Diameter", "HA"],
    },
    {
        "id": "Q064",
        "domain_id": "D1",
        "item_type": "MCQ",
        "stem": "Which 3GPP parameter distinguishes **Local Breakout (LBO)** roaming from **Home-Routed (HR)** roaming during 5G SA PDU Session commissioning?",
        "options": [
            "In Home-Routed roaming, a V-SMF in VPLMN connects via N16 to an H-SMF in HPLMN and V-UPF tunnels user data over N9 to H-UPF; in LBO, V-SMF selects a local V-UPF with N6 breakout directly in VPLMN",
            "In Home-Routed roaming, AMF resides in the HPLMN",
            "In Local Breakout roaming, UDM resides in the VPLMN",
            "LBO is only possible on 4G EPC and not supported in 5G SA",
        ],
        "correct_indices": [0],
        "explanation_right": "Per 3GPP TS 23.501 §4.2.4, **Home-Routed (HR)** uses V-SMF <-> H-SMF over **N16** (via vSEPP/hSEPP N32) and V-UPF <-> H-UPF over **N9** so traffic exits N6 in the home network. **Local Breakout (LBO)** terminates N6 directly at V-UPF in the visited network (no H-SMF/N9).",
        "distractor_analysis": {
            "0": "Correct: HR uses N16 (V-SMF to H-SMF) and N9 (V-UPF to H-UPF); LBO breaks out locally at V-UPF N6.",
            "1": "Incorrect: AMF always resides in the visited PLMN serving the gNodeB.",
            "2": "Incorrect: UDM always resides in the home PLMN.",
            "3": "Incorrect: Both HR and LBO are fully standardized in 5G SA (TS 23.501 §4.2.4).",
        },
        "official_citation": "3GPP TS 23.501 §4.2.4 (Roaming Architectures — HR vs LBO)",
        "community_trap_warning": "Common exam mix-up: N16 is V-SMF <-> H-SMF control plane, while N9 is V-UPF <-> H-UPF (or I-UPF <-> PSA-UPF) user plane GTP-U!",
        "community_key_corrected": True,
        "provenance": "PUBLIC_WEB_VERIFIED",
        "difficulty": 3,
        "tags": ["roaming", "HR", "LBO", "N16", "N9"],
    },
    {
        "id": "Q065",
        "domain_id": "D1",
        "item_type": "MCQ",
        "stem": "When commissioning **N9** between an Intermediate UPF (`I-UPF`) and a PDU Session Anchor UPF (`PSA-UPF`) on Huawei CloudUDG, which user-plane encapsulation protocol runs on N9?",
        "options": [
            "PFCP over UDP 8805",
            "GTPv1-U over UDP 2152",
            "HTTP/2 over TCP 8443",
            "NGAP over SCTP 38412",
        ],
        "correct_indices": [1],
        "explanation_right": "Both **N3** (gNodeB <-> UPF) and **N9** (UPF <-> UPF, e.g., I-UPF/UL-CL <-> PSA-UPF or V-UPF <-> H-UPF) use **GTPv1-U** over **UDP port 2152** (3GPP TS 29.281).",
        "distractor_analysis": {
            "0": "Incorrect: PFCP runs on N4 (SMF <-> UPF).",
            "1": "Correct: N9 uses GTPv1-U over UDP 2152.",
            "2": "Incorrect: HTTP/2 runs on Control Plane SBI.",
            "3": "Incorrect: NGAP runs on N2 (gNB <-> AMF).",
        },
        "official_citation": "3GPP TS 23.501 §8.3.1; 3GPP TS 29.281 (GTP-U on N3 and N9)",
        "community_trap_warning": "",
        "community_key_corrected": False,
        "provenance": "OFFICIAL_SAMPLE",
        "difficulty": 2,
        "tags": ["N9", "GTP-U", "I-UPF", "PSA-UPF", "UDG"],
    },
    {
        "id": "Q066",
        "domain_id": "D1",
        "item_type": "LABLET",
        "stem": "A newly commissioned gNodeB (`10.20.1.50`) fails to establish N2 with CloudUNC (`AMF_N2_IP1 = 10.10.2.10`). Running `DSP SCTPLNK:;` returns `STATE=DOWN (COOKIE-WAIT)`. Running `LST IPRT:;` shows routes only for `VPN_N4` and `VPN_SBI`, with NO route in `VPN_N2` for `10.20.0.0/16` via gateway `10.10.2.1`. Which exact MML command restores N2 reachability?",
        "options": [
            "ADD IPRT: VPNNAME=\"VPN_N2\", DSTIP=\"10.20.0.0\", DSTMASK=\"255.255.0.0\", NEXTHOP=\"10.10.2.1\";",
            "ADD IPADDR: IPNAME=\"GNB_IP\", VPNNAME=\"VPN_N2\", IPADDR=\"10.20.1.50\", MASK=\"255.255.0.0\";",
            "ADD N4PEER: PEERNAME=\"GNB_001\", PEERIP=\"10.20.1.50\", PEERPORT=38412;",
            "MOD GUAMI: MCC=\"460\", MNC=\"00\";",
        ],
        "correct_indices": [0],
        "explanation_right": "SCTP `COOKIE-WAIT` means SCTP INIT packets cannot reach the peer or return replies due to missing Layer-3 routing in `VPN_N2`. Adding the static route for `10.20.0.0/16` via `10.10.2.1` inside `VPN_N2` resolves L3 reachability so SCTP establishes.",
        "distractor_analysis": {
            "0": "Correct: Adds the missing destination route in the exact N2 VPN instance.",
            "1": "Incorrect: Never add the remote gNodeB's IP as a local IP on UNC!",
            "2": "Incorrect: `ADD N4PEER` is for PFCP to UPF, not N2 NGAP to gNodeB.",
            "3": "Incorrect: GUAMI is an NGAP application IE, irrelevant while SCTP is stuck in COOKIE-WAIT.",
        },
        "official_citation": "Huawei CloudUNC Transport Commissioning & Troubleshooting Guide (ADD IPRT / DSP SCTPLNK)",
        "community_trap_warning": "",
        "community_key_corrected": False,
        "provenance": "BLUEPRINT_SCENARIO",
        "difficulty": 3,
        "tags": ["MML", "IPRT", "SCTP", "N2", "VPN"],
    },
    {
        "id": "Q067",
        "domain_id": "D1",
        "item_type": "MCQ",
        "stem": "In 5G SA, what is a **DNAI (Data Network Access Identifier)** configured on CloudUNC SMF (`ADD UPAREA` / UPF profile) and CloudUPCF?",
        "options": [
            "The subscriber's international phone number",
            "An identifier of a user-plane access point to one or more Data Networks (DNs) where MEC/edge applications are deployed",
            "The gNodeB's physical antenna sector ID",
            "The NRF's OAuth 2.0 signing key",
        ],
        "correct_indices": [1],
        "explanation_right": "Per 3GPP TS 23.501 §5.6.7, a **DNAI** identifies a specific user-plane access location to a Data Network (e.g., `DNAI_SH_EDGE01`). AF/PCF influences SMF traffic routing by supplying DNAIs so SMF inserts a local UL CL / Edge PSA-UPF serving that DNAI.",
        "distractor_analysis": {
            "0": "Incorrect: The subscriber's phone number is GPSI (MSISDN).",
            "1": "Correct: DNAI identifies the user-plane DN access point for MEC/AF traffic routing.",
            "2": "Incorrect: Antenna sectors use NR Cell Identity (NCI), not DNAI.",
            "3": "Incorrect: Unrelated to OAuth 2.0 keys.",
        },
        "official_citation": "3GPP TS 23.501 §5.6.7 (AF Influence on Traffic Routing & DNAI)",
        "community_trap_warning": "",
        "community_key_corrected": False,
        "provenance": "OFFICIAL_SAMPLE",
        "difficulty": 3,
        "tags": ["DNAI", "MEC", "UPF", "AF", "SMF"],
    },
    {
        "id": "Q068",
        "domain_id": "D1",
        "item_type": "MCQ",
        "stem": "When commissioning **URSP (UE Route Selection Policy)** rules on CloudUPCF (PCF), which reference point delivers URSP rules transparently to the UE?",
        "options": [
            "PCF -> AMF over N15 (`Npcf_UEPolicyControl`), then AMF -> UE inside NAS `DL NAS Transport` over N1",
            "PCF -> UPF directly over N4",
            "PCF -> gNodeB directly over N2",
            "UDM -> UE directly over N8",
        ],
        "correct_indices": [0],
        "explanation_right": "Per 3GPP TS 23.503 §6.6.2, PCF sends UE Policy Containers (containing URSP rules that map apps/FQDNs/OS-App-IDs to specific S-NSSAIs, DNNs, and SSC modes) to AMF via **N15 (`Npcf_UEPolicyControl`)**, and AMF transparently relays them to the UE over **N1 NAS**.",
        "distractor_analysis": {
            "0": "Correct: PCF -> AMF (N15) -> UE (N1 NAS transparent container).",
            "1": "Incorrect: PCF has no direct N4 interface to UPF.",
            "2": "Incorrect: PCF has no direct N2 interface to gNodeB.",
            "3": "Incorrect: UDM does not deliver dynamic URSP containers directly over N8.",
        },
        "official_citation": "3GPP TS 23.503 §6.6.2; 3GPP TS 23.502 §4.2.4.3 (UE Configuration Update for Transparent UE Policy Delivery)",
        "community_trap_warning": "High-value exam distinction: AM Policy & UE Policy (URSP) both traverse N15 (PCF<->AMF), while SM Policy (PCC rules) traverses N7 (PCF<->SMF)!",
        "community_key_corrected": True,
        "provenance": "PUBLIC_WEB_VERIFIED",
        "difficulty": 4,
        "tags": ["URSP", "PCF", "UPCF", "N15", "slicing"],
    },
    {
        "id": "Q069",
        "domain_id": "D1",
        "item_type": "MCQ",
        "stem": "Which HTTP/2 framing feature (RFC 9113) makes 5G SA SBI vastly more efficient than legacy HTTP/1.1 REST?",
        "options": [
            "Plaintext ASCII headers sent over a fresh TCP handshake per request",
            "Binary framing, HPACK header compression, and full-duplex multiplexing of concurrent SBI streams over a single persistent TCP/TLS connection",
            "Mandatory UDP transport instead of TCP",
            "Elimination of JSON payloads in favor of ASN.1 BER",
        ],
        "correct_indices": [1],
        "explanation_right": "HTTP/2 (RFC 7540 / RFC 9113) mandated by 3GPP TS 29.500 uses binary framing, **HPACK** header compression, and multiplexed concurrent streams over a single long-lived TCP+TLS connection, eliminating HTTP/1.1 head-of-line blocking and repeated TLS handshake latency.",
        "distractor_analysis": {
            "0": "Incorrect: Plaintext ASCII headers per new connection is legacy HTTP/1.0/1.1.",
            "1": "Correct: Binary framing, HPACK, and stream multiplexing over persistent TCP/TLS.",
            "2": "Incorrect: HTTP/2 runs over TCP (HTTP/3 uses QUIC/UDP, not yet mandatory in R15/R16 SBI).",
            "3": "Incorrect: 5GC SBI uses JSON (and multipart JSON+binary N1/N2 payloads), not ASN.1 BER.",
        },
        "official_citation": "3GPP TS 29.500 §5.2; RFC 9113 (HTTP/2)",
        "community_trap_warning": "",
        "community_key_corrected": False,
        "provenance": "OFFICIAL_SAMPLE",
        "difficulty": 2,
        "tags": ["HTTP2", "SBI", "HPACK", "TS29.500"],
    },
    {
        "id": "Q070",
        "domain_id": "D1",
        "item_type": "TRUE_FALSE",
        "stem": "True or False: In a 5G SA Core, the **UDM** always stores subscriber data directly on local disk inside every stateless UDM front-end pod without using a UDR.",
        "options": ["True", "False"],
        "correct_indices": [1],
        "explanation_right": "False. In 3GPP R15/R16 cloud-native architecture (and Huawei CloudUDM + CloudUSM/UDR), **UDM** is a stateless application front-end that reads/writes structured subscription data stored persistently in the **UDR** via the **N35 (`Nudr_DataRepository`)** interface.",
        "distractor_analysis": {
            "0": "Incorrect: Storing persistent subscriber state on ephemeral stateless UDM pods violates 3GPP compute/storage separation.",
            "1": "Correct: UDM accesses persistent subscription data in UDR over N35.",
        },
        "official_citation": "3GPP TS 23.501 §4.2.5 (UDM/UDR Separation over N35)",
        "community_trap_warning": "",
        "community_key_corrected": False,
        "provenance": "OFFICIAL_SAMPLE",
        "difficulty": 2,
        "tags": ["UDM", "UDR", "N35", "cloud-native"],
    },
    {
        "id": "Q071",
        "domain_id": "D1",
        "item_type": "MCQ",
        "stem": "When commissioning **N4 PFCP** on CloudUNC and CloudUDG, what is the purpose of the `Recovery Time Stamp` IE exchanged in `PFCP Association Setup` and `PFCP Heartbeat`?",
        "options": [
            "To synchronize the UE's wall clock",
            "To detect peer node restarts so the surviving node immediately cleans up stale PFCP sessions orphaned by the restarted peer",
            "To measure N3 GTP-U latency in microseconds",
            "To encrypt PDR rules on N4",
        ],
        "correct_indices": [1],
        "explanation_right": "Per 3GPP TS 29.244 §6.2.6 & §8.2.18, `Recovery Time Stamp` records the UTC NTP seconds when the SMF or UPF process last started. If a peer observes a newer Recovery Time Stamp in a Heartbeat Response or Association Setup, it knows the remote node restarted and purges stale session contexts cleanly.",
        "distractor_analysis": {
            "0": "Incorrect: UE clock sync uses NITZ/NAS GMM Information, not PFCP.",
            "1": "Correct: Detects peer restarts and triggers stale PFCP session cleanup (restoration procedure).",
            "2": "Incorrect: It is a boot timestamp (seconds since 1900), not a latency probe.",
            "3": "Incorrect: PFCP has no encryption tied to Recovery Time Stamp.",
        },
        "official_citation": "3GPP TS 29.244 §8.2.18; 3GPP TS 23.007 (Restoration Procedures)",
        "community_trap_warning": "",
        "community_key_corrected": False,
        "provenance": "OFFICIAL_SAMPLE",
        "difficulty": 3,
        "tags": ["PFCP", "Recovery Time Stamp", "restoration", "N4"],
    },
    {
        "id": "Q072",
        "domain_id": "D1",
        "item_type": "MCQ",
        "stem": "During 5GC acceptance testing (ATP), an engineer wants to verify the real-time count of currently registered 5G SA UEs on CloudUNC and active PDU sessions on CloudUDG. Which pair of MML commands should be executed?",
        "options": [
            "`LST KI` on UNC and `LST IPADDR` on UDG",
            "`DSP USRNUM` on UNC and `DSP SESSION` on UDG",
            "`ADD UPAREA` on UNC and `ADD IPPOOL` on UDG",
            "`RMV DMLNK` on UNC and `LST VER` on UDG",
        ],
        "correct_indices": [1],
        "explanation_right": "`DSP USRNUM:;` displays live attached/registered UE counts on CloudUNC (AMF), and `DSP SESSION:;` displays live active PDU sessions on CloudUDG (UPF) and UNC (SMF).",
        "distractor_analysis": {
            "0": "Incorrect: `LST KI` is static subscriber keys on UDM, and `LST IPADDR` only lists configured IPs.",
            "1": "Correct: `DSP USRNUM` and `DSP SESSION` show live runtime subscriber and session counts.",
            "2": "Incorrect: `ADD` commands create configuration rather than verifying live ATP counters.",
            "3": "Incorrect: `RMV DMLNK` deletes a Diameter link.",
        },
        "official_citation": "Huawei 5G SA Acceptance Test Guide (DSP USRNUM / DSP SESSION)",
        "community_trap_warning": "",
        "community_key_corrected": False,
        "provenance": "OFFICIAL_SAMPLE",
        "difficulty": 2,
        "tags": ["ATP", "DSP USRNUM", "DSP SESSION", "UNC", "UDG"],
    },
    {
        "id": "Q073",
        "domain_id": "D1",
        "item_type": "MCQ",
        "stem": "Which 5G PDU Session Type configured in `ADD PNFDNN` supports transmitting raw Layer-2 Ethernet frames end-to-end across 5GS for industrial IoT / Time-Sensitive Networking (TSN)?",
        "options": [
            "IPv4v6",
            "Ethernet",
            "Unstructured",
            "Point-to-Point IPv4",
        ],
        "correct_indices": [1],
        "explanation_right": "3GPP TS 23.501 §5.6.10.2 defines the **Ethernet** PDU Session Type (introduced in 5G SA—not available in 4G EPC!) enabling native Layer-2 switching, MAC learning on UPF, VLANs, and IEEE 802.1 TSN integration for smart factories.",
        "distractor_analysis": {
            "0": "Incorrect: IPv4v6 carries Layer-3 IP packets only.",
            "1": "Correct: Ethernet PDU Session Type carries native L2 Ethernet frames.",
            "2": "Incorrect: Unstructured carries opaque non-IP byte payloads (e.g., CIoT via NEF), not L2 Ethernet frames.",
            "3": "Incorrect: IPv4 is Layer-3 only.",
        },
        "official_citation": "3GPP TS 23.501 §5.6.10.2 (Ethernet PDU Session Type)",
        "community_trap_warning": "",
        "community_key_corrected": False,
        "provenance": "OFFICIAL_SAMPLE",
        "difficulty": 2,
        "tags": ["Ethernet", "PDU Session Type", "TSN", "PNFDNN"],
    },
    {
        "id": "Q074",
        "domain_id": "D1",
        "item_type": "MCQ",
        "stem": "In 3GPP TS 29.510 `Nnrf_NFDiscovery`, which query parameters are **mandatory** in every `GET /nnrf-disc/v1/nf-instances` request?",
        "options": [
            "`target-nf-type` and `requester-nf-type`",
            "`supi` and `gpsi`",
            "`dnn` and `tai`",
            "`peering-ip` and `sctp-port`",
        ],
        "correct_indices": [0],
        "explanation_right": "Per 3GPP TS 29.510 Table 6.2.3.2.3.1-1, `target-nf-type` and `requester-nf-type` are the two mandatory query parameters on `Nnrf_NFDiscovery`. Filters like `snssais`, `dnn`, `tai`, `supi`, and `routing-indicator` are optional/conditional.",
        "distractor_analysis": {
            "0": "Correct: `target-nf-type` and `requester-nf-type` are mandatory in every NRF discovery GET.",
            "1": "Incorrect: `supi` is optional and `gpsi` is optional.",
            "2": "Incorrect: `dnn` and `tai` are optional discovery filters (e.g., for SMF/UPF selection).",
            "3": "Incorrect: Neither is a valid 3GPP TS 29.510 query parameter.",
        },
        "official_citation": "3GPP TS 29.510 Table 6.2.3.2.3.1-1 (Nnrf_NFDiscovery Query Parameters)",
        "community_trap_warning": "Deep TS 29.510 detail often missed in generic dumps: ONLY `target-nf-type` and `requester-nf-type` are mandatory on every NRF Discovery query.",
        "community_key_corrected": True,
        "provenance": "PUBLIC_WEB_VERIFIED",
        "difficulty": 4,
        "tags": ["NRF", "NFDiscovery", "TS29.510", "SBI"],
    },
    {
        "id": "Q075",
        "domain_id": "D1",
        "item_type": "MCQ",
        "stem": "What is the role of the **Routing Indicator** (1–4 decimal digits inside a UE's SUCI) during CloudUNC -> AUSF/UDM commissioning in a multi-UDM network?",
        "options": [
            "It specifies the UPF's N6 BGP AS number",
            "It allows AMF/NRF to select the exact AUSF and UDM/SIDF group holding the matching Home Network Private Key BEFORE the SUCI is decrypted",
            "It selects the gNodeB's MIMO transmission mode",
            "It encodes the UE's requested 5QI value",
        ],
        "correct_indices": [1],
        "explanation_right": "Because the MSIN inside SUCI is encrypted until it reaches SIDF on UDM, the cleartext **Routing Indicator** field inside SUCI (TS 23.003 §2.2B) enables AMF/NRF/SCP to route `Nausf_UEAuthentication` and `Nudm_UEAU` to the right UDM/AUSF partition that owns that subscriber's keys!",
        "distractor_analysis": {
            "0": "Incorrect: Unrelated to BGP or N6.",
            "1": "Correct: Routing Indicator enables cleartext pre-decryption routing to the correct AUSF/UDM group.",
            "2": "Incorrect: Unrelated to radio MIMO.",
            "3": "Incorrect: Unrelated to 5QI.",
        },
        "official_citation": "3GPP TS 23.003 §2.2B (SUCI Format & Routing Indicator); 3GPP TS 29.510",
        "community_trap_warning": "Subtle commissioning trap: If a multi-UDM pool segments subscribers by Routing Indicator (`0001` vs `0002`) and NRF lacks the `routingIndicators` attribute in UDM's NFProfile, discovery fails before SUCI decryption!",
        "community_key_corrected": True,
        "provenance": "BLUEPRINT_SCENARIO",
        "difficulty": 4,
        "tags": ["SUCI", "Routing Indicator", "UDM", "NRF"],
    },
]


QUESTIONS.extend([
    # ===================== DOMAIN D2 (20% -> 25 questions: Q076-Q100) =====================
    {
        "id": "Q076",
        "domain_id": "D2",
        "item_type": "LABLET",
        "stem": "A single VIP 5G SA subscriber fails Initial Registration immediately after `Authentication Request`. The N1 NAS trace on CloudUNC shows the UE returning `Authentication Failure` with **5GMM Cause #20 (`MAC failure`)**. Other UEs on the same gNodeB register normally. What is the root cause and remediation?",
        "options": [
            "The USIM's SQN is slightly ahead of UDM; wait for automatic AUTS resync",
            "The subscriber's `Ki` or `OPc` provisioned on CloudUDM (`ADD KI`) mismatches the physical USIM card; verify and correct via `MOD KI` on CloudUDM",
            "The gNodeB N2 SCTP port is blocked by a firewall",
            "The UPF IP pool on CloudUDG is exhausted",
        ],
        "correct_indices": [1],
        "explanation_right": "Per 3GPP TS 24.501 §5.4.1.3.4, the UE checks MAC inside AUTN first. **5GMM Cause #20 (MAC failure)** definitively proves a cryptographic key mismatch (`Ki`, `OP/OPc`, or algorithm Milenage vs TUAK) between USIM and CloudUDM ARPF. Fixing `MOD KI` on CloudUDM resolves the issue.",
        "distractor_analysis": {
            "0": "Incorrect: SQN mismatch triggers **Cause #21 (Synch failure)** carrying AUTS, NOT Cause #20.",
            "1": "Correct: Cause #20 (MAC failure) = wrong Ki/OPc/algorithm on UDM vs USIM.",
            "2": "Incorrect: If N2 SCTP were blocked, no UE could register and no NAS Authentication Failure would arrive.",
            "3": "Incorrect: UPF IP pool is not involved during Initial Registration/5G-AKA.",
        },
        "official_citation": "3GPP TS 24.501 §5.4.1.3.4 & Annex A (5GMM Cause #20 vs #21); TS 33.501 §6.1.3",
        "community_trap_warning": "Most tested troubleshooting trap in HCIP-5G-Core: Cause #20 = MAC failure (wrong Ki/OPc, requires manual MOD KI); Cause #21 = Synch failure (SQN drift, auto-recovers via AUTS).",
        "community_key_corrected": True,
        "provenance": "PUBLIC_WEB_VERIFIED",
        "difficulty": 3,
        "tags": ["Cause #20", "5G-AKA", "MAC failure", "UDM", "trace"],
    },
    {
        "id": "Q077",
        "domain_id": "D2",
        "item_type": "MCQ",
        "stem": "In a CloudUNC signaling trace during Initial Registration, the UE replies to `Authentication Request` with **5GMM Cause #21 (`Synch failure`)** containing a 14-octet `AUTS` parameter. What should happen next in a healthy 5GC?",
        "options": [
            "AMF immediately rejects the UE with `Illegal UE` (#3)",
            "AMF sends `RAND + AUTS` to AUSF -> UDM ARPF (`resynchronizationInfo`), which verifies MAC-S, resynchronizes SQN, and generates a fresh 5G HE AV for a second `Authentication Request`",
            "SMF tears down the N4 PFCP association",
            "The USIM must be physically replaced",
        ],
        "correct_indices": [1],
        "explanation_right": "Per 3GPP TS 33.501 §6.1.3.2.0 and TS 29.509, Cause #21 (`Synch failure`) includes `AUTS = (SQN_MS XOR AK*) || MAC-S`. AMF passes `resynchronizationInfo (rand, auts)` to AUSF -> UDM ARPF, which validates `MAC-S`, updates `SQN_HE`, and returns a fresh authentication vector so authentication succeeds on the immediate retry.",
        "distractor_analysis": {
            "0": "Incorrect: Cause #21 is recoverable and must not immediately trigger Cause #3.",
            "1": "Correct: Standard 3GPP SQN resynchronization procedure via AUTS.",
            "2": "Incorrect: SMF/N4 is not involved in 5G-AKA.",
            "3": "Incorrect: No physical USIM swap is needed when SQN drifts.",
        },
        "official_citation": "3GPP TS 33.501 §6.1.3.2.0 (Synchronisation Failure Procedure)",
        "community_trap_warning": "",
        "community_key_corrected": False,
        "provenance": "OFFICIAL_SAMPLE",
        "difficulty": 3,
        "tags": ["Cause #21", "AUTS", "SQN", "5G-AKA", "trace"],
    },
    {
        "id": "Q078",
        "domain_id": "D2",
        "item_type": "LABLET",
        "stem": "During PDU Session Establishment troubleshooting on CloudUNC, the N4 PFCP trace shows SMF sending `PFCP Session Establishment Request` to CloudUDG (`10.10.40.10`), and UDG immediately replying with `PFCP Session Establishment Response` carrying **PFCP Cause = 77**. Running `DSP PFCPNODE:;` shows `STATUS=DOWN`. What does PFCP Cause 77 mean?",
        "options": [
            "Request accepted",
            "No established PFCP Association",
            "Mandatory IE missing",
            "Session context not found",
        ],
        "correct_indices": [1],
        "explanation_right": "Per 3GPP TS 29.244 Table 8.2.1-1, **Cause 77** = `No established PFCP Association`. UDG restarted or N4 heartbeat timed out, dropping the node-level association; SMF must re-execute `PFCP Association Setup` (and engineer must check N4 UDP 8805 reachability/peer config).",
        "distractor_analysis": {
            "0": "Incorrect: Request accepted is PFCP Cause 1.",
            "1": "Correct: PFCP Cause 77 = No established PFCP Association.",
            "2": "Incorrect: Mandatory IE missing is PFCP Cause 66.",
            "3": "Incorrect: Session context not found is PFCP Cause 65.",
        },
        "official_citation": "3GPP TS 29.244 Table 8.2.1-1 (PFCP Cause Values: 1, 65, 66, 73, 77)",
        "community_trap_warning": "Exam dumps often mix up PFCP Cause 65 (Session context not found) and Cause 77 (No established PFCP Association). Memorize: 65 = Session missing; 73 = No resources; 77 = Association missing!",
        "community_key_corrected": True,
        "provenance": "PUBLIC_WEB_VERIFIED",
        "difficulty": 3,
        "tags": ["PFCP", "Cause 77", "N4", "troubleshooting"],
    },
    {
        "id": "Q079",
        "domain_id": "D2",
        "item_type": "MCQ",
        "stem": "A 5G SA UE registers cleanly and obtains a valid IPv4 address (`100.64.12.88`) on DNN `internet`. Packet capture on CloudUDG shows UE ICMP Echo Requests exiting N6 and Echo Replies returning to UDG on N6, yet the UE receives **zero downlink packets**. Which N4 PFCP message failure is the MOST likely root cause?",
        "options": [
            "PFCP Heartbeat Request failed",
            "PFCP Session Modification Request (step 2 after gNodeB returned its DL N3 TEID) failed or was never sent, leaving the Downlink FAR without gNodeB's DL TEID / in `BUFF` state",
            "PFCP Association Release succeeded",
            "N12 AUSF Authentication timed out",
        ],
        "correct_indices": [1],
        "explanation_right": "During PDU Session Establishment (TS 23.502 §4.3.2.2.1), initial `PFCP Session Establishment` only sets up Uplink forwarding (because gNodeB hasn't allocated its DL N3 TEID yet). Only after gNodeB replies `PDU Session Resource Setup Response` with its DL TEID does SMF send **`PFCP Session Modification Request`** updating the DL FAR (`FORW` + gNodeB DL TEID + N3 IP). If that step fails (or N3 DL route is missing), UL works while DL is completely blackholed!",
        "distractor_analysis": {
            "0": "Incorrect: Heartbeat failure tears down the entire association (both UL and DL fail).",
            "1": "Correct: Missing/failed PFCP Session Modification leaves DL FAR lacking gNodeB's DL GTP-U TEID.",
            "2": "Incorrect: Association Release would drop all UL and DL traffic.",
            "3": "Incorrect: N12 is Initial Registration authentication, already completed.",
        },
        "official_citation": "3GPP TS 23.502 §4.3.2.2.1 Steps 15–16 (N4 Session Modification with AN Tunnel Info)",
        "community_trap_warning": "Classic HCIP-5G-Core scenario: One-way traffic (UL works, DL dead) right after PDU setup = check PFCP Session Modification (DL FAR / gNB DL TEID) and N3 downlink routing from UPF -> gNB!",
        "community_key_corrected": True,
        "provenance": "PUBLIC_WEB_VERIFIED",
        "difficulty": 4,
        "tags": ["PFCP", "one-way traffic", "FAR", "TEID", "N3"],
    },
    {
        "id": "Q080",
        "domain_id": "D2",
        "item_type": "MCQ",
        "stem": "In an SBI HTTP/2 signaling trace between CloudUNC AMF and CloudUDM (`Nudm_SDM_Get`), UDM returns **HTTP 404 Not Found** with JSON `ProblemDetails` body `{\"cause\": \"USER_NOT_FOUND\"}`. What is the exact fault?",
        "options": [
            "The AMF's OAuth 2.0 token expired",
            "The subscriber's SUPI has no AM/SM subscription record provisioned in UDM/UDR (or the NRF routed the query to the wrong UDM SUPI partition)",
            "The HTTP/2 TCP connection timed out",
            "The gNodeB rejected the N2 PDU Session Resource Setup",
        ],
        "correct_indices": [1],
        "explanation_right": "Per 3GPP TS 29.503 §6.1.3 and RFC 7807 `ProblemDetails`, HTTP 404 with `cause: USER_NOT_FOUND` means the requested SUPI does not exist in the queried UDM/UDR database (missing `ADD 5GSUB`/`ADD SMDATA` or misconfigured SUPI range in NRF).",
        "distractor_analysis": {
            "0": "Incorrect: Expired OAuth 2.0 token returns HTTP 401 Unauthorized (or 403 Forbidden).",
            "1": "Correct: HTTP 404 `USER_NOT_FOUND` pinpoints missing subscriber subscription data or wrong UDM partition.",
            "2": "Incorrect: TCP timeout produces no HTTP 404 response (usually client timeout or SCP HTTP 504).",
            "3": "Incorrect: gNodeB N2 errors occur over NGAP, never as UDM HTTP 404.",
        },
        "official_citation": "3GPP TS 29.503 §6.1.3 & TS 29.571 (ProblemDetails — USER_NOT_FOUND)",
        "community_trap_warning": "",
        "community_key_corrected": False,
        "provenance": "OFFICIAL_SAMPLE",
        "difficulty": 2,
        "tags": ["SBI", "HTTP 404", "ProblemDetails", "UDM"],
    },
    {
        "id": "Q081",
        "domain_id": "D2",
        "item_type": "MCQ",
        "stem": "All UEs attempting to establish a PDU Session to a new enterprise DNN `iot.port` fail with **5GSM Cause #27 (`Missing or unknown DNN`)**. Existing UEs on DNN `internet` continue working normally. Which two checks isolate the root cause fastest?",
        "options": [
            "Check `ADD KI` on UDM and `DSP SCTPLNK` on UNC",
            "Verify `iot.port` is configured via `LST PNFDNN` on UNC SMF AND subscribed under the UE's S-NSSAI via `LST SMDATA` on CloudUDM",
            "Reboot all gNodeBs in the city",
            "Verify `DSP DMLNK` on CloudSPS for Rx",
        ],
        "correct_indices": [1],
        "explanation_right": "5GSM Cause #27 (`Missing or unknown DNN`, TS 24.501) occurs when the requested DNN is either absent from SMF's `PNFDNN` table (or unmatched in NRF SMF discovery) OR not present in the subscriber's UDM SM Subscription Data (`LST SMDATA`) for the requested S-NSSAI.",
        "distractor_analysis": {
            "0": "Incorrect: `ADD KI` affects Initial Registration, and `internet` UEs prove N2 SCTP is healthy.",
            "1": "Correct: Directly isolates SMF `PNFDNN` and UDM `SMDATA` DNN alignment.",
            "2": "Incorrect: Rebooting gNodeBs disrupts working traffic without touching DNN configuration.",
            "3": "Incorrect: Diameter Rx is for IMS voice policy, unrelated to `iot.port` DNN lookup.",
        },
        "official_citation": "3GPP TS 24.501 Annex D (5GSM Cause #27); Huawei CloudUNC Troubleshooting Guide",
        "community_trap_warning": "",
        "community_key_corrected": False,
        "provenance": "BLUEPRINT_SCENARIO",
        "difficulty": 2,
        "tags": ["Cause #27", "DNN", "PNFDNN", "UDM", "trace"],
    },
    {
        "id": "Q082",
        "domain_id": "D2",
        "item_type": "MCQ",
        "stem": "After a scheduled TLS certificate rotation on CloudUNC AMF, every SBI call from AMF to UDM, AUSF, SMF, and PCF immediately fails with **HTTP 401 Unauthorized** (`INVALID_TOKEN`) or TLS handshake alert `certificate_unknown`. What is the most direct diagnosis?",
        "options": [
            "The UPF N6 router dropped BGP",
            "The newly installed AMF client certificate is untrusted by NRF/peer CA bundles (or clock skew broke OAuth2 token validation)",
            "All USIM cards expired simultaneously",
            "gNodeBs changed their TAC",
        ],
        "correct_indices": [1],
        "explanation_right": "When mTLS or OAuth 2.0 JWT verification fails across ALL peer NFs right after a certificate change, the new AMF certificate is missing its signing CA in peers'/NRF's truststore, mismatched SAN/NFInstanceId, or invalid validity window.",
        "distractor_analysis": {
            "0": "Incorrect: N6 BGP never causes control-plane SBI HTTP 401/TLS alerts.",
            "1": "Correct: Directly correlates the certificate change with mTLS/OAuth2 HTTP 401 failures.",
            "2": "Incorrect: USIM cards do not trigger inter-NF HTTP 401 errors.",
            "3": "Incorrect: TAC changes cause NGAP/5GMM #12, not SBI HTTP 401.",
        },
        "official_citation": "3GPP TS 33.501 §13.3–13.4 (SBI TLS & OAuth 2.0); TS 29.500 §6.7",
        "community_trap_warning": "",
        "community_key_corrected": False,
        "provenance": "BLUEPRINT_SCENARIO",
        "difficulty": 3,
        "tags": ["SBI", "HTTP 401", "TLS", "OAuth2", "certificate"],
    },
    {
        "id": "Q083",
        "domain_id": "D2",
        "item_type": "MCQ",
        "stem": "A 5G SA UE moving into a newly integrated cluster of gNodeBs fails Mobility Registration Update with **5GMM Cause #12 (`Tracking area not allowed`)**. The gNodeBs show `NORMAL` in `DSP NGAP:;`. What is the root cause?",
        "options": [
            "The new gNodeBs' 24-bit TAC is missing from AMF's permitted TA list (`LST TAI`) or barred by the subscriber's UDM Service Area Restrictions",
            "The UE's `Ki` changed during movement",
            "PFCP Cause 73 occurred on UDG",
            "Diameter Rx link is down",
        ],
        "correct_indices": [0],
        "explanation_right": "5GMM Cause #12 (`Tracking area not allowed`, TS 24.501) is returned when the UE's current TAI is not authorized—either the new 24-bit TAC wasn't added via `ADD TAI` / mapped in AMF, or UDM/PCF Service Area Restrictions place that TAI in the `NOT_ALLOWED_AREA` list.",
        "distractor_analysis": {
            "0": "Correct: Missing `ADD TAI` or UDM/PCF Service Area Restriction triggers 5GMM Cause #12.",
            "1": "Incorrect: `Ki` never changes during mobility and would cause #20, not #12.",
            "2": "Incorrect: PFCP Cause 73 causes 5GSM #26 during PDU session setup, not 5GMM #12.",
            "3": "Incorrect: Rx affects IMS voice media only.",
        },
        "official_citation": "3GPP TS 24.501 §5.5.1.2.5 & Annex A (5GMM Cause #12)",
        "community_trap_warning": "Memorize the Big 3 Area/PLMN 5GMM Causes: #11 = PLMN not allowed; #12 = Tracking Area not allowed; #13 = Roaming not allowed in this TA!",
        "community_key_corrected": True,
        "provenance": "PUBLIC_WEB_VERIFIED",
        "difficulty": 3,
        "tags": ["Cause #12", "TAI", "TAC", "mobility", "AMF"],
    },
    {
        "id": "Q084",
        "domain_id": "D2",
        "item_type": "MCQ",
        "stem": "During a peak evening busy hour, Huawei MAE reports a spike in **HTTP 503 Service Unavailable** responses from CloudUDM on N8/N10 and **HTTP 504 Gateway Timeout** from CloudSPS (SCP), while `DSP CPU:;` on UDM pods shows 96%. Which 3GPP SBI overload mechanism mitigates cascading control-plane collapse?",
        "options": [
            "Disable TLS on all SBI interfaces",
            "3GPP SBI Overload Control (`3gpp-Sbi-Oci` / `3gpp-Sbi-Lci` headers, TS 29.500 §6.3–6.4) + NRF/SCP load-based throttling & automatic CNF horizontal pod scale-out",
            "Delete all `ADD PNFDNN` records on UNC",
            "Lower `heartBeatTimer` to 1 second across all NFs",
        ],
        "correct_indices": [1],
        "explanation_right": "3GPP TS 29.500 §6.3 (`3gpp-Sbi-Lci` Load Control Information) and §6.4 (`3gpp-Sbi-Oci` Overload Control Information) allow overloaded Producers to signal load/reduction percentages to Consumers/SCP so traffic is shed gracefully or steered to healthy instances while VNFM/K8s HPA scales out pods.",
        "distractor_analysis": {
            "0": "Incorrect: Disabling TLS violates security policy and fails peer handshakes.",
            "1": "Correct: OCI/LCI signaling + SCP load steering + CNF auto-scaling are the standardized remedies.",
            "2": "Incorrect: Deleting `PNFDNN` causes a total data outage.",
            "3": "Incorrect: Setting NRF `heartBeatTimer` to 1s massively increases signaling storm load!",
        },
        "official_citation": "3GPP TS 29.500 §6.3 (LCI) & §6.4 (OCI Overload Control)",
        "community_trap_warning": "Watch the header names: `3gpp-Sbi-Lci` = Load Control Info (normal proportional steering); `3gpp-Sbi-Oci` = Overload Control Info (active traffic reduction/throttling during overload)!",
        "community_key_corrected": True,
        "provenance": "PUBLIC_WEB_VERIFIED",
        "difficulty": 4,
        "tags": ["HTTP 503", "OCI", "LCI", "overload", "KPI"],
    },
    {
        "id": "Q085",
        "domain_id": "D2",
        "item_type": "MCQ",
        "stem": "A 5G SA UE establishes a PDU session on DNN `internet` with excellent 5G NR radio conditions (RSRP -78 dBm, SINR 26 dB, 100 MHz TDD), yet TCP speedtests stall at **~10 Mbps** while UDP iPerf reaches **950 Mbps**, and large HTTPS websites hang indefinitely while small pings (`ping -s 64`) succeed. What is the prime suspect?",
        "options": [
            "UDM `SESSAMBRDL` is set to 10 Mbps",
            "N3/N6 MTU fragmentation / Path MTU Discovery blackhole (GTP-U 36–48B overhead exceeding 1500B underlay MTU without jumbo frames or TCP MSS clamping)",
            "5GMM Cause #20 MAC failure",
            "Missing `ADD PNFNS`",
        ],
        "correct_indices": [1],
        "explanation_right": "Classic MTU blackhole signature: small pings and UDP/small frames pass, while full-sized TCP segments (1460B MSS + 40B IP/TCP + 36–48B N3 GTP-U/QFI header = 1536–1548B > 1500B underlay) get silently dropped when DF=1 and ICMP Fragmentation Needed is filtered. Enabling jumbo MTU (>=1600B) on N3/N9 transport and TCP MSS clamping (~1360B) on CloudUDG fixes it immediately!",
        "distractor_analysis": {
            "0": "Incorrect: If `SESSAMBRDL` were 10 Mbps, UDP iPerf would also be capped at 10 Mbps (not 950 Mbps).",
            "1": "Correct: Large TCP stalls with fast UDP/small pings is the textbook GTP-U MTU/MSS blackhole symptom.",
            "2": "Incorrect: MAC failure prevents Initial Registration completely.",
            "3": "Incorrect: Missing `PNFNS` prevents Registration/PDU session creation.",
        },
        "official_citation": "3GPP TS 23.501 §5.6.10.1 (MTU Considerations for 5GS); Huawei CloudUDG Throughput Optimization Guide",
        "community_trap_warning": "",
        "community_key_corrected": False,
        "provenance": "BLUEPRINT_SCENARIO",
        "difficulty": 4,
        "tags": ["MTU", "MSS", "GTP-U", "throughput", "UDG"],
    },
    {
        "id": "Q086",
        "domain_id": "D2",
        "item_type": "MCQ",
        "stem": "Contrast Question: A UE with strong 5G NR signal gets **both TCP and UDP** downlink speeds hard-capped at **50 Mbps** across every test server, with zero packet loss and healthy N3/N6 MTU. Where should the O&M engineer inspect FIRST?",
        "options": [
            "Subscriber's `SESSAMBRDL` / `UEAMBRDL` in CloudUDM (`LST SMDATA`) and active PCF dynamic QoS/PCC rules on CloudUPCF (`LST PCCRULE`)",
            "SCTP multihoming on N2",
            "SUCI Profile A private key on UDM",
            "NTP server stratum on CloudSPS",
        ],
        "correct_indices": [0],
        "explanation_right": "A clean flat ceiling on both TCP and UDP with zero radio degradation indicates deliberate QoS policing—either a 50 Mbps `SESSAMBRDL` / `UEAMBRDL` cap provisioned in UDM (`LST SMDATA`) or a dynamic Fair-Usage/PCC rate limit pushed by CloudUPCF (`N7`) to SMF -> UPF QER.",
        "distractor_analysis": {
            "0": "Correct: UDM AMBR subscription or PCF QER policing enforces a clean cap on both TCP and UDP.",
            "1": "Incorrect: N2 SCTP carries control plane only, not user data.",
            "2": "Incorrect: SUCI keys only apply at initial authentication.",
            "3": "Incorrect: NTP does not throttle throughput to 50 Mbps.",
        },
        "official_citation": "3GPP TS 23.501 §5.7.2.6 (AMBR Enforcement); Huawei 5GC KPI Optimization Guide",
        "community_trap_warning": "",
        "community_key_corrected": False,
        "provenance": "BLUEPRINT_SCENARIO",
        "difficulty": 3,
        "tags": ["AMBR", "QER", "throughput", "UDM", "UPCF"],
    },
    {
        "id": "Q087",
        "domain_id": "D2",
        "item_type": "LABLET",
        "stem": "In a CloudUNC N2/N11 signaling trace for a failing PDU Session Establishment, SMF receives `Nsmf_PDUSession_CreateSMContext`, queries UDM and PCF cleanly, sends `PFCP Session Establishment Request` to CloudUDG, and UDG replies with **PFCP Cause = 73 (`No resources available`)**. What NAS cause does SMF return to the UE, and what should the engineer inspect on UDG?",
        "options": [
            "5GSM Cause #26 (`Insufficient resources`); inspect UDG UE IP pool utilization (`DSP IPPOOL`), active session license (`DSP LICENSE`), and UPF session/memory capacity (`DSP SESSION`, `DSP MEM`)",
            "5GMM Cause #20 (`MAC failure`); inspect `LST KI` on UDM",
            "5GSM Cause #27 (`Missing or unknown DNN`); inspect `LST PNFDNN`",
            "5GMM Cause #11 (`PLMN not allowed`); inspect `LST GUAMI`",
        ],
        "correct_indices": [0],
        "explanation_right": "PFCP Cause 73 (`No resources available`, TS 29.244) signals exhaustion of UPF session table, TEIDs, IP pool (when UPF-allocated), or license capacity. SMF translates this to **5GSM Cause #26 (`Insufficient resources`)** toward the UE.",
        "distractor_analysis": {
            "0": "Correct: PFCP Cause 73 maps to 5GSM Cause #26 and points directly to UPF resource/pool/license exhaustion.",
            "1": "Incorrect: 5GMM #20 is authentication MAC failure.",
            "2": "Incorrect: 5GSM #27 is unknown DNN, which fails before N4 PFCP setup.",
            "3": "Incorrect: 5GMM #11 is PLMN rejection during Registration.",
        },
        "official_citation": "3GPP TS 29.244 Table 8.2.1-1 (Cause 73); 3GPP TS 24.501 Annex D (5GSM Cause #26)",
        "community_trap_warning": "",
        "community_key_corrected": False,
        "provenance": "BLUEPRINT_SCENARIO",
        "difficulty": 3,
        "tags": ["PFCP Cause 73", "Cause #26", "UDG", "resources"],
    },
    {
        "id": "Q088",
        "domain_id": "D2",
        "item_type": "MCQ",
        "stem": "During a VoNR call troubleshooting trace, SIP `INVITE` and `183 Session Progress` succeed over `5QI=5`, P-CSCF sends `Npcf_PolicyAuthorization_Create` (`N5`) to CloudSPS/BSF, and BSF returns **HTTP 404 (`CONTEXT_NOT_FOUND`)**. Consequently, the `5QI=1` dedicated voice flow never creates and the call drops. What caused this?",
        "options": [
            "BSF has no PCF binding matching the UE's IMS IPv6/IPv4 address—either PCF failed to invoke `Nbsf_Management_Register` during IMS PDU setup, or NAT altered the UE IP seen by P-CSCF",
            "The gNodeB does not support SCTP port 38412",
            "UDM `ADD KI` has the wrong Milenage OPc",
            "N26 GTPv2-C is down",
        ],
        "correct_indices": [0],
        "explanation_right": "BSF binds `(UE IP, DNN, S-NSSAI) -> PCF Instance`. If P-CSCF queries BSF with a UE IP that doesn't match what PCF registered (e.g., missing `Nbsf_Management_Register` from UPCF or unintended NAT on UPF N6 for `ims` DNN!), BSF returns HTTP 404 and VoNR dedicated bearer setup fails.",
        "distractor_analysis": {
            "0": "Correct: Missing BSF registration or N6 NAT on `ims` DNN breaks UE-IP-to-PCF lookup in BSF.",
            "1": "Incorrect: SIP INVITE already traversed 5G NR, proving N2 SCTP is healthy.",
            "2": "Incorrect: UE already registered and established an IMS PDU session, proving Ki/OPc is correct.",
            "3": "Incorrect: Pure VoNR does not require N26.",
        },
        "official_citation": "3GPP TS 29.521 §5.2.3 (Nbsf_Management_Discovery); GSMA NG.114 VoNR Troubleshooting",
        "community_trap_warning": "Real-world VoNR killer: NEVER enable SNAT on the `ims` DNN N6 interface! If UPF NATs the UE's IMS IP before P-CSCF, BSF lookup fails with HTTP 404 because P-CSCF sends the NATted IP while PCF registered the UE's real IP!",
        "community_key_corrected": True,
        "provenance": "BLUEPRINT_SCENARIO",
        "difficulty": 4,
        "tags": ["VoNR", "BSF", "HTTP 404", "PCF", "NAT"],
    },
    {
        "id": "Q089",
        "domain_id": "D2",
        "item_type": "MCQ",
        "stem": "Huawei MAE reports that **Paging Success Rate** on CloudUNC dropped from 97.8% to 84.2% overnight across a metro region, with no N2 link alarms. Which combination of root causes and optimizations is MOST effective?",
        "options": [
            "Check DRX/MICO mode alignment, verify `T3512` (Periodic Registration Timer) vs AMF Implicit Deregistration Timer (must be `Implicit Dereg > T3512`, e.g., T3512 + 4 min), and configure multi-step smart paging (last gNB -> last TA -> full TAI List)",
            "Delete all `ADD UPAREA` records on UNC",
            "Set `T3512` to 10 seconds to force constant signaling",
            "Disable PFCP `BUFF + NOCP` on UPF",
        ],
        "correct_indices": [0],
        "explanation_right": "Low Paging Success Rate is typically caused by: (1) AMF Implicit Deregistration Timer set too long (AMF keeps paging UEs that powered off without Deregistration) or shorter than T3512 (causing desync), (2) paging scope too narrow (missing multi-step fallback to full TAI List), (3) `T3513` paging retransmission timer too short, or (4) radio paging channel congestion.",
        "distractor_analysis": {
            "0": "Correct: Proper T3512 vs Implicit Deregistration margin + multi-stage paging (gNB -> TA -> TAI List) optimizes Paging Success Rate.",
            "1": "Incorrect: Removing `UPAREA` breaks all PDU sessions.",
            "2": "Incorrect: 10-second `T3512` triggers a catastrophic signaling storm on AMF/RAN.",
            "3": "Incorrect: Disabling `BUFF + NOCP` stops downlink-triggered paging completely.",
        },
        "official_citation": "3GPP TS 24.501 §5.3.5 & §10.2 (T3512 / T3513); Huawei CloudUNC KPI Optimization Guide",
        "community_trap_warning": "",
        "community_key_corrected": False,
        "provenance": "BLUEPRINT_SCENARIO",
        "difficulty": 4,
        "tags": ["Paging", "KPI", "T3512", "T3513", "AMF"],
    },
    {
        "id": "Q090",
        "domain_id": "D2",
        "item_type": "MCQ",
        "stem": "In a CloudUNC N2 signaling trace, a gNodeB sends `NG Setup Request`, and AMF immediately replies with `NG Setup Failure` containing NGAP Cause **`Unknown PLMN`** (Misc Cause). What is the fault?",
        "options": [
            "The gNodeB's Broadcast PLMN ID (MCC+MNC) does not match any PLMN configured in AMF's `Served GUAMI` / `PLMN Support List`",
            "The UE entered the wrong PIN code",
            "The UPF N3 IP address is unreachable",
            "The SMF IP pool is full",
        ],
        "correct_indices": [0],
        "explanation_right": "Per 3GPP TS 38.413 §8.7.1.3, AMF returns `NG Setup Failure` with `Unknown PLMN` whenever none of the Broadcast PLMNs advertised in the gNodeB's Supported TA List matches the AMF's configured served PLMNs.",
        "distractor_analysis": {
            "0": "Correct: Zero PLMN intersection between gNodeB and AMF causes `NG Setup Failure (Unknown PLMN)`.",
            "1": "Incorrect: NG Setup is node-level gNB-to-AMF signaling independent of any UE.",
            "2": "Incorrect: N3 UPF routing is not checked during N2 NG Setup.",
            "3": "Incorrect: SMF IP pools are not checked during N2 NG Setup.",
        },
        "official_citation": "3GPP TS 38.413 §8.7.1.3 & §9.3.1.2 (NGAP Cause: Unknown PLMN)",
        "community_trap_warning": "",
        "community_key_corrected": False,
        "provenance": "OFFICIAL_SAMPLE",
        "difficulty": 2,
        "tags": ["NGAP", "NG Setup Failure", "Unknown PLMN", "N2"],
    },
    {
        "id": "Q091",
        "domain_id": "D2",
        "item_type": "MCQ",
        "stem": "When analyzing an **Intra-AMF Xn Handover** trace (`Path Switch Request` -> `Path Switch Request Acknowledge`), the handover fails with `Path Switch Request Failure` because the target gNodeB is located in a new metro zone unreachable by the old UPF. What core procedure MUST CloudUNC SMF support to avoid dropping the PDU Session?",
        "options": [
            "Insert a new Intermediate UPF (`I-UPF`) serving the target gNodeB's `UPAREA` and connect it via N9 GTP-U to the existing `PSA-UPF`",
            "Force the UE to perform a fresh 5G-AKA authentication",
            "Delete the subscriber from CloudUDM",
            "Switch N2 from SCTP to UDP",
        ],
        "correct_indices": [0],
        "explanation_right": "Per 3GPP TS 23.502 §4.9.1.2.2, when the target gNodeB lies outside the serving area (`UPAREA`) of the existing PSA-UPF during Xn Path Switch, SMF inserts an **I-UPF** serving the target gNodeB and chains `Target gNB <-N3-> I-UPF <-N9-> PSA-UPF` so the UE preserves its IP address and SSC Mode 1 continuity!",
        "distractor_analysis": {
            "0": "Correct: I-UPF insertion over N9 bridges the target gNodeB to the anchor PSA-UPF seamlessly.",
            "1": "Incorrect: Re-authentication does not solve UPF service area coverage.",
            "2": "Incorrect: Destructive and irrelevant.",
            "3": "Incorrect: N2 strictly uses SCTP.",
        },
        "official_citation": "3GPP TS 23.502 §4.9.1.2.2 (Xn Based Inter NG-RAN Handover with UPF Insertion/Re-allocation)",
        "community_trap_warning": "",
        "community_key_corrected": False,
        "provenance": "OFFICIAL_SAMPLE",
        "difficulty": 4,
        "tags": ["Xn Handover", "I-UPF", "N9", "Path Switch"],
    },
    {
        "id": "Q092",
        "domain_id": "D2",
        "item_type": "MCQ",
        "stem": "An engineer starts an interface trace on CloudUNC and notices that CloudUDG is frequently sending `PFCP Heartbeat Request`, CloudUNC replies cleanly, yet suddenly `DSP NRFREG:;` shows SMF status changed to **`SUSPENDED`** in NRF and AMFs stop discovering that SMF. Why did NRF mark SMF `SUSPENDED`?",
        "options": [
            "N4 PFCP Heartbeat failed",
            "SMF failed to send its periodic SBI HTTP/2 `PATCH` heartbeat to NRF (`Nnrf_NFManagement`) before `heartBeatTimer` expired",
            "A single UE sent 5GMM Cause #21",
            "UPF N6 link flapped",
        ],
        "correct_indices": [1],
        "explanation_right": "Per 3GPP TS 29.510 §5.2.2.3.2, NRF tracks NF liveness exclusively via `Nnrf_NFManagement` HTTP `PATCH` heartbeats (independent of N4 PFCP heartbeats). If SBI connectivity/HTTP2 link between SMF and NRF breaks and `heartBeatTimer` elapses, NRF changes SMF's `nfStatus` to `SUSPENDED` and excludes it from `Nnrf_NFDiscovery`.",
        "distractor_analysis": {
            "0": "Incorrect: N4 PFCP heartbeats are between SMF and UPF, invisible to NRF.",
            "1": "Correct: Missed HTTP/2 `PATCH` heartbeats to NRF transition `nfStatus` from `REGISTERED` to `SUSPENDED`.",
            "2": "Incorrect: Single-UE authentication issues never suspend an SMF in NRF.",
            "3": "Incorrect: UPF N6 status does not control SMF's NRF heartbeat.",
        },
        "official_citation": "3GPP TS 29.510 §5.2.2.3.2 (NF Heart-Beat & SUSPENDED Status)",
        "community_trap_warning": "",
        "community_key_corrected": False,
        "provenance": "BLUEPRINT_SCENARIO",
        "difficulty": 3,
        "tags": ["NRF", "SUSPENDED", "PATCH", "heartbeat", "SBI"],
    },
    {
        "id": "Q093",
        "domain_id": "D2",
        "item_type": "MCQ",
        "stem": "During **EPS Fallback (with N26)** troubleshooting, the UE starts a voice call on 5G SA, SIP `INVITE` succeeds, gNodeB triggers `Handover Required` (`Cause: IMS voice EPS fallback`), AMF sends `Forward Relocation Request` over **N26** to the 4G MME, and MME rejects it with **`Context Not Found` / `System Failure`** or timeout. Which two commissioning items on N26 should be verified first?",
        "options": [
            "Verify N26 GTPv2-C UDP 2123 reachability/routes between AMF & MME AND verify that the target 4G TAC/eNodeB ID is mapped to the right peer MME in AMF's N26 peer table (`LST N26PEER`)",
            "Verify `ADD KI` on UDM and `ADD HNKEY` on SIDF",
            "Verify N32 SEPP PRINS certificates",
            "Verify Ethernet PDU Session Type in `ADD PNFDNN`",
        ],
        "correct_indices": [0],
        "explanation_right": "EPS Fallback with N26 depends on (1) UDP 2123 GTPv2-C connectivity between AMF and MME, (2) accurate target 4G eNodeB/TAC-to-MME mapping (`N26PEER`), and (3) valid EPS Bearer ID (EBI) allocation on SMF+PGW-C during initial PDU session creation.",
        "distractor_analysis": {
            "0": "Correct: Pinpoints N26 UDP 2123 transport and target 4G TAC/MME mapping.",
            "1": "Incorrect: UE is already registered on 5G; Ki/HNKEY are not used during N26 handover.",
            "2": "Incorrect: N32 SEPP is for inter-PLMN 5G roaming.",
            "3": "Incorrect: Voice uses IPv4/IPv6 IMS PDU session, not Ethernet.",
        },
        "official_citation": "3GPP TS 23.502 §4.13.6.1 (EPS Fallback via N26 Handover); TS 29.274",
        "community_trap_warning": "",
        "community_key_corrected": False,
        "provenance": "BLUEPRINT_SCENARIO",
        "difficulty": 4,
        "tags": ["EPS Fallback", "N26", "AMF", "MME", "handover"],
    },
    {
        "id": "Q094",
        "domain_id": "D2",
        "item_type": "MCQ",
        "stem": "In Huawei 5GC troubleshooting, what is the difference between a **Subscriber Trace (`ADD USRTRACE`)** and an **Interface Trace (`ADD IFTRACE`)** on CloudUNC/MAE?",
        "options": [
            "Subscriber Trace captures end-to-end messages for a specific SUPI/IMSI or GPSI across N1/N2/N4/SBI, whereas Interface Trace captures all signaling traffic on a selected interface (e.g., N2 or N4) regardless of UE",
            "Subscriber Trace only captures user-plane payload bytes while Interface Trace only captures alarms",
            "Interface Trace is safer on a live 1-million-subscriber commercial UNC without filters",
            "They are identical commands",
        ],
        "correct_indices": [0],
        "explanation_right": "**Subscriber Trace** filters strictly by SUPI/IMSI/GPSI/PEI, giving clean low-overhead end-to-end multi-interface traces for a specific test UE. **Interface Trace** captures all traffic on an interface (N2/N4/SBI/Diameter) and MUST be narrowly filtered or time-bounded on live networks to prevent CPU/storage overload.",
        "distractor_analysis": {
            "0": "Correct: Accurate functional and operational distinction.",
            "1": "Incorrect: Both capture control-plane signaling messages (user-plane packet capture is a separate mirroring task on UDG).",
            "2": "Incorrect: Unfiltered Interface Trace on a busy commercial UNC can spike CPU—always prefer Subscriber Trace for single-UE issues!",
            "3": "Incorrect: They serve distinct diagnostic scopes.",
        },
        "official_citation": "Huawei MAE / CloudUNC Signaling Trace & Fault Diagnosis Guide",
        "community_trap_warning": "O&M Best Practice Trap: On a live commercial network, NEVER run an unfiltered Interface Trace across all N2/SBI links to debug one VIP customer—always use a targeted Subscriber Trace (SUPI/IMSI)!",
        "community_key_corrected": True,
        "provenance": "PUBLIC_WEB_VERIFIED",
        "difficulty": 2,
        "tags": ["trace", "USRTRACE", "IFTRACE", "O&M"],
    },
    {
        "id": "Q095",
        "domain_id": "D2",
        "item_type": "MCQ",
        "stem": "During Initial Registration on a freshly deployed 5G SA network using ECIES Profile A SUCI concealment, AMF forwards `Nausf_UEAuthentication_Authenticate` to AUSF -> UDM, and UDM returns **HTTP 400/500 (`UNABLE_TO_DECONCEAL_SUCI` / cryptographic failure)** for EVERY test SIM. What is the most likely configuration error on CloudUDM?",
        "options": [
            "The Home Network Private Key (`ADD HNKEY`) provisioned on CloudUDM SIDF does not match the Home Network Public Key / Key ID burned into the USIMs",
            "The N6 default route on CloudUDG is missing",
            "The SMF `ADD PNFDNN` has SSC Mode 2 instead of SSC Mode 1",
            "The gNodeB Default Paging DRX is v128",
        ],
        "correct_indices": [0],
        "explanation_right": "When every Profile-A/B SIM fails SUCI de-concealment at UDM SIDF, either the `KEYID` in the SUCI is unconfigured on CloudUDM (`LST HNKEY`), the curve scheme (`PROFILE_A` vs `PROFILE_B`) mismatches, or the private key does not correspond to the USIM's public key.",
        "distractor_analysis": {
            "0": "Correct: Mismatched `KEYID`, `SCHEME`, or private key in `ADD HNKEY` breaks SIDF SUCI de-concealment.",
            "1": "Incorrect: N6 is user plane, uninvolved in Initial Registration.",
            "2": "Incorrect: DNN/SSC Mode applies only to PDU Session Establishment.",
            "3": "Incorrect: Paging DRX does not affect SUCI decryption.",
        },
        "official_citation": "3GPP TS 33.501 §6.12 & Annex C; Huawei CloudUDM SIDF Troubleshooting Guide",
        "community_trap_warning": "",
        "community_key_corrected": False,
        "provenance": "BLUEPRINT_SCENARIO",
        "difficulty": 3,
        "tags": ["SUCI", "SIDF", "HNKEY", "UDM", "troubleshooting"],
    },
    {
        "id": "Q096",
        "domain_id": "D2",
        "item_type": "MCQ",
        "stem": "On CloudSPS (DRA) and CloudUPCF, `DSP DMLNK:;` shows a Diameter link oscillating repeatedly between `OPEN` and `DOWN` every 30 seconds. Packet capture shows `CER/CEA` succeeds, but `DWR` (Device-Watchdog-Request) receives no `DWA` before timeout. What does this indicate?",
        "options": [
            "A transport MTU/firewall asymmetric drop or severe peer CPU freeze preventing Diameter Watchdog (`DWR/DWA`) keep-alives from completing",
            "Normal expected RFC 6733 behavior",
            "Wrong SUPI format on CloudUDM",
            "Missing `ADD PNFNS` on CloudUNC",
        ],
        "correct_indices": [0],
        "explanation_right": "In RFC 6733, after `CER/CEA` opens a Diameter link, peers exchange periodic `DWR/DWA` (Device-Watchdog) heartbeats (default `Tw = 30s`). Repeated 30s link flapping after `CER/CEA` indicates unresponsive peer processing, stateful firewall idle timeout dropping packets, or asymmetric routing dropping DWR/DWA.",
        "distractor_analysis": {
            "0": "Correct: Missed `DWR/DWA` triggers RFC 6733 peer failover/teardown every Tw interval.",
            "1": "Incorrect: Healthy Diameter links stay permanently `OPEN` with steady `DWR/DWA` exchanges.",
            "2": "Incorrect: Subscriber SUPIs do not affect transport-layer Diameter keep-alives.",
            "3": "Incorrect: Network slice config on UNC does not drop Diameter links.",
        },
        "official_citation": "RFC 6733 §5.5 (Device-Watchdog DWR/DWA) & RFC 3539 (Failover Algorithm)",
        "community_trap_warning": "",
        "community_key_corrected": False,
        "provenance": "BLUEPRINT_SCENARIO",
        "difficulty": 3,
        "tags": ["Diameter", "DWR", "DWA", "DMLNK", "flapping"],
    },
    {
        "id": "Q097",
        "domain_id": "D2",
        "item_type": "MCQ",
        "stem": "A UE attempts to establish a PDU Session on an enterprise URLLC slice (`SST=2, SD=000010`) and receives **5GSM Cause #67 (`Insufficient resources for specific slice and DNN`)**. What does this specific 5GSM cause indicate per 3GPP TS 24.501?",
        "options": [
            "The slice/DNN combination is congested or reached its configured max-PDU-session / back-off threshold (SMF may include a back-off timer `T3585`)",
            "The UE's USIM is physically damaged",
            "The gNodeB's antenna cable is unplugged",
            "The UE requested an unknown PLMN",
        ],
        "correct_indices": [0],
        "explanation_right": "3GPP TS 24.501 §6.4.1.3.4 defines **5GSM Cause #67** (`Insufficient resources for specific slice and DNN`, paired with back-off timer `T3585`) vs **Cause #69** (`Insufficient resources for specific slice`, paired with `T3584`) for slice/DNN congestion control or quota limit enforcement.",
        "distractor_analysis": {
            "0": "Correct: Cause #67 specifically indicates slice+DNN congestion/resource cap (with optional T3585 back-off).",
            "1": "Incorrect: Damaged USIM prevents Registration before PDU setup.",
            "2": "Incorrect: No radio signal means UE never reaches AMF/SMF.",
            "3": "Incorrect: Unknown PLMN is 5GMM #11 during Registration.",
        },
        "official_citation": "3GPP TS 24.501 §6.4.1.3.4 & Annex D (5GSM Cause #67 & #69)",
        "community_trap_warning": "Pair these two 5GSM slice causes: #67 = Insufficient resources for specific **slice AND DNN** (timer T3585); #69 = Insufficient resources for specific **slice** (timer T3584)!",
        "community_key_corrected": True,
        "provenance": "PUBLIC_WEB_VERIFIED",
        "difficulty": 4,
        "tags": ["Cause #67", "Cause #69", "slicing", "congestion", "5GSM"],
    },
    {
        "id": "Q098",
        "domain_id": "D2",
        "item_type": "MULTI_SELECT",
        "stem": "During a sudden nationwide drop in **Registration Success Rate** on CloudUNC (from 99.4% to 62%), which THREE immediate diagnostic checks should an engineer perform in parallel? (Select 3)",
        "options": [
            "Run `LST ALM:;` across UNC, UDM, and SPS to identify active Critical/Major root alarms",
            "Check `DSP NRFREG:;` and `DSP HTTP2LNK:;` toward AUSF/UDM/NRF/SCP for SBI link or certificate faults",
            "Run `LST OPTLOG:;` to check if a recent MML change, patch, or firewall policy cutover coincided with the KPI drop timestamp",
            "Run `RMV IPADDR` on `UNC_SBI_IP1` to reset all interfaces",
            "Delete all subscribers on CloudUDM and re-add them one by one",
        ],
        "correct_indices": [0, 1, 2],
        "explanation_right": "Systematic P1 triage immediately correlates active root alarms (`LST ALM`), inter-NF SBI/NRF health (`DSP NRFREG`, `DSP HTTP2LNK`), and recent change logs (`LST OPTLOG`) without executing destructive `RMV` actions.",
        "distractor_analysis": {
            "0": "Correct: Root alarm correlation immediately exposes link/DB/license/hardware outages.",
            "1": "Correct: Nationwide registration failures almost always point to SBI/NRF/AUSF/UDM/SCP reachability or overload.",
            "2": "Correct: Change correlation (`LST OPTLOG`) rapidly catches bad cutovers for immediate rollback.",
            "3": "Incorrect: Destructive—causes a 100% outage.",
            "4": "Incorrect: Destructive and impossible on live subscriber bases.",
        },
        "official_citation": "Huawei 5GC Emergency Troubleshooting & Fault Locating SOP",
        "community_trap_warning": "",
        "community_key_corrected": False,
        "provenance": "BLUEPRINT_SCENARIO",
        "difficulty": 2,
        "tags": ["KPI", "Registration", "triage", "OPTLOG", "ALM"],
    },
    {
        "id": "Q099",
        "domain_id": "D2",
        "item_type": "MCQ",
        "stem": "While reviewing an N2 NGAP trace for a failing PDU Session Establishment, the core receives `PDU Session Resource Setup Response` from gNodeB containing `PDU Session Resource Failed to Setup List` with NGAP Radio Network Cause **`Not supported 5QI value`**. Where is the misconfiguration?",
        "options": [
            "The SMF/PCF/UDM assigned a 5QI (e.g., Delay-Critical GBR `5QI=82` or custom non-standardized 5QI) that is not configured/enabled in the gNodeB's QoS mapping table",
            "The UPF N6 interface has a wrong subnet mask",
            "The UE has an expired OAuth 2.0 token",
            "The AMF GUAMI Region ID is wrong",
        ],
        "correct_indices": [0],
        "explanation_right": "Every 5QI authorized by UDM/PCF/SMF and sent over N2 (`PDU Session Resource Setup Request`) MUST have a corresponding radio QoS/DRB mapping configured on the gNodeB. If the gNodeB lacks a profile for that 5QI (common with custom non-standard 5QIs 128–255 or URLLC 82–85), it rejects the setup with NGAP Cause `Not supported 5QI value` (TS 38.413).",
        "distractor_analysis": {
            "0": "Correct: Core-to-RAN 5QI profile mismatch triggers NGAP `Not supported 5QI value`.",
            "1": "Incorrect: N6 subnet mask is invisible to gNodeB.",
            "2": "Incorrect: UEs do not use SBI OAuth 2.0 tokens.",
            "3": "Incorrect: GUAMI mismatch affects NG Setup / Registration, not 5QI support.",
        },
        "official_citation": "3GPP TS 38.413 §9.3.1.2 (NGAP Radio Network Cause: Not supported 5QI value)",
        "community_trap_warning": "",
        "community_key_corrected": False,
        "provenance": "BLUEPRINT_SCENARIO",
        "difficulty": 3,
        "tags": ["NGAP", "5QI", "gNodeB", "QoS", "trace"],
    },
    {
        "id": "Q100",
        "domain_id": "D2",
        "item_type": "MCQ",
        "stem": "On CloudUDG (UPF), `DSP PFCPPEER:;` shows the N4 association is `NORMAL`, yet an ongoing signaling trace reveals `PFCP Session Establishment Response` returning **PFCP Cause = 66 (`Mandatory IE missing`)** right after an SMF software upgrade. What is the root cause?",
        "options": [
            "N4 UDP port 8805 is blocked",
            "Protocol version / IE encoding incompatibility between upgraded CloudUNC (SMF) and older CloudUDG (UPF), where a required TS 29.244 IE is omitted or unrecognized",
            "UE IP pool is full",
            "The subscriber has no Ki in UDM",
        ],
        "correct_indices": [1],
        "explanation_right": "PFCP Cause 66 (`Mandatory IE missing`, TS 29.244 Table 8.2.1-1) indicates a protocol/IE mismatch—often caused by mismatched 3GPP release feature flags or software version incompatibility between SMF and UPF after a partial upgrade.",
        "distractor_analysis": {
            "0": "Incorrect: If UDP 8805 were blocked, no PFCP Response could be received at all.",
            "1": "Correct: Cause 66 means a mandatory IE expected by UPF's PFCP parser was missing in SMF's message.",
            "2": "Incorrect: IP pool exhaustion returns Cause 73 (`No resources available`).",
            "3": "Incorrect: Missing Ki fails during Registration before SMF/UPF are ever called.",
        },
        "official_citation": "3GPP TS 29.244 Table 8.2.1-1 (PFCP Cause 66: Mandatory IE missing)",
        "community_trap_warning": "",
        "community_key_corrected": False,
        "provenance": "OFFICIAL_SAMPLE",
        "difficulty": 3,
        "tags": ["PFCP Cause 66", "N4", "compatibility", "upgrade"],
    },

    # ===================== DOMAIN D3 (5% -> 7 questions: Q101-Q107) =====================
    {
        "id": "Q101",
        "domain_id": "D3",
        "item_type": "MCQ",
        "stem": "Per 3GPP TS 23.501 §5.15.2, what is the maximum number of S-NSSAIs that can simultaneously be included in a UE's **Allowed NSSAI** for a single access type?",
        "options": [
            "4",
            "8",
            "16",
            "64",
        ],
        "correct_indices": [1],
        "explanation_right": "3GPP TS 23.501 §5.15.2 strictly specifies that an Allowed NSSAI (and Requested NSSAI) can contain **at most 8 S-NSSAIs** simultaneously per UE per access type.",
        "distractor_analysis": {
            "0": "Incorrect: 4 is below the 3GPP maximum.",
            "1": "Correct: Maximum 8 simultaneous S-NSSAIs in Allowed/Requested NSSAI.",
            "2": "Incorrect: 16 is the maximum in Configured NSSAI (in R15/R16), NOT Allowed NSSAI!",
            "3": "Incorrect: 64 is the QFI range (0..63), not Allowed NSSAI count.",
        },
        "official_citation": "3GPP TS 23.501 §5.15.2 (Maximum 8 S-NSSAIs in Allowed NSSAI)",
        "community_trap_warning": "Dump trap: Candidates confuse Max Allowed NSSAI (8) with Max Configured NSSAI (16) or Max PDU Sessions (15). Always remember: **8 Allowed S-NSSAIs**!",
        "community_key_corrected": True,
        "provenance": "PUBLIC_WEB_VERIFIED",
        "difficulty": 3,
        "tags": ["S-NSSAI", "Allowed NSSAI", "slicing", "TS23.501"],
    },
    {
        "id": "Q102",
        "domain_id": "D3",
        "item_type": "MCQ",
        "stem": "In a 5G SA MEC deployment serving an automated smart port, the enterprise requires local breakout for **IPv4** traffic to an on-premise Edge UPF while simultaneously sending public internet traffic to the Central UPF over **a single PDU Session**, completely transparently to the UE. Which 3GPP mechanism MUST be used?",
        "options": [
            "IPv6 Multi-Homing Branching Point (BP)",
            "UL CL (Uplink Classifier) UPF",
            "EPS Fallback via N26",
            "Diameter Ro online charging",
        ],
        "correct_indices": [1],
        "explanation_right": "Per 3GPP TS 23.501 §5.6.4.2, **UL CL (Uplink Classifier)** works for **IPv4, IPv6, and IPv4v6** PDU Sessions and is 100% transparent to the UE—SMF inserts a UL CL UPF with traffic-splitting PDRs directing local enterprise flows to the local PSA-UPF and default flows to the central PSA-UPF. By contrast, **Branching Point (BP)** only supports **IPv6 Multi-Homing** and exposes multiple prefixes to the UE.",
        "distractor_analysis": {
            "0": "Incorrect: Branching Point requires IPv6 Multi-Homing and is NOT transparent to the UE (UE sees multiple IPv6 prefixes).",
            "1": "Correct: UL CL supports IPv4 and is fully transparent to the UE.",
            "2": "Incorrect: EPS Fallback is for voice calls, not MEC data breakout.",
            "3": "Incorrect: Diameter Ro is 4G charging.",
        },
        "official_citation": "3GPP TS 23.501 §5.6.4.2 (UL CL) vs §5.6.4.3 (IPv6 Multi-Homing Branching Point)",
        "community_trap_warning": "Classic MEC exam trap: UL CL = IPv4/IPv6/IPv4v6 & UE-transparent; Branching Point (BP) = IPv6 ONLY & UE-aware via multi-prefix Router Advertisements!",
        "community_key_corrected": True,
        "provenance": "PUBLIC_WEB_VERIFIED",
        "difficulty": 3,
        "tags": ["MEC", "UL CL", "Branching Point", "UPF"],
    },
    {
        "id": "Q103",
        "domain_id": "D3",
        "item_type": "MCQ",
        "stem": "In a 5G SA network using **LADN (Local Area Data Network)** for a campus private MEC application, what happens when a UE with an active LADN PDU session moves outside the configured LADN Service Area (set of TAIs)?",
        "options": [
            "The LADN PDU session automatically expands worldwide",
            "AMF notifies SMF that the UE left the LADN Service Area, and SMF releases the LADN PDU session (or deactivates its UP connection per policy)",
            "The UE's USIM is permanently blocked",
            "The gNodeB triggers EPS Fallback to 4G",
        ],
        "correct_indices": [1],
        "explanation_right": "Per 3GPP TS 23.501 §5.6.5, LADN access is strictly restricted to a defined list of TAIs (`LADN Service Area`). When AMF detects the UE moved outside those TAIs, it notifies SMF, which releases the LADN PDU Session (or deactivates its user plane) until the UE re-enters the area.",
        "distractor_analysis": {
            "0": "Incorrect: LADN explicitly enforces geographic boundary isolation.",
            "1": "Correct: AMF alerts SMF upon exit from LADN TAIs, causing session release/UP deactivation.",
            "2": "Incorrect: Only the LADN PDU session is affected; normal registration/internet continues.",
            "3": "Incorrect: Unrelated to EPS Fallback.",
        },
        "official_citation": "3GPP TS 23.501 §5.6.5 (Support for Local Area Data Network — LADN)",
        "community_trap_warning": "",
        "community_key_corrected": False,
        "provenance": "OFFICIAL_SAMPLE",
        "difficulty": 3,
        "tags": ["LADN", "MEC", "TAI", "SMF"],
    },
    {
        "id": "Q104",
        "domain_id": "D3",
        "item_type": "MCQ",
        "stem": "During **EPS Fallback** (for an operator whose 5G NR cells do not yet enable VoNR), at which exact step in a voice call setup does the gNodeB trigger fallback to 4G LTE?",
        "options": [
            "Before the UE even registers on 5G SA",
            "Immediately when the UE sends SIP `REGISTER`",
            "When the 5GC (SMF -> AMF -> gNodeB) attempts to establish the **`5QI=1` dedicated voice QoS flow** over N2 after SIP `INVITE`/`183`",
            "After the voice call finishes",
        ],
        "correct_indices": [2],
        "explanation_right": "Per 3GPP TS 23.502 §4.13.6.1, the UE stays on 5G SA for IMS registration and SIP `INVITE`/`183` over `5QI=5`. Only when P-CSCF -> PCF -> SMF sends `N2 PDU Session Resource Modify Request` to set up the **`5QI=1`** media QoS flow does the gNodeB reject `5QI=1` with `IMS voice EPS fallback` and initiate 5G->4G handover (with N26) or redirection (without N26)!",
        "distractor_analysis": {
            "0": "Incorrect: The UE registers and camps on 5G SA normally.",
            "1": "Incorrect: SIP `REGISTER` rides on `5QI=5` on 5G NR and never triggers EPS Fallback.",
            "2": "Correct: `5QI=1` setup request at gNodeB is the exact EPS Fallback trigger.",
            "3": "Incorrect: After the call ends on 4G, the UE performs Fast Return back to 5G NR.",
        },
        "official_citation": "3GPP TS 23.502 §4.13.6.1 (EPS Fallback Trigger via 5QI=1 Setup)",
        "community_trap_warning": "Very high-frequency exam trap: Dumps often claim EPS Fallback triggers on SIP INVITE or SIP REGISTER. False! SIP runs on 5G SA (`5QI=5`); fallback triggers ONLY when `5QI=1` setup hits gNodeB!",
        "community_key_corrected": True,
        "provenance": "PUBLIC_WEB_VERIFIED",
        "difficulty": 3,
        "tags": ["EPS Fallback", "Vo5G", "5QI=1", "SIP"],
    },
    {
        "id": "Q105",
        "domain_id": "D3",
        "item_type": "MCQ",
        "stem": "How does **EPS Fallback WITH N26** compare to **EPS Fallback WITHOUT N26** in terms of call setup delay and IP address continuity?",
        "options": [
            "With N26 uses 5G->4G PS Handover (preserving UE IP and achieving faster call setup delay); Without N26 uses RRC Release with Redirection to LTE (higher call setup delay as UE re-attaches/re-establishes on 4G)",
            "Without N26 is faster because it skips LTE altogether",
            "With N26 requires 3G UMTS RNC connectivity",
            "Both have identical call setup delay and signaling flows",
        ],
        "correct_indices": [0],
        "explanation_right": "With N26 (AMF <-> MME GTPv2-C), 5G executes a connected-mode **PS Handover** directly transferring UE MM/SM contexts and keeping the UE's IMS IP address on the combo SMF+PGW-C/UPF+PGW-U (~0.5–1.0s faster call setup). Without N26, gNodeB sends **RRC Release with Redirection**, forcing the UE to perform LTE Attach/TAU with `Handover` flag, adding signaling latency.",
        "distractor_analysis": {
            "0": "Correct: With N26 = PS Handover (lower delay, seamless IP); Without N26 = RRC Redirection (higher delay).",
            "1": "Incorrect: Both fall back to 4G LTE VoLTE; without N26 is slower.",
            "2": "Incorrect: N26 is strictly 5G AMF <-> 4G MME, not 3G UMTS.",
            "3": "Incorrect: Their procedures and KPIs differ significantly.",
        },
        "official_citation": "3GPP TS 23.502 §4.13.6.1; Huawei Vo5G Solution Guide",
        "community_trap_warning": "",
        "community_key_corrected": False,
        "provenance": "OFFICIAL_SAMPLE",
        "difficulty": 2,
        "tags": ["EPS Fallback", "N26", "Redirection", "Handover"],
    },
    {
        "id": "Q106",
        "domain_id": "D3",
        "item_type": "MCQ",
        "stem": "In 5G Network Slicing, what is the difference between **SST** and **SD** inside an S-NSSAI (3GPP TS 23.501 §5.15.2)?",
        "options": [
            "SST (8 bits) is optional while SD (24 bits) is mandatory",
            "SST (8 bits) is mandatory and defines expected slice behavior/service type; SD (24 bits) is optional and differentiates multiple slices sharing the same SST",
            "Both SST and SD are 16 bits and always mandatory",
            "SST identifies the UE manufacturer while SD identifies the SIM vendor",
        ],
        "correct_indices": [1],
        "explanation_right": "An S-NSSAI consists of a **mandatory 8-bit SST** (Slice/Service Type, e.g., 1=eMBB, 2=URLLC, 3=MIoT, 4=V2X) plus an **optional 24-bit SD** (Slice Differentiator, 6 hex chars) to distinguish tenants or service tiers within the same SST.",
        "distractor_analysis": {
            "0": "Incorrect: Reversed! SST is mandatory and SD is optional.",
            "1": "Correct: 8-bit mandatory SST + 24-bit optional SD.",
            "2": "Incorrect: Wrong bit widths (8 + 24 = 32 bits max) and SD is optional.",
            "3": "Incorrect: Unrelated to hardware/SIM vendors.",
        },
        "official_citation": "3GPP TS 23.501 §5.15.2 (S-NSSAI Structure)",
        "community_trap_warning": "",
        "community_key_corrected": False,
        "provenance": "OFFICIAL_SAMPLE",
        "difficulty": 1,
        "tags": ["S-NSSAI", "SST", "SD", "slicing"],
    },
    {
        "id": "Q107",
        "domain_id": "D3",
        "item_type": "MCQ",
        "stem": "What is the role of **SSC Mode 3** in a mobile MEC / Autonomous Guided Vehicle (AGV) scenario where the UE moves from Edge UPF-A to Edge UPF-B?",
        "options": [
            "SSC Mode 3 forces the UE to stay anchored on Edge UPF-A forever regardless of latency",
            "SSC Mode 3 performs **Make-before-Break**: SMF instructs the UE to establish a new PDU session to Edge UPF-B BEFORE releasing the old PDU session on Edge UPF-A, achieving zero service interruption",
            "SSC Mode 3 performs Break-before-Make by dropping the old session first",
            "SSC Mode 3 disables all IPv4 and IPv6 routing",
        ],
        "correct_indices": [1],
        "explanation_right": "Per 3GPP TS 23.501 §5.6.9.2: **SSC Mode 1** = permanent anchor (same PSA-UPF/IP); **SSC Mode 2** = Break-before-Make (release old -> create new); **SSC Mode 3** = Make-before-Break (create new PDU session on new PSA-UPF before releasing old one, zero downtime for multi-session-capable apps).",
        "distractor_analysis": {
            "0": "Incorrect: That describes SSC Mode 1.",
            "1": "Correct: SSC Mode 3 is Make-before-Break continuity.",
            "2": "Incorrect: Break-before-Make is SSC Mode 2.",
            "3": "Incorrect: SSC Mode 3 is specifically for IP PDU sessions.",
        },
        "official_citation": "3GPP TS 23.501 §5.6.9.2 (SSC Modes 1, 2, and 3)",
        "community_trap_warning": "Classic swap trap: SSC2 = Break-before-Make; SSC3 = Make-before-Break! Never confuse them.",
        "community_key_corrected": True,
        "provenance": "PUBLIC_WEB_VERIFIED",
        "difficulty": 2,
        "tags": ["SSC Mode", "MEC", "UPF", "continuity"],
    },

    # ===================== DOMAIN D4 (5% -> 6 questions: Q108-Q113) =====================
    {
        "id": "Q108",
        "domain_id": "D4",
        "item_type": "MCQ",
        "stem": "In 5G **NSA Option 3x** (EN-DC) architecture, which node anchors the Control Plane toward the core network, and which core network is used?",
        "options": [
            "5G gNodeB anchors Control Plane toward 5GC (AMF)",
            "4G eNodeB anchors Control Plane (S1-MME) toward 4G EPC (MME), while 5G gNodeB terminates S1-U directly and splits downlink user traffic over X2-U",
            "4G eNodeB connects via N2 to 5GC AMF",
            "5G gNodeB connects via S1-MME directly to MME",
        ],
        "correct_indices": [1],
        "explanation_right": "NSA Option 3x uses the existing **4G EPC** (MME/SGW/PGW). **4G eNodeB** is the Master Node (MN) terminating S1-MME control plane to MME; **5G gNodeB** is the Secondary Node (SN) terminating S1-U directly from SGW and splitting overflow DL user traffic to eNodeB over X2-U.",
        "distractor_analysis": {
            "0": "Incorrect: That describes SA Option 2, not NSA Option 3x.",
            "1": "Correct: Option 3x = EPC + eNodeB CP anchor (S1-MME) + gNodeB UP split anchor (S1-U + X2-U).",
            "2": "Incorrect: 4G eNodeB connecting to 5GC AMF is Option 7 (ng-eNB), not Option 3x.",
            "3": "Incorrect: gNodeB has no S1-MME connection to MME in Option 3x.",
        },
        "official_citation": "3GPP TR 38.801 & TS 37.340 (EN-DC Option 3x vs SA Option 2)",
        "community_trap_warning": "Distinguish Option 3 vs 3a vs 3x: In **3**, eNB splits UP; in **3a**, EPC splits UP (no X2-U); in **3x**, **gNB** receives S1-U directly and splits UP over X2-U (industry standard NSA)!",
        "community_key_corrected": True,
        "provenance": "PUBLIC_WEB_VERIFIED",
        "difficulty": 3,
        "tags": ["NSA", "Option 3x", "SA", "Option 2", "EPC"],
    },
    {
        "id": "Q109",
        "domain_id": "D4",
        "item_type": "MCQ",
        "stem": "In the 3GPP TS 23.501 standardized 5QI table, what is the Resource Type of **`5QI=5` (IMS Signaling)** and **`5QI=82` (Discrete Automation)** respectively?",
        "options": [
            "5QI=5 is GBR; 5QI=82 is Non-GBR",
            "5QI=5 is Non-GBR; 5QI=82 is Delay-Critical GBR",
            "Both 5QI=5 and 5QI=82 are standard GBR",
            "Both 5QI=5 and 5QI=82 are Non-GBR",
        ],
        "correct_indices": [1],
        "explanation_right": "Per 3GPP TS 23.501 Table 5.7.4-1: **`5QI=5`** (IMS Signaling) is **Non-GBR** (Default Priority 10, PDB 100ms, PER $10^{-6}$). **`5QI=82`** (Discrete Automation, PDB 10ms, PER $10^{-4}$, MDBV 255 bytes) is **Delay-Critical GBR** (introduced in 5G!).",
        "distractor_analysis": {
            "0": "Incorrect: Reversed and wrong resource type for 82.",
            "1": "Correct: 5QI=5 is Non-GBR; 5QI=82 is Delay-Critical GBR.",
            "2": "Incorrect: 5QI=5 is Non-GBR (never GBR!), and 82 is Delay-Critical GBR.",
            "3": "Incorrect: 5QI=82 is Delay-Critical GBR, requiring GFBR + MDBV.",
        },
        "official_citation": "3GPP TS 23.501 Table 5.7.4-1 (Standardized 5QI to QoS Characteristics Mapping)",
        "community_trap_warning": "Top 5QI trap on H35-651: Because 5QI=5 has Priority 10 (highest among 1-9), dumps constantly mislabel it GBR. Per TS 23.501 Table 5.7.4-1, 5QI=5 is strictly **Non-GBR**!",
        "community_key_corrected": True,
        "provenance": "PUBLIC_WEB_VERIFIED",
        "difficulty": 3,
        "tags": ["5QI", "QoS", "Delay-Critical GBR", "IMS"],
    },
    {
        "id": "Q110",
        "domain_id": "D4",
        "item_type": "MCQ",
        "stem": "How does 5G SA map multiple QoS Flows inside a single PDU Session across the **N3** interface between UPF and gNodeB?",
        "options": [
            "By opening a separate N3 GTP-U tunnel (unique TEID) for every single 5QI/QoS Flow, identical to 4G S1-U",
            "All QoS Flows of a PDU Session share a single N3 GTP-U tunnel, differentiated by a **6-bit QFI (QoS Flow Identifier)** carried inside the GTP-U `PDU Session Container` Extension Header",
            "By tagging each QoS Flow with a separate VLAN ID on N3",
            "By sending GBR flows over N2 SCTP and Non-GBR flows over N3",
        ],
        "correct_indices": [1],
        "explanation_right": "Unlike 4G EPC (1 S1-U GTP-U tunnel per EPS Bearer), 5G SA uses **one N3 GTP-U tunnel per PDU Session** and multiplexes multiple QoS Flows inside it by stamping a **6-bit QFI (0–63)** in the GTP-U Extension Header (`PDU Session Container`, TS 38.415). The gNodeB maps QFIs to Data Radio Bearers (DRBs) over SDAP!",
        "distractor_analysis": {
            "0": "Incorrect: One GTP-U tunnel per bearer is legacy 4G EPC S1-U, NOT 5G N3.",
            "1": "Correct: Single N3 GTP-U tunnel per PDU Session + QFI marking in GTP-U Extension Header.",
            "2": "Incorrect: VLAN tags do not identify QoS flows on N3.",
            "3": "Incorrect: All user-plane flows (GBR & Non-GBR) traverse N3 GTP-U.",
        },
        "official_citation": "3GPP TS 23.501 §5.7.1; 3GPP TS 38.415 §5.5 (PDU Session Container QFI)",
        "community_trap_warning": "",
        "community_key_corrected": False,
        "provenance": "OFFICIAL_SAMPLE",
        "difficulty": 2,
        "tags": ["QFI", "QoS Flow", "GTP-U", "SDAP", "N3"],
    },
    {
        "id": "Q111",
        "domain_id": "D4",
        "item_type": "MCQ",
        "stem": "When a 5G SA UE enters **RRC_INACTIVE** state at the gNodeB to save battery while keeping rapid resume latency, what is the UE's Connection Management (CM) state as viewed by the **AMF / 5GC**?",
        "options": [
            "CM-IDLE (N2 and N3 tunnels are torn down)",
            "CM-CONNECTED (AMF keeps the UE's N2 NGAP context and UPF keeps the N3 GTP-U tunnel active; gNodeB handles RAN Notification Area paging)",
            "RM-DEREGISTERED",
            "SUSPENDED in NRF",
        ],
        "correct_indices": [1],
        "explanation_right": "Per 3GPP TS 23.501 §5.3.3.2.5, `RRC_INACTIVE` is a RAN-managed state transparent to the 5GC: the UE remains **`CM-CONNECTED`** in AMF and N2/N3 remain UP! Downlink packets arrive directly at the anchor gNodeB over N3, and the gNodeB executes fast RAN-based paging inside the RNA (RAN Notification Area).",
        "distractor_analysis": {
            "0": "Incorrect: N2/N3 stay UP in RRC_INACTIVE; only `RRC_IDLE` maps to `CM-IDLE`.",
            "1": "Correct: Core sees `CM-CONNECTED` while RAN suspends the air interface in `RRC_INACTIVE`.",
            "2": "Incorrect: UE remains `RM-REGISTERED`.",
            "3": "Incorrect: `SUSPENDED` is an NRF NF status, not a UE state.",
        },
        "official_citation": "3GPP TS 23.501 §5.3.3.2.5 (RRC_INACTIVE State Handling)",
        "community_trap_warning": "Extremely popular exam trap: Many candidates think `RRC_INACTIVE` = `CM-IDLE`. WRONG! `RRC_INACTIVE` = `CM-CONNECTED` at the 5GC (N2 & N3 stay UP)!",
        "community_key_corrected": True,
        "provenance": "PUBLIC_WEB_VERIFIED",
        "difficulty": 3,
        "tags": ["RRC_INACTIVE", "CM-CONNECTED", "AMF", "mobility"],
    },
    {
        "id": "Q112",
        "domain_id": "D4",
        "item_type": "MCQ",
        "stem": "In 5G-AKA (3GPP TS 33.501 §6.1.3), what is the exact key derivation chain from the USIM long-term secret `K` down to the NAS encryption/integrity keys and gNodeB key?",
        "options": [
            "K -> CK/IK -> K_AUSF -> K_SEAF -> K_AMF -> (K_NASenc, K_NASint, K_gNB)",
            "K -> K_gNB -> K_AMF -> K_AUSF -> K_SEAF",
            "K -> K_ASME -> K_eNB -> K_AMF",
            "K -> K_SEAF -> K_UDM -> K_UPF",
        ],
        "correct_indices": [0],
        "explanation_right": "3GPP TS 33.501 §6.2.1 defines the 5G key hierarchy: `K -> (CK, IK) -> K_AUSF (at UDM ARPF) -> K_SEAF (at AUSF, bound to Serving Network Name) -> K_AMF (at AMF) -> K_NASenc, K_NASint, and K_gNB` (and from `K_gNB` derive `K_RRCenc, K_RRCint, K_UPenc, K_UPint`).",
        "distractor_analysis": {
            "0": "Correct: Exact 3GPP TS 33.501 5G key hierarchy.",
            "1": "Incorrect: Reversed/invalid derivation order.",
            "2": "Incorrect: `K_ASME` and `K_eNB` belong to 4G LTE EPS-AKA (TS 33.401), not 5G-AKA.",
            "3": "Incorrect: Neither `K_UDM` nor `K_UPF` exists in 3GPP TS 33.501.",
        },
        "official_citation": "3GPP TS 33.501 §6.2.1 (5G Key Hierarchy)",
        "community_trap_warning": "",
        "community_key_corrected": False,
        "provenance": "OFFICIAL_SAMPLE",
        "difficulty": 3,
        "tags": ["5G-AKA", "K_AUSF", "K_SEAF", "K_AMF", "TS33.501"],
    },
    {
        "id": "Q113",
        "domain_id": "D4",
        "item_type": "MCQ",
        "stem": "In 5G SA, how does **Reflective QoS (RQA)** work for Non-GBR QoS Flows (3GPP TS 23.501 §5.7.5)?",
        "options": [
            "UPF sets the RQI (Reflective QoS Indicator) bit in the downlink GTP-U PDU Session Container header, gNodeB sets RDI on SDAP DL, and the UE automatically derives a matching Uplink QoS rule for that 5-tuple without NAS signaling",
            "UE sends PFCP rules directly to UPF",
            "Reflective QoS applies exclusively to GBR 5QI=1 voice calls",
            "AMF mirrors downlink packets back to the gNodeB",
        ],
        "correct_indices": [0],
        "explanation_right": "Reflective QoS (for **Non-GBR** flows only!) saves N1 NAS signaling: SMF enables RQA on a QER -> UPF sets `RQI=1` on DL GTP-U Extension Header -> gNodeB sets `RDI=1` in DL SDAP header -> UE automatically creates a temporary UL Derived QoS Rule (bounded by `RQ Timer`) mapping matching reverse-tuple uplink packets to the same QFI!",
        "distractor_analysis": {
            "0": "Correct: Exact 3GPP TS 23.501 §5.7.5 RQI/RDI reflective uplink rule derivation.",
            "1": "Incorrect: UEs never speak PFCP.",
            "2": "Incorrect: Reflective QoS is strictly for **Non-GBR** QoS Flows, never GBR!",
            "3": "Incorrect: AMF never handles user-plane packets.",
        },
        "official_citation": "3GPP TS 23.501 §5.7.5 (Reflective QoS — Non-GBR only)",
        "community_trap_warning": "Subtle exam trap: Reflective QoS (RQI/RDI) is ONLY supported for **Non-GBR** QoS Flows (never GBR or Delay-Critical GBR)!",
        "community_key_corrected": True,
        "provenance": "PUBLIC_WEB_VERIFIED",
        "difficulty": 4,
        "tags": ["Reflective QoS", "RQI", "SDAP", "Non-GBR"],
    },

    # ===================== DOMAIN D5 (5% -> 6 questions: Q114-Q119) =====================
    {
        "id": "Q114",
        "domain_id": "D5",
        "item_type": "MULTI_SELECT",
        "stem": "During a **daily routine health inspection** of Huawei CloudUNC and CloudUDG, which THREE MML commands directly verify live interface and resource health? (Select 3)",
        "options": [
            "`LST ALM:;` (active alarms)",
            "`DSP PFCPNODE:;` / `DSP NGAP:;` / `DSP NRFREG:;` (live link & registration status)",
            "`DSP CPU:;` and `DSP MEM:;` (control/user plane utilization)",
            "`RMV UPAREA:;` (delete UP areas)",
            "`RMV KI:;` (delete subscriber keys)",
        ],
        "correct_indices": [0, 1, 2],
        "explanation_right": "Daily routine O&M inspections are strictly read-only (`LST`/`DSP`), checking active alarms, live interface/NRF link states, and CPU/memory/session resource baselines.",
        "distractor_analysis": {
            "0": "Correct: Always check active alarms first.",
            "1": "Correct: Verifies live N4, N2, and NRF operational health.",
            "2": "Correct: Tracks CPU/memory utilization against warning thresholds (>70%/80%).",
            "3": "Incorrect: Never run `RMV` commands during routine inspection.",
            "4": "Incorrect: Destructive—never delete subscriber keys in routine O&M.",
        },
        "official_citation": "Huawei CloudCore 5GC Routine Maintenance Guide (Daily Inspection Checklist)",
        "community_trap_warning": "",
        "community_key_corrected": False,
        "provenance": "OFFICIAL_SAMPLE",
        "difficulty": 1,
        "tags": ["Routine O&M", "daily check", "DSP", "ALM"],
    },
    {
        "id": "Q115",
        "domain_id": "D5",
        "item_type": "MCQ",
        "stem": "During a **monthly routine O&M audit** on CloudUNC, CloudUDM, CloudUPCF, and CloudSPS, you discover that the SBI HTTPS/OAuth2 TLS certificates will expire in **20 days**. What is the mandatory action?",
        "options": [
            "Wait until the day after expiry so NRF auto-renews them",
            "Schedule an immediate planned maintenance window to renew and distribute the new CA-signed certificates across all NFs BEFORE expiry (standard policy: renew >= 30–60 days before expiry)",
            "Turn off OAuth 2.0 permanently",
            "Ignore it because HTTP/2 ignores certificate expiry dates",
        ],
        "correct_indices": [1],
        "explanation_right": "Expired SBI TLS or OAuth 2.0 signing certificates cause an instant, total control-plane blackout across all 5GC interfaces. Proactive renewal ahead of expiry (with dual-cert grace overlap when supported) is mandatory in monthly O&M.",
        "distractor_analysis": {
            "0": "Incorrect: NRF does not auto-renew expired CA-signed certificates; waiting guarantees a P1 outage.",
            "1": "Correct: Proactive scheduled renewal before expiry prevents total SBI failure.",
            "2": "Incorrect: Disabling security violates operator and 3GPP TS 33.501 requirements.",
            "3": "Incorrect: TLS 1.2/1.3 strictly rejects expired X.509 certificates.",
        },
        "official_citation": "Huawei CloudCore 5GC Monthly Preventive Maintenance Guide (Certificate Audit)",
        "community_trap_warning": "",
        "community_key_corrected": False,
        "provenance": "BLUEPRINT_SCENARIO",
        "difficulty": 2,
        "tags": ["Routine O&M", "certificate", "TLS", "monthly"],
    },
    {
        "id": "Q116",
        "domain_id": "D5",
        "item_type": "MCQ",
        "stem": "During a weekly license & capacity inspection (`DSP LICENSE:;`) on CloudUDG (UPF), peak busy-hour forwarding throughput reached **84%** of the licensed Gbps capacity and UE IP pool utilization for DNN `internet` reached **83%**. What is the recommended preventive O&M action?",
        "options": [
            "Do nothing until utilization reaches 100% and alarms appear",
            "Trigger capacity expansion planning (license upgrade + adding new IP pool segments via `ADD IPSEG`/`MOD IPPOOL`) because both exceeded the 80% preventive threshold",
            "Immediately reboot CloudUDG to halve throughput",
            "Delete half of the subscribers in CloudUDM",
        ],
        "correct_indices": [1],
        "explanation_right": "Standard telecom O&M sets **80%** as the preventive expansion threshold for licenses, IP pools, and throughput so expansions complete well before hitting 100% (which causes packet drops on UDG and `5GSM #26` IP pool failures).",
        "distractor_analysis": {
            "0": "Incorrect: Waiting for 100% guarantees commercial service impact.",
            "1": "Correct: Crossing 80% triggers proactive license expansion and IP pool extension.",
            "2": "Incorrect: Rebooting drops all active data sessions without increasing capacity.",
            "3": "Incorrect: Destructive and unacceptable.",
        },
        "official_citation": "Huawei CloudUDG Routine Maintenance & Capacity Threshold Guide",
        "community_trap_warning": "",
        "community_key_corrected": False,
        "provenance": "OFFICIAL_SAMPLE",
        "difficulty": 2,
        "tags": ["LICENSE", "IPPOOL", "threshold", "Routine O&M"],
    },
    {
        "id": "Q117",
        "domain_id": "D5",
        "item_type": "MCQ",
        "stem": "Before applying a minor software patch to CloudUNC during a maintenance window, which THREE-step safeguard is mandatory in Huawei 5GC O&M SOP?",
        "options": [
            "Execute & verify off-NE database/config backup (`BKP DB`), confirm zero unresolved Critical/Major alarms (`LST ALM`), and prepare a validated rollback plan",
            "Disable alarm logging so MAE stays quiet during the patch",
            "Delete the standby VNFC instances to save disk space",
            "Skip backup because patches never touch configuration",
        ],
        "correct_indices": [0],
        "explanation_right": "Huawei change management mandates: (1) fresh verified DB/config backup exported off-NE, (2) pre-check of alarms/KPIs/HA health, and (3) documented rollback procedure + post-check ATP.",
        "distractor_analysis": {
            "0": "Correct: Standard telecom change-control pre-requisites.",
            "1": "Incorrect: Never suppress alarm visibility during live maintenance.",
            "2": "Incorrect: Removing standby redundancy eliminates HA protection during patching.",
            "3": "Incorrect: Never skip backup before any NE patch or upgrade.",
        },
        "official_citation": "Huawei CloudCore 5GC Upgrade & Patch Maintenance SOP",
        "community_trap_warning": "",
        "community_key_corrected": False,
        "provenance": "OFFICIAL_SAMPLE",
        "difficulty": 2,
        "tags": ["BKP DB", "patch", "rollback", "Routine O&M"],
    },
    {
        "id": "Q118",
        "domain_id": "D5",
        "item_type": "TRUE_FALSE",
        "stem": "True or False: In Huawei CloudCore routine O&M, verifying that CDR (Charging Data Record) files generated on CloudUNC/CHF are successfully transferred to the Billing Gateway (CG/BSS) prevents local OMU disk exhaustion and revenue leakage.",
        "options": ["True", "False"],
        "correct_indices": [0],
        "explanation_right": "True. Stalled CDR transfer causes local storage fill-up (eventually overwriting old billing records or halting NE logging) and directly results in operator revenue leakage.",
        "distractor_analysis": {
            "0": "Correct: Routine CDR push/disk inspection protects both disk health and billing integrity.",
            "1": "Incorrect: Unmonitored CDR backlog is a classic preventable telecom O&M incident.",
        },
        "official_citation": "Huawei CloudCore 5GC Routine O&M Guide (Charging & Disk Health)",
        "community_trap_warning": "",
        "community_key_corrected": False,
        "provenance": "OFFICIAL_SAMPLE",
        "difficulty": 1,
        "tags": ["CDR", "disk", "CHF", "Routine O&M"],
    },
    {
        "id": "Q119",
        "domain_id": "D5",
        "item_type": "MCQ",
        "stem": "During a weekly inspection of CloudUDM, you check NTP synchronization status (`DSP NTP:;`) and see all configured stratum-1/2 NTP peers marked `UNREACHABLE` with local clock drift growing by +45 seconds. What downstream 5GC failures will eventually occur if left uncorrected?",
        "options": [
            "OAuth 2.0 JWT validation failures (HTTP 401), skewed CDR timestamps, and broken cross-NE signaling trace correlation",
            "Physical fiber breaks on N3",
            "Change of PLMN MCC from 460 to 310",
            "Automatic deletion of all `ADD KI` records",
        ],
        "correct_indices": [0],
        "explanation_right": "Large clock drift breaks OAuth 2.0 `exp`/`nbf` validation (HTTP 401 across SBI), TLS validity checks, billing CDR synchronization, and MAE cross-NE trace alignment.",
        "distractor_analysis": {
            "0": "Correct: Exact operational consequences of NTP failure in 5GC SBA.",
            "1": "Incorrect: NTP cannot cause physical fiber cuts.",
            "2": "Incorrect: NTP does not mutate PLMN configuration.",
            "3": "Incorrect: NTP does not delete UDM subscriber records.",
        },
        "official_citation": "Huawei CloudCore 5GC Routine Maintenance Guide (NTP Sync)",
        "community_trap_warning": "",
        "community_key_corrected": False,
        "provenance": "BLUEPRINT_SCENARIO",
        "difficulty": 2,
        "tags": ["NTP", "OAuth2", "Routine O&M", "UDM"],
    },

    # ===================== DOMAIN D6 (5% -> 6 questions: Q120-Q125) =====================
    {
        "id": "Q120",
        "domain_id": "D6",
        "item_type": "MCQ",
        "stem": "In the **ETSI NFV-MANO** architecture (ETSI GS NFV-MAN 001), which functional block is directly responsible for **VNF lifecycle management** (instantiation, scaling in/out, healing, upgrading, and termination), and which reference point connects it to the **NFVO**?",
        "options": [
            "VIM, connected via `Or-Vi`",
            "VNFM, connected via `Or-Vnfm`",
            "EMS, connected via `Os-Ma-nfvo`",
            "NFVI, connected via `Nf-Vi`",
        ],
        "correct_indices": [1],
        "explanation_right": "Per ETSI GS NFV-MAN 001 §6, **VNFM (VNF Manager)** executes VNF lifecycle operations (instantiate, scale, heal, update, terminate) and communicates with **NFVO** over **`Or-Vnfm`** (and with VIM over `Vi-Vnfm`, and VNF/EMS over `Ve-Vnfm`).",
        "distractor_analysis": {
            "0": "Incorrect: VIM manages NFVI compute/storage/network resources (OpenStack), not VNF-level lifecycle.",
            "1": "Correct: VNFM manages VNF lifecycle and interfaces with NFVO via `Or-Vnfm`.",
            "2": "Incorrect: `Os-Ma-nfvo` connects OSS/BSS to NFVO.",
            "3": "Incorrect: `Nf-Vi` connects NFVI hardware/hypervisor to VIM.",
        },
        "official_citation": "ETSI GS NFV-MAN 001 §6.2 (NFV-MANO Reference Points: Or-Vnfm, Vi-Vnfm, Or-Vi, Ve-Vnfm)",
        "community_trap_warning": "Most tested NFV trap: NFVO handles **Network Service (NS)** orchestration across multiple VNFs; **VNFM** handles individual **VNF** scaling/healing/instantiation!",
        "community_key_corrected": True,
        "provenance": "PUBLIC_WEB_VERIFIED",
        "difficulty": 3,
        "tags": ["ETSI MANO", "VNFM", "NFVO", "Or-Vnfm"],
    },
    {
        "id": "Q121",
        "domain_id": "D6",
        "item_type": "MCQ",
        "stem": "In an **OpenStack VIM** hosting Huawei 5GC VNFs, which OpenStack services provide Compute VM scheduling, Virtual Networking, Persistent Block Storage, and VM Image Management respectively?",
        "options": [
            "Nova, Neutron, Cinder, Glance",
            "Keystone, Swift, Heat, Nova",
            "Neutron, Nova, Swift, Cinder",
            "Glance, Cinder, Keystone, Neutron",
        ],
        "correct_indices": [0],
        "explanation_right": "OpenStack core service mapping: **Nova** = Compute (VM lifecycle), **Neutron** = Networking, **Cinder** = Block Storage, **Glance** = Image Registry (plus **Keystone** = Identity, **Swift** = Object Storage, **Heat** = Orchestration).",
        "distractor_analysis": {
            "0": "Correct: Nova (Compute), Neutron (Network), Cinder (Block Storage), Glance (Images).",
            "1": "Incorrect: Keystone is Identity, Swift is Object storage, Heat is Orchestration.",
            "2": "Incorrect: Swaps Nova/Neutron and uses Swift (Object) instead of Cinder (Block).",
            "3": "Incorrect: Wrong ordering across all four services.",
        },
        "official_citation": "OpenStack Architecture Guide; Huawei FusionSphere OpenStack NFVI Overview",
        "community_trap_warning": "Watch the storage pair: **Cinder** = Block Storage (attached like hard disks to VMs); **Swift** = Object Storage (REST blobs)!",
        "community_key_corrected": True,
        "provenance": "PUBLIC_WEB_VERIFIED",
        "difficulty": 2,
        "tags": ["OpenStack", "Nova", "Neutron", "Cinder", "Glance"],
    },
    {
        "id": "Q122",
        "domain_id": "D6",
        "item_type": "MULTI_SELECT",
        "stem": "Which THREE NFVI performance-acceleration technologies are deployed on Huawei CloudUDG (UPF) worker nodes to achieve multi-100 Gbps user-plane forwarding with microsecond jitter? (Select 3)",
        "options": [
            "DPDK (Data Plane Development Kit — user-space poll-mode packet processing bypassing Linux kernel stack)",
            "SR-IOV (Single Root I/O Virtualization — direct PCIe Virtual Function NIC passthrough)",
            "NUMA Affinity + HugePages (pinning vCPUs, RAM, and PCIe NIC to the same CPU socket and using 2MB/1GB pages)",
            "Software-emulated QEMU e1000 virtual NICs with swap enabled",
            "Running all user-plane packets through Python HTTP/1.1 scripts",
        ],
        "correct_indices": [0, 1, 2],
        "explanation_right": "Telecom UPF/UDG forwarding relies on **DPDK**, **SR-IOV**, **CPU pinning**, **NUMA alignment**, and **HugePages** to eliminate kernel interrupts, context switches, cross-socket QPI/UPI traffic, and TLB misses.",
        "distractor_analysis": {
            "0": "Correct: DPDK bypasses the kernel network stack for line-rate packet forwarding.",
            "1": "Correct: SR-IOV gives VMs/Pods near-bare-metal NIC DMA access.",
            "2": "Correct: NUMA affinity + HugePages prevent cross-socket memory latency and TLB thrashing.",
            "3": "Incorrect: Emulated e1000 NICs and disk swap destroy forwarding throughput.",
            "4": "Incorrect: Completely unsuitable for carrier-grade UPF forwarding.",
        },
        "official_citation": "Huawei CloudUDG NFVI Acceleration Guide (DPDK / SR-IOV / NUMA / HugePages)",
        "community_trap_warning": "",
        "community_key_corrected": False,
        "provenance": "OFFICIAL_SAMPLE",
        "difficulty": 3,
        "tags": ["DPDK", "SR-IOV", "NUMA", "HugePages", "NFVI"],
    },
    {
        "id": "Q123",
        "domain_id": "D6",
        "item_type": "MCQ",
        "stem": "Why do cloud-native **5GC CNFs (Kubernetes Containers)** outperform traditional **VM-based VNFs** in startup speed, resource density, and elastic microservice scaling?",
        "options": [
            "Containers include a separate full guest operating system kernel inside every pod",
            "Containers share the host Linux OS kernel using namespaces and cgroups, eliminating guest OS boot/memory overhead and enabling second-level horizontal scaling and rolling canary updates",
            "Containers eliminate the need for physical servers or switches",
            "Containers do not require IP addresses or networking",
        ],
        "correct_indices": [1],
        "explanation_right": "Linux containers isolate processes via **namespaces** (PID, net, mnt, ipc, uts, user) and **cgroups** (CPU/RAM quotas) while sharing the host kernel—yielding sub-second startup, higher density, and declarative Kubernetes self-healing/HPA/rolling upgrades.",
        "distractor_analysis": {
            "0": "Incorrect: Full guest OS per instance describes VMs, NOT containers!",
            "1": "Correct: Shared host kernel + namespaces/cgroups drives container efficiency and rapid elasticity.",
            "2": "Incorrect: Containers still run on physical NFVI servers and switches.",
            "3": "Incorrect: Kubernetes Pods require CNI networking (including Multus for multi-plane telecom interfaces).",
        },
        "official_citation": "CNCF Cloud Native 5GC Principles; Huawei CloudCore CNF Architecture Guide",
        "community_trap_warning": "",
        "community_key_corrected": False,
        "provenance": "OFFICIAL_SAMPLE",
        "difficulty": 2,
        "tags": ["CNF", "Kubernetes", "containers", "namespaces", "cgroups"],
    },
    {
        "id": "Q124",
        "domain_id": "D6",
        "item_type": "MCQ",
        "stem": "In Kubernetes-hosted Huawei 5GC CNFs (such as CloudUNC and CloudUDG), why is **Multus CNI** (meta-plugin) commonly required in addition to standard single-interface Kubernetes networking?",
        "options": [
            "Because standard Kubernetes gives every Pod only one `eth0` network interface, whereas telecom 5GC Pods require multiple isolated network planes (O&M, SBI, N2 SCTP, N4 PFCP, N3/N6 SR-IOV DPDK)",
            "Because Kubernetes cannot run on Linux without Multus",
            "To replace OpenStack Keystone",
            "To convert HTTP/2 into Diameter",
        ],
        "correct_indices": [0],
        "explanation_right": "Standard Kubernetes CNI attaches a single default `eth0` interface per Pod. Telecom 5GC CNFs require strict plane separation (e.g., `eth0` O&M/Calico, `net1` N2 SCTP, `net2` N4 PFCP, `net3` SR-IOV N3/N6 DPDK), which **Multus CNI** provides via NetworkAttachmentDefinitions.",
        "distractor_analysis": {
            "0": "Correct: Multus attaches multiple isolated network/SR-IOV interfaces per 5GC Pod.",
            "1": "Incorrect: Standard K8s runs fine without Multus for generic web apps.",
            "2": "Incorrect: Multus is a CNI networking meta-plugin, unrelated to Keystone.",
            "3": "Incorrect: Multus operates at L2/L3 Pod interfaces, not L7 protocol conversion.",
        },
        "official_citation": "CNCF Telecom User Group / Kubernetes Multus CNI for 5GC CNFs",
        "community_trap_warning": "",
        "community_key_corrected": False,
        "provenance": "BLUEPRINT_SCENARIO",
        "difficulty": 3,
        "tags": ["Kubernetes", "Multus", "CNI", "SR-IOV", "CNF"],
    },
    {
        "id": "Q125",
        "domain_id": "D6",
        "item_type": "MCQ",
        "stem": "In NFVI / CloudCore O&M, what is the purpose of configuring **Anti-Affinity** rules on OpenStack Nova / Kubernetes pods for active-standby or load-sharing CloudUNC signaling instances?",
        "options": [
            "To pack all redundant instances onto the exact same physical server to save power",
            "To guarantee that redundant VNFC VMs / CNF Pods are scheduled onto **different physical compute hosts** so a single server hardware failure cannot cause a simultaneous dual-node outage",
            "To block SCTP traffic between compute nodes",
            "To disable automated VNF healing",
        ],
        "correct_indices": [1],
        "explanation_right": "**Anti-Affinity** ensures that active and standby (or N+K pool) instances of the same VNFC/CNF are placed on separate physical compute hosts (and racks/availability zones), preventing a single server PSU/motherboard failure from wiping out an entire NE.",
        "distractor_analysis": {
            "0": "Incorrect: Packing instances onto the same host is **Affinity**, which creates a Single Point of Failure!",
            "1": "Correct: Anti-Affinity spreads redundant workloads across distinct physical servers for high availability.",
            "2": "Incorrect: Unrelated to SCTP filtering.",
            "3": "Incorrect: Works alongside automated healing for resilience.",
        },
        "official_citation": "ETSI NFV-REL; OpenStack Nova Server Groups & Kubernetes PodAntiAffinity",
        "community_trap_warning": "Classic wording trap: **Affinity** = put together on same host (e.g., low-latency paired workloads); **Anti-Affinity** = keep apart on DIFFERENT physical hosts for HA!",
        "community_key_corrected": True,
        "provenance": "PUBLIC_WEB_VERIFIED",
        "difficulty": 2,
        "tags": ["Anti-Affinity", "HA", "OpenStack", "Kubernetes", "NFVI"],
    },
])


LABS: list[dict] = [
    {
        "id": "LAB01",
        "domain_id": "D1",
        "title": "UNC Logical IP & Routing Foundation (N2 / N4 / SBI)",
        "ne_type": "UNC",
        "difficulty": 2,
        "scenario": "Commission the Layer-3 transport foundation on a fresh CloudUNC NE by adding logical IPs for N2 (10.10.2.10/24), N4 (10.10.4.10/24), and SBI (10.10.11.10/24), configuring the N2 route toward gNodeB subnet 10.20.0.0/16 via 10.10.2.1, and auditing configured IPs.",
        "initial_state": {"ne": "UNC_01", "ipaddr": [], "iprt": [], "alarms": []},
        "steps": [
            {
                "instruction": "Add logical IP `AMF_N2_IP1` = `10.10.2.10` mask `255.255.255.0` in `VPN_N2` for interface `N2`.",
                "expected_pattern": r"(?=.*AMF_N2_IP1)(?=.*10\.10\.2\.10)(?=.*VPN_N2)ADD\s+IPADDR:",
                "hint": 'ADD IPADDR: IPNAME="AMF_N2_IP1", VPNNAME="VPN_N2", IPADDR="10.10.2.10", MASK="255.255.255.0", INTERFACE="N2";',
                "points": 25,
            },
            {
                "instruction": "Add logical IP `SMF_N4_IP1` = `10.10.4.10` mask `255.255.255.0` in `VPN_N4` for interface `N4`.",
                "expected_pattern": r"(?=.*SMF_N4_IP1)(?=.*10\.10\.4\.10)(?=.*VPN_N4)ADD\s+IPADDR:",
                "hint": 'ADD IPADDR: IPNAME="SMF_N4_IP1", VPNNAME="VPN_N4", IPADDR="10.10.4.10", MASK="255.255.255.0", INTERFACE="N4";',
                "points": 25,
            },
            {
                "instruction": "Add static route in `VPN_N2` for destination `10.20.0.0` mask `255.255.0.0` via nexthop `10.10.2.1`.",
                "expected_pattern": r"ADD\s+IPRT:.*VPN_N2.*10\.20\.0\.0.*10\.10\.2\.1",
                "hint": 'ADD IPRT: VPNNAME="VPN_N2", DSTIP="10.20.0.0", DSTMASK="255.255.0.0", NEXTHOP="10.10.2.1";',
                "points": 30,
            },
            {
                "instruction": "Verify all configured logical IP addresses on CloudUNC.",
                "expected_pattern": r"LST\s+IPADDR:?;?",
                "hint": "LST IPADDR:;",
                "points": 20,
            },
        ],
        "expected_rules": ["VPN_N2 IP configured before SCTP", "VPN_N4 IP configured before PFCP", "N2 route points to gNB subnet"],
        "solution_md": """```mml
ADD IPADDR: IPNAME="AMF_N2_IP1", VPNNAME="VPN_N2", IPADDR="10.10.2.10", MASK="255.255.255.0", INTERFACE="N2";
ADD IPADDR: IPNAME="SMF_N4_IP1", VPNNAME="VPN_N4", IPADDR="10.10.4.10", MASK="255.255.255.0", INTERFACE="N4";
ADD IPRT: VPNNAME="VPN_N2", DSTIP="10.20.0.0", DSTMASK="255.255.0.0", NEXTHOP="10.10.2.1";
LST IPADDR:;
```""",
    },
    {
        "id": "LAB02",
        "domain_id": "D1",
        "title": "UNC AMF Local Identity: GUAMI & 24-Bit TAI Configuration",
        "ne_type": "UNC",
        "difficulty": 2,
        "scenario": "Configure the AMF's global identity (PLMN 460-00, Region 1, Set 10, Pointer 1), add 5G Tracking Area `000101` into group `TAIGRP_SH_01`, and list both objects to confirm alignment.",
        "initial_state": {"ne": "UNC_01", "guami": [], "tai": []},
        "steps": [
            {
                "instruction": "Add local GUAMI with `MCC=460`, `MNC=00`, `AMFREGIONID=1`, `AMFSETID=10`, `AMFPTR=1`.",
                "expected_pattern": r"ADD\s+GUAMI:.*460.*00.*AMFREGIONID=1.*AMFSETID=10.*AMFPTR=1",
                "hint": 'ADD GUAMI: MCC="460", MNC="00", AMFREGIONID=1, AMFSETID=10, AMFPTR=1;',
                "points": 40,
            },
            {
                "instruction": "Add 24-bit 5G Tracking Area `TAC=\"000101\"` under PLMN `460-00` in group `TAIGRP_SH_01`.",
                "expected_pattern": r"ADD\s+TAI:.*460.*00.*000101.*TAIGRP_SH_01",
                "hint": 'ADD TAI: MCC="460", MNC="00", TAC="000101", TAIGRP="TAIGRP_SH_01";',
                "points": 40,
            },
            {
                "instruction": "Audit configured GUAMI and TAI entries.",
                "expected_pattern": r"LST\s+(GUAMI|TAI):?;?",
                "hint": "LST GUAMI:; / LST TAI:;",
                "points": 20,
            },
        ],
        "expected_rules": ["AMF ID = 8b Region + 10b Set + 6b Pointer", "5G TAC uses 6 hex digits (24 bits)"],
        "solution_md": """```mml
ADD GUAMI: MCC="460", MNC="00", AMFREGIONID=1, AMFSETID=10, AMFPTR=1;
ADD TAI: MCC="460", MNC="00", TAC="000101", TAIGRP="TAIGRP_SH_01";
LST GUAMI:;
LST TAI:;
```""",
    },
    {
        "id": "LAB03",
        "domain_id": "D1",
        "title": "UNC N2 Dual-Homed SCTP Host & gNodeB NGAP Bring-Up",
        "ne_type": "UNC",
        "difficulty": 3,
        "scenario": "Configure a dual-homed SCTP host (`AMF_N2_SCTP1`) on CloudUNC listening on NGAP port 38412 (`10.10.2.10` / `10.10.2.11`), add static gNodeB peer `GNB_001` (`10.20.1.50`), and inspect live SCTP and NGAP status.",
        "initial_state": {"ne": "UNC_01", "ipaddr": ["10.10.2.10", "10.10.2.11"], "sctp": []},
        "steps": [
            {
                "instruction": "Create dual-homed SCTP host `AMF_N2_SCTP1` in `VPN_N2` on port `38412` (`NGAP`).",
                "expected_pattern": r"ADD\s+SCTPHOST:.*AMF_N2_SCTP1.*10\.10\.2\.10.*10\.10\.2\.11.*38412",
                "hint": 'ADD SCTPHOST: HOSTNAME="AMF_N2_SCTP1", VPNNAME="VPN_N2", IP1="10.10.2.10", IP2="10.10.2.11", PORT=38412, PROTOCOL="NGAP";',
                "points": 40,
            },
            {
                "instruction": "Add gNodeB SCTP peer `GNB_001` at `10.20.1.50:38412` bound to `AMF_N2_SCTP1`.",
                "expected_pattern": r"ADD\s+SCTPPEER:.*GNB_001.*AMF_N2_SCTP1.*10\.20\.1\.50.*38412",
                "hint": 'ADD SCTPPEER: PEERNAME="GNB_001", HOSTNAME="AMF_N2_SCTP1", PEERIP1="10.20.1.50", PEERPORT=38412;',
                "points": 35,
            },
            {
                "instruction": "Verify live SCTP link and NGAP association states.",
                "expected_pattern": r"DSP\s+(SCTPLNK|NGAP):?;?",
                "hint": "DSP SCTPLNK:; / DSP NGAP:;",
                "points": 25,
            },
        ],
        "expected_rules": ["Port 38412 (not 36412)", "Dual-homed IP1+IP2 for failover", "DSP verifies live state"],
        "solution_md": """```mml
ADD SCTPHOST: HOSTNAME="AMF_N2_SCTP1", VPNNAME="VPN_N2", IP1="10.10.2.10", IP2="10.10.2.11", PORT=38412, PROTOCOL="NGAP";
ADD SCTPPEER: PEERNAME="GNB_001", HOSTNAME="AMF_N2_SCTP1", PEERIP1="10.20.1.50", PEERPORT=38412;
DSP SCTPLNK:;
DSP NGAP:;
```""",
    },
    {
        "id": "LAB04",
        "domain_id": "D1",
        "title": "UNC Network Slice Definition (`ADD PNFNS`) for eMBB & URLLC",
        "ne_type": "UNC",
        "difficulty": 2,
        "scenario": "Configure two 5G Network Slices on CloudUNC: consumer eMBB (`NS_EMBB_01`, SST=1, SD=`010203`) and smart-factory URLLC (`NS_URLLC_01`, SST=2, SD=`AA0011`), then verify configured slices.",
        "initial_state": {"ne": "UNC_01", "pnfns": []},
        "steps": [
            {
                "instruction": "Add eMBB slice `NS_EMBB_01` with `SST=1`, `SD=\"010203\"`.",
                "expected_pattern": r"ADD\s+PNFNS:.*NS_EMBB_01.*SST=1.*010203",
                "hint": 'ADD PNFNS: NSNAME="NS_EMBB_01", SST=1, SD="010203";',
                "points": 40,
            },
            {
                "instruction": "Add URLLC slice `NS_URLLC_01` with `SST=2`, `SD=\"AA0011\"`.",
                "expected_pattern": r"ADD\s+PNFNS:.*NS_URLLC_01.*SST=2.*AA0011",
                "hint": 'ADD PNFNS: NSNAME="NS_URLLC_01", SST=2, SD="AA0011";',
                "points": 40,
            },
            {
                "instruction": "List all configured 5G slices on CloudUNC.",
                "expected_pattern": r"LST\s+PNFNS:?;?",
                "hint": "LST PNFNS:;",
                "points": 20,
            },
        ],
        "expected_rules": ["SST 1=eMBB, SST 2=URLLC", "SD is 6-hex-char (24-bit) string"],
        "solution_md": """```mml
ADD PNFNS: NSNAME="NS_EMBB_01", SST=1, SD="010203";
ADD PNFNS: NSNAME="NS_URLLC_01", SST=2, SD="AA0011";
LST PNFNS:;
```""",
    },
    {
        "id": "LAB05",
        "domain_id": "D1",
        "title": "UNC SMF User Plane Area (`ADD UPAREA`) & Edge UPF Mapping",
        "ne_type": "UNC",
        "difficulty": 2,
        "scenario": "Map metro TAC `000101` to regional UPF `UPF_EAST_01` (`UPA_METRO_EAST`) and industrial campus TAC `000201` to edge MEC UPF `UPF_EDGE_01` (`UPA_FACTORY`), then verify via `LST UPAREA`.",
        "initial_state": {"ne": "UNC_01", "uparea": []},
        "steps": [
            {
                "instruction": "Add UP Area `UPA_METRO_EAST` mapping PLMN `460-00` TAC `000101` to `UPF_EAST_01`.",
                "expected_pattern": r"ADD\s+UPAREA:.*UPA_METRO_EAST.*460.*00.*000101.*UPF_EAST_01",
                "hint": 'ADD UPAREA: UPAREANAME="UPA_METRO_EAST", MCC="460", MNC="00", TAC="000101", UPFNAME="UPF_EAST_01";',
                "points": 40,
            },
            {
                "instruction": "Add MEC UP Area `UPA_FACTORY` mapping PLMN `460-00` TAC `000201` to `UPF_EDGE_01`.",
                "expected_pattern": r"ADD\s+UPAREA:.*UPA_FACTORY.*460.*00.*000201.*UPF_EDGE_01",
                "hint": 'ADD UPAREA: UPAREANAME="UPA_FACTORY", MCC="460", MNC="00", TAC="000201", UPFNAME="UPF_EDGE_01";',
                "points": 40,
            },
            {
                "instruction": "List configured UP Areas to verify SMF topology mapping.",
                "expected_pattern": r"LST\s+UPAREA:?;?",
                "hint": "LST UPAREA:;",
                "points": 20,
            },
        ],
        "expected_rules": ["Each TAC maps cleanly to nearest regional or edge UPF"],
        "solution_md": """```mml
ADD UPAREA: UPAREANAME="UPA_METRO_EAST", MCC="460", MNC="00", TAC="000101", UPFNAME="UPF_EAST_01";
ADD UPAREA: UPAREANAME="UPA_FACTORY", MCC="460", MNC="00", TAC="000201", UPFNAME="UPF_EDGE_01";
LST UPAREA:;
```""",
    },
    {
        "id": "LAB06",
        "domain_id": "D1",
        "title": "UNC SMF DNN Configuration (`ADD PNFDNN`) for Internet & IMS",
        "ne_type": "UNC",
        "difficulty": 3,
        "scenario": "Commission DNN `internet` (`IPV4V6`, `SSC1`, `SMF_POOL`, `POOL_INET_V4`, slice `NS_EMBB_01`) and DNN `ims` (`IPV6`, `SSC1`, `SMF_POOL`, `POOL_IMS_V6`, slice `NS_EMBB_01`), then verify via `LST PNFDNN`.",
        "initial_state": {"ne": "UNC_01", "pnfns": ["NS_EMBB_01"], "pnfdnn": []},
        "steps": [
            {
                "instruction": "Add DNN `internet` with `PDUTYPE=\"IPV4V6\"`, `SSCMODE=\"SSC1\"`, `POOLNAME=\"POOL_INET_V4\"`, `NSNAME=\"NS_EMBB_01\"`.",
                "expected_pattern": r"ADD\s+PNFDNN:.*internet.*IPV4V6.*SSC1.*POOL_INET_V4.*NS_EMBB_01",
                "hint": 'ADD PNFDNN: DNNNAME="internet", PDUTYPE="IPV4V6", SSCMODE="SSC1", IPALLOCMODE="SMF_POOL", POOLNAME="POOL_INET_V4", NSNAME="NS_EMBB_01";',
                "points": 40,
            },
            {
                "instruction": "Add DNN `ims` with `PDUTYPE=\"IPV6\"`, `SSCMODE=\"SSC1\"`, `POOLNAME=\"POOL_IMS_V6\"`, `NSNAME=\"NS_EMBB_01\"`.",
                "expected_pattern": r"ADD\s+PNFDNN:.*ims.*IPV6.*SSC1.*POOL_IMS_V6.*NS_EMBB_01",
                "hint": 'ADD PNFDNN: DNNNAME="ims", PDUTYPE="IPV6", SSCMODE="SSC1", IPALLOCMODE="SMF_POOL", POOLNAME="POOL_IMS_V6", NSNAME="NS_EMBB_01";',
                "points": 40,
            },
            {
                "instruction": "Verify both DNN profiles on CloudUNC.",
                "expected_pattern": r"LST\s+PNFDNN:?;?",
                "hint": "LST PNFDNN:;",
                "points": 20,
            },
        ],
        "expected_rules": ["IMS requires SSC Mode 1 to keep anchor IP during VoNR/EPS FB"],
        "solution_md": """```mml
ADD PNFDNN: DNNNAME="internet", PDUTYPE="IPV4V6", SSCMODE="SSC1", IPALLOCMODE="SMF_POOL", POOLNAME="POOL_INET_V4", NSNAME="NS_EMBB_01";
ADD PNFDNN: DNNNAME="ims", PDUTYPE="IPV6", SSCMODE="SSC1", IPALLOCMODE="SMF_POOL", POOLNAME="POOL_IMS_V6", NSNAME="NS_EMBB_01";
LST PNFDNN:;
```""",
    },
    {
        "id": "LAB07",
        "domain_id": "D1",
        "title": "UNC-to-UDG N4 PFCP Association Commissioning & Verification",
        "ne_type": "UNC",
        "difficulty": 3,
        "scenario": "Configure N4 PFCP peer `UPF_EAST_01` (`10.10.40.10`, UDP `8805`, heartbeat `10s`) on CloudUNC bound to `SMF_N4_IP1`, tighten heartbeat to `5s` via `MOD N4PEER`, and display live PFCP association status.",
        "initial_state": {"ne": "UNC_01", "ipaddr": ["SMF_N4_IP1"], "n4peer": []},
        "steps": [
            {
                "instruction": "Add N4 PFCP peer `UPF_EAST_01` (`10.10.40.10:8805`, `HBTIMER=10`).",
                "expected_pattern": r"ADD\s+N4PEER:.*UPF_EAST_01.*SMF_N4_IP1.*10\.10\.40\.10.*8805",
                "hint": 'ADD N4PEER: PEERNAME="UPF_EAST_01", LOCALIPNAME="SMF_N4_IP1", PEERIP="10.10.40.10", PEERPORT=8805, HBTIMER=10;',
                "points": 40,
            },
            {
                "instruction": "Modify `UPF_EAST_01` heartbeat timer to `5` seconds.",
                "expected_pattern": r"MOD\s+N4PEER:.*UPF_EAST_01.*HBTIMER=5",
                "hint": 'MOD N4PEER: PEERNAME="UPF_EAST_01", HBTIMER=5;',
                "points": 30,
            },
            {
                "instruction": "Verify live PFCP Association state (`NORMAL`).",
                "expected_pattern": r"DSP\s+PFCPNODE:?;?",
                "hint": "DSP PFCPNODE:;",
                "points": 30,
            },
        ],
        "expected_rules": ["UDP port 8805 per TS 29.244", "DSP PFCPNODE checks live association"],
        "solution_md": """```mml
ADD N4PEER: PEERNAME="UPF_EAST_01", LOCALIPNAME="SMF_N4_IP1", PEERIP="10.10.40.10", PEERPORT=8805, HBTIMER=10;
MOD N4PEER: PEERNAME="UPF_EAST_01", HBTIMER=5;
DSP PFCPNODE:;
```""",
    },
    {
        "id": "LAB08",
        "domain_id": "D1",
        "title": "UNC SBI Service Endpoint & Dual-NRF Redundant Registration",
        "ne_type": "UNC",
        "difficulty": 3,
        "scenario": "Define local AMF NFProfile (`HEARTBEATTIMER=60`), expose `Namf_Communication` over HTTPS port `8443`, configure Primary (`10.10.100.10`, Priority 1) and Secondary (`10.10.100.11`, Priority 2) NRF clients, and verify live NRF registration.",
        "initial_state": {"ne": "UNC_01", "ipaddr": ["UNC_SBI_IP1"], "nrf": []},
        "steps": [
            {
                "instruction": "Add local NFProfile for `NFTYPE=\"AMF\"` with `HEARTBEATTIMER=60`.",
                "expected_pattern": r"ADD\s+NFPROFILE:.*NFTYPE=\"?AMF\"?.*HEARTBEATTIMER=60",
                "hint": 'ADD NFPROFILE: NFINSTID="11111111-2222-3333-4444-555555555501", NFTYPE="AMF", PRIORITY=10, CAPACITY=100, HEARTBEATTIMER=60;',
                "points": 25,
            },
            {
                "instruction": "Configure Primary NRF client `NRF_PRI` (`10.10.100.10:8443`, `PRIORITY=1`).",
                "expected_pattern": r"ADD\s+NRFCLIENT:.*NRF_PRI.*10\.10\.100\.10.*8443.*PRIORITY=1",
                "hint": 'ADD NRFCLIENT: CLIENTNAME="NRF_PRI", NRFIP="10.10.100.10", NRFPORT=8443, SCHEME="HTTPS", PRIORITY=1;',
                "points": 30,
            },
            {
                "instruction": "Configure Secondary NRF client `NRF_SEC` (`10.10.100.11:8443`, `PRIORITY=2`).",
                "expected_pattern": r"ADD\s+NRFCLIENT:.*NRF_SEC.*10\.10\.100\.11.*8443.*PRIORITY=2",
                "hint": 'ADD NRFCLIENT: CLIENTNAME="NRF_SEC", NRFIP="10.10.100.11", NRFPORT=8443, SCHEME="HTTPS", PRIORITY=2;',
                "points": 25,
            },
            {
                "instruction": "Verify live NRF registration state (`REGISTERED`).",
                "expected_pattern": r"DSP\s+NRFREG:?;?",
                "hint": "DSP NRFREG:;",
                "points": 20,
            },
        ],
        "expected_rules": ["Lower PRIORITY integer = Primary NRF", "DSP NRFREG confirms HTTP PUT NFRegister succeeded"],
        "solution_md": """```mml
ADD NFPROFILE: NFINSTID="11111111-2222-3333-4444-555555555501", NFTYPE="AMF", PRIORITY=10, CAPACITY=100, HEARTBEATTIMER=60;
ADD NRFCLIENT: CLIENTNAME="NRF_PRI", NRFIP="10.10.100.10", NRFPORT=8443, SCHEME="HTTPS", PRIORITY=1;
ADD NRFCLIENT: CLIENTNAME="NRF_SEC", NRFIP="10.10.100.11", NRFPORT=8443, SCHEME="HTTPS", PRIORITY=2;
DSP NRFREG:;
```""",
    },
    {
        "id": "LAB09",
        "domain_id": "D1",
        "title": "UDG (UPF) End-to-End Plane Commissioning: N3, N4, N6 & UE IP Pool",
        "ne_type": "UDG",
        "difficulty": 3,
        "scenario": "Commission CloudUDG (`UPF_EAST_01`): add logical IPs for N3 (`10.10.30.10`), N4 (`10.10.40.10`), and N6 (`10.10.60.10`), add SMF PFCP peer (`10.10.4.10:8805`), add UE IP Pool `POOL_INET_V4` (`100.64.0.1–100.64.255.254`), and configure N6 default route via `10.10.60.1`.",
        "initial_state": {"ne": "UDG_01", "ipaddr": [], "ippool": [], "pfcppeer": []},
        "steps": [
            {
                "instruction": "Add UDG N3 (`10.10.30.10`) and N4 (`10.10.40.10`) logical IPs.",
                "expected_pattern": r"ADD\s+IPADDR:.*UPF_N[34]_IP1.*10\.10\.[34]0\.10",
                "hint": 'ADD IPADDR: IPNAME="UPF_N3_IP1", VPNNAME="VPN_N3", IPADDR="10.10.30.10", MASK="255.255.255.0", INTERFACE="N3";',
                "points": 25,
            },
            {
                "instruction": "Add SMF PFCP peer `SMF_UNC_01` (`10.10.4.10:8805`) bound to `UPF_N4_IP1`.",
                "expected_pattern": r"ADD\s+PFCPPEER:.*SMF_UNC_01.*UPF_N4_IP1.*10\.10\.4\.10.*8805",
                "hint": 'ADD PFCPPEER: PEERNAME="SMF_UNC_01", LOCALIPNAME="UPF_N4_IP1", PEERIP="10.10.4.10", PEERPORT=8805;',
                "points": 25,
            },
            {
                "instruction": "Configure UE IPv4 Pool `POOL_INET_V4` (`100.64.0.1`–`100.64.255.254`) for DNN `internet`.",
                "expected_pattern": r"ADD\s+IPPOOL:.*POOL_INET_V4.*100\.64\.0\.1.*100\.64\.255\.254.*internet",
                "hint": 'ADD IPPOOL: POOLNAME="POOL_INET_V4", STARTIP="100.64.0.1", ENDIP="100.64.255.254", MASK="255.255.0.0", DNN="internet";',
                "points": 25,
            },
            {
                "instruction": "Configure N6 default route (`0.0.0.0/0`) via `10.10.60.1` in `VPN_N6` and check live PFCP peer status.",
                "expected_pattern": r"(ADD\s+IPRT:.*VPN_N6.*0\.0\.0\.0.*10\.10\.60\.1|DSP\s+PFCPPEER)",
                "hint": 'ADD IPRT: VPNNAME="VPN_N6", DSTIP="0.0.0.0", DSTMASK="0.0.0.0", NEXTHOP="10.10.60.1"; / DSP PFCPPEER:;',
                "points": 25,
            },
        ],
        "expected_rules": ["Separate VPNs for N3/N4/N6", "Non-overlapping IP pool per UPF", "N6 default route required"],
        "solution_md": """```mml
ADD IPADDR: IPNAME="UPF_N3_IP1", VPNNAME="VPN_N3", IPADDR="10.10.30.10", MASK="255.255.255.0", INTERFACE="N3";
ADD IPADDR: IPNAME="UPF_N4_IP1", VPNNAME="VPN_N4", IPADDR="10.10.40.10", MASK="255.255.255.0", INTERFACE="N4";
ADD IPADDR: IPNAME="UPF_N6_IP1", VPNNAME="VPN_N6", IPADDR="10.10.60.10", MASK="255.255.255.0", INTERFACE="N6";
ADD PFCPPEER: PEERNAME="SMF_UNC_01", LOCALIPNAME="UPF_N4_IP1", PEERIP="10.10.4.10", PEERPORT=8805;
ADD IPPOOL: POOLNAME="POOL_INET_V4", STARTIP="100.64.0.1", ENDIP="100.64.255.254", MASK="255.255.0.0", DNN="internet";
ADD IPRT: VPNNAME="VPN_N6", DSTIP="0.0.0.0", DSTMASK="0.0.0.0", NEXTHOP="10.10.60.1";
DSP PFCPPEER:;
```""",
    },
    {
        "id": "LAB10",
        "domain_id": "D1",
        "title": "UDM Subscriber Authentication Provisioning (`ADD KI`) & SUCI Key (`ADD HNKEY`)",
        "ne_type": "UDM",
        "difficulty": 3,
        "scenario": "On CloudUDM, provision Home Network Private Key ID `1` for ECIES `PROFILE_A` (Curve25519), add subscriber `IMSI=460001234567890` with Milenage `KIVALUE` and `OPCVALUE`, and verify with `LST KI`.",
        "initial_state": {"ne": "UDM_01", "hnkey": [], "ki": []},
        "steps": [
            {
                "instruction": "Add SIDF Home Network Private Key `KEYID=1`, `SCHEME=\"PROFILE_A\"`.",
                "expected_pattern": r"ADD\s+HNKEY:.*KEYID=1.*PROFILE_A",
                "hint": 'ADD HNKEY: KEYID=1, SCHEME="PROFILE_A", PRIVKEY="0123456789ABCDEF0123456789ABCDEF0123456789ABCDEF0123456789ABCDEF";',
                "points": 35,
            },
            {
                "instruction": "Provision subscriber key via `ADD KI` for `IMSI=\"460001234567890\"` using `MILENAGE` and `OPC`.",
                "expected_pattern": r"ADD\s+KI:.*460001234567890.*MILENAGE.*OPC",
                "hint": 'ADD KI: IMSI="460001234567890", KIVALUE="00112233445566778899AABBCCDDEEFF", KTYPE="MILENAGE", OPCTYPE="OPC", OPCVALUE="A1B2C3D4E5F60718293A4B5C6D7E8F90", SQN="000000000000";',
                "points": 45,
            },
            {
                "instruction": "Query provisioned authentication record using `LST KI`.",
                "expected_pattern": r"LST\s+KI:.*460001234567890",
                "hint": 'LST KI: IMSI="460001234567890";',
                "points": 20,
            },
        ],
        "expected_rules": ["Profile A = Curve25519", "Ki + OPc mismatch causes 5GMM #20 MAC failure"],
        "solution_md": """```mml
ADD HNKEY: KEYID=1, SCHEME="PROFILE_A", PRIVKEY="0123456789ABCDEF0123456789ABCDEF0123456789ABCDEF0123456789ABCDEF";
ADD KI: IMSI="460001234567890", KIVALUE="00112233445566778899AABBCCDDEEFF", KTYPE="MILENAGE", OPCTYPE="OPC", OPCVALUE="A1B2C3D4E5F60718293A4B5C6D7E8F90", SQN="000000000000";
LST KI: IMSI="460001234567890";
```""",
    },
    {
        "id": "LAB11",
        "domain_id": "D1",
        "title": "UDM 5G Subscription Profile (`ADD 5GSUB` + `ADD SMDATA` for Internet & VoNR IMS)",
        "ne_type": "UDM",
        "difficulty": 3,
        "scenario": "Provision full 5G SA subscription for `SUPI=imsi-460001234567890` (`UEAMBRDL=1000000` kbps), bind default eMBB slice (`SST=1, SD=010203`) with default DNN `internet` (`5QI=9`) and IMS DNN `ims` (`5QI=5`), and verify.",
        "initial_state": {"ne": "UDM_01", "ki": ["460001234567890"], "5gsub": []},
        "steps": [
            {
                "instruction": "Create 5G base subscriber via `ADD 5GSUB` with `SUPI=\"imsi-460001234567890\"` and `UEAMBRDL=1000000`.",
                "expected_pattern": r"ADD\s+5GSUB:.*imsi-460001234567890.*UEAMBRDL=1000000",
                "hint": 'ADD 5GSUB: SUPI="imsi-460001234567890", GPSI="msisdn-8613900000001", UEAMBRUL=500000, UEAMBRDL=1000000;',
                "points": 30,
            },
            {
                "instruction": "Bind default slice `SST=1, SD=\"010203\"` and default DNN `internet` (`DEF5QI=9`) via `ADD SMDATA`.",
                "expected_pattern": r"ADD\s+SMDATA:.*imsi-460001234567890.*SST=1.*010203.*internet.*DEF5QI=9",
                "hint": 'ADD SMDATA: SUPI="imsi-460001234567890", SST=1, SD="010203", DEFAULTSLICE="YES", DNN="internet", DEFAULTDNN="YES", DEF5QI=9, ARP=8, SESSAMBRUL=500000, SESSAMBRDL=1000000;',
                "points": 30,
            },
            {
                "instruction": "Bind VoNR IMS DNN `ims` with default signaling `DEF5QI=5` (`ARP=1`) via `ADD SMDATA`.",
                "expected_pattern": r"ADD\s+SMDATA:.*imsi-460001234567890.*ims.*DEF5QI=5",
                "hint": 'ADD SMDATA: SUPI="imsi-460001234567890", SST=1, SD="010203", DEFAULTSLICE="NO", DNN="ims", DEFAULTDNN="NO", DEF5QI=5, ARP=1, SESSAMBRUL=50000, SESSAMBRDL=50000;',
                "points": 25,
            },
            {
                "instruction": "Verify subscription data via `LST SMDATA`.",
                "expected_pattern": r"LST\s+SMDATA:.*460001234567890",
                "hint": 'LST SMDATA: SUPI="imsi-460001234567890";',
                "points": 15,
            },
        ],
        "expected_rules": ["Default slice prevents Cause #62", "IMS default 5QI MUST be 5 (never 1)"],
        "solution_md": """```mml
ADD 5GSUB: SUPI="imsi-460001234567890", GPSI="msisdn-8613900000001", UEAMBRUL=500000, UEAMBRDL=1000000;
ADD SMDATA: SUPI="imsi-460001234567890", SST=1, SD="010203", DEFAULTSLICE="YES", DNN="internet", DEFAULTDNN="YES", DEF5QI=9, ARP=8, SESSAMBRUL=500000, SESSAMBRDL=1000000;
ADD SMDATA: SUPI="imsi-460001234567890", SST=1, SD="010203", DEFAULTSLICE="NO", DNN="ims", DEFAULTDNN="NO", DEF5QI=5, ARP=1, SESSAMBRUL=50000, SESSAMBRDL=50000;
LST SMDATA: SUPI="imsi-460001234567890";
```""",
    },
    {
        "id": "LAB12",
        "domain_id": "D1",
        "title": "SPS / UPCF Complete Diameter Stack (`DMPEER -> DMLKS -> DMLNK -> DMRT`)",
        "ne_type": "SPS",
        "difficulty": 4,
        "scenario": "Commission a load-sharing Diameter Rx connection on CloudSPS toward P-CSCF/DRA peer `DRA_CORE_01`: add `DMPEER`, create `DMLKS` (`LOADSHARE`), add redundant SCTP `DMLNK`s on port `3868`, add `DMRT` for Rx App-ID `16777236`, and check `DSP DMLNK`.",
        "initial_state": {"ne": "SPS_01", "ipaddr": ["10.10.50.10", "10.10.50.11"], "dmpeer": []},
        "steps": [
            {
                "instruction": "Add Diameter Peer `DRA_CORE_01` (`dra01.epc.mnc000.mcc460.3gppnetwork.org`).",
                "expected_pattern": r"ADD\s+DMPEER:.*DRA_CORE_01.*dra01\.epc\.mnc000\.mcc460\.3gppnetwork\.org",
                "hint": 'ADD DMPEER: PEERNAME="DRA_CORE_01", HOSTNAME="dra01.epc.mnc000.mcc460.3gppnetwork.org", REALM="epc.mnc000.mcc460.3gppnetwork.org";',
                "points": 25,
            },
            {
                "instruction": "Create Link Set `LKS_DRA_01` bound to `DRA_CORE_01` with `WORKMODE=\"LOADSHARE\"`.",
                "expected_pattern": r"ADD\s+DMLKS:.*LKS_DRA_01.*DRA_CORE_01.*LOADSHARE",
                "hint": 'ADD DMLKS: LKSNAME="LKS_DRA_01", PEERNAME="DRA_CORE_01", WORKMODE="LOADSHARE";',
                "points": 25,
            },
            {
                "instruction": "Add SCTP Diameter Link `LNK_DRA_01A` (`10.10.50.10:3868` -> `10.10.51.10:3868`, `ROLE=\"CLIENT\"`).",
                "expected_pattern": r"ADD\s+DMLNK:.*LNK_DRA_01A.*LKS_DRA_01.*SCTP.*3868.*10\.10\.51\.10",
                "hint": 'ADD DMLNK: LNKNAME="LNK_DRA_01A", LKSNAME="LKS_DRA_01", PROTOCOL="SCTP", LOCALIP="10.10.50.10", LOCALPORT=3868, PEERIP="10.10.51.10", PEERPORT=3868, ROLE="CLIENT";',
                "points": 25,
            },
            {
                "instruction": "Add Diameter Route `RT_RX_IMS` for `APPID=16777236` pointing to `LKS_DRA_01`, then run `DSP DMLNK`.",
                "expected_pattern": r"(ADD\s+DMRT:.*RT_RX_IMS.*16777236.*LKS_DRA_01|DSP\s+DMLNK)",
                "hint": 'ADD DMRT: RTNAME="RT_RX_IMS", DSTREALM="ims.mnc000.mcc460.3gppnetwork.org", APPID=16777236, LKSNAME="LKS_DRA_01", PRIORITY=1;',
                "points": 25,
            },
        ],
        "expected_rules": ["Strict creation order: DMPEER -> DMLKS -> DMLNK -> DMRT", "Rx App-ID = 16777236"],
        "solution_md": """```mml
ADD DMPEER: PEERNAME="DRA_CORE_01", HOSTNAME="dra01.epc.mnc000.mcc460.3gppnetwork.org", REALM="epc.mnc000.mcc460.3gppnetwork.org";
ADD DMLKS: LKSNAME="LKS_DRA_01", PEERNAME="DRA_CORE_01", WORKMODE="LOADSHARE";
ADD DMLNK: LNKNAME="LNK_DRA_01A", LKSNAME="LKS_DRA_01", PROTOCOL="SCTP", LOCALIP="10.10.50.10", LOCALPORT=3868, PEERIP="10.10.51.10", PEERPORT=3868, ROLE="CLIENT";
ADD DMRT: RTNAME="RT_RX_IMS", DSTREALM="ims.mnc000.mcc460.3gppnetwork.org", APPID=16777236, LKSNAME="LKS_DRA_01", PRIORITY=1;
DSP DMLNK:;
```""",
    },
    {
        "id": "LAB13",
        "domain_id": "D1",
        "title": "Clean Decommissioning: Reverse-Order Diameter Removal (`RMV`)",
        "ne_type": "SPS",
        "difficulty": 3,
        "scenario": "Decommission legacy Diameter peer `DRA_OLD_01` (route `RT_OLD_GX`, link `LNK_OLD_A`, linkset `LKS_OLD_01`, peer `DRA_OLD_01`, logical IP `SPS_OLD_IP`) without triggering object-in-use errors.",
        "initial_state": {"ne": "SPS_01", "dmrt": ["RT_OLD_GX"], "dmlnk": ["LNK_OLD_A"], "dmlks": ["LKS_OLD_01"], "dmpeer": ["DRA_OLD_01"], "ipaddr": ["SPS_OLD_IP"]},
        "steps": [
            {
                "instruction": "Step 1: Remove Diameter Route `RT_OLD_GX`.",
                "expected_pattern": r"RMV\s+DMRT:.*RT_OLD_GX",
                "hint": 'RMV DMRT: RTNAME="RT_OLD_GX";',
                "points": 20,
            },
            {
                "instruction": "Step 2: Remove Diameter Link `LNK_OLD_A`.",
                "expected_pattern": r"RMV\s+DMLNK:.*LNK_OLD_A",
                "hint": 'RMV DMLNK: LNKNAME="LNK_OLD_A";',
                "points": 20,
            },
            {
                "instruction": "Step 3: Remove Diameter Link Set `LKS_OLD_01`.",
                "expected_pattern": r"RMV\s+DMLKS:.*LKS_OLD_01",
                "hint": 'RMV DMLKS: LKSNAME="LKS_OLD_01";',
                "points": 20,
            },
            {
                "instruction": "Step 4: Remove Diameter Peer `DRA_OLD_01` and Logical IP `SPS_OLD_IP`.",
                "expected_pattern": r"RMV\s+(DMPEER:.*DRA_OLD_01|IPADDR:.*SPS_OLD_IP)",
                "hint": 'RMV DMPEER: PEERNAME="DRA_OLD_01"; then RMV IPADDR: IPNAME="SPS_OLD_IP";',
                "points": 40,
            },
        ],
        "expected_rules": ["Exact reverse order: DMRT -> DMLNK -> DMLKS -> DMPEER -> IPADDR"],
        "solution_md": """```mml
RMV DMRT: RTNAME="RT_OLD_GX";
RMV DMLNK: LNKNAME="LNK_OLD_A";
RMV DMLKS: LKSNAME="LKS_OLD_01";
RMV DMPEER: PEERNAME="DRA_OLD_01";
RMV IPADDR: IPNAME="SPS_OLD_IP";
```""",
    },
    {
        "id": "LAB14",
        "domain_id": "D1",
        "title": "UPCF VoNR Dedicated Voice Policy Rule (`ADD PCCRULE` 5QI=1) & BSF Verification",
        "ne_type": "UPCF",
        "difficulty": 3,
        "scenario": "Configure a dynamic VoNR conversational voice PCC rule (`PCC_VONR_VOICE`, `QOS5QI=1`, `ARP=2`, `GBRUL=64`, `GBRDL=64`, `MBRUL=128`, `MBRDL=128`) on CloudUPCF, update `MBRDL` to `256` for EVS-SWB codec, and audit active rules & NRF registration.",
        "initial_state": {"ne": "UPCF_01", "pccrule": []},
        "steps": [
            {
                "instruction": "Add VoNR voice PCC rule `PCC_VONR_VOICE` with `QOS5QI=1`, `ARP=2`, `GBRUL=64`, `GBRDL=64`.",
                "expected_pattern": r"ADD\s+PCCRULE:.*PCC_VONR_VOICE.*QOS5QI=1.*ARP=2.*GBRUL=64.*GBRDL=64",
                "hint": 'ADD PCCRULE: RULENAME="PCC_VONR_VOICE", QOS5QI=1, ARP=2, GBRUL=64, GBRDL=64, MBRUL=128, MBRDL=128, PRECEDENCE=10;',
                "points": 45,
            },
            {
                "instruction": "Modify `PCC_VONR_VOICE` to raise `MBRUL=256`, `MBRDL=256` for EVS-SWB HD voice.",
                "expected_pattern": r"MOD\s+PCCRULE:.*PCC_VONR_VOICE.*MBRDL=256",
                "hint": 'MOD PCCRULE: RULENAME="PCC_VONR_VOICE", MBRUL=256, MBRDL=256;',
                "points": 35,
            },
            {
                "instruction": "List configured PCC rules and check NRF registration status.",
                "expected_pattern": r"(LST\s+PCCRULE|DSP\s+NRFREG)",
                "hint": "LST PCCRULE:; / DSP NRFREG:;",
                "points": 20,
            },
        ],
        "expected_rules": ["VoNR media uses 5QI=1 GBR", "Lower PRECEDENCE integer = evaluated first"],
        "solution_md": """```mml
ADD PCCRULE: RULENAME="PCC_VONR_VOICE", QOS5QI=1, ARP=2, GBRUL=64, GBRDL=64, MBRUL=128, MBRDL=128, PRECEDENCE=10;
MOD PCCRULE: RULENAME="PCC_VONR_VOICE", MBRUL=256, MBRDL=256;
LST PCCRULE:;
DSP NRFREG:;
```""",
    },
    {
        "id": "LAB15",
        "domain_id": "D1",
        "title": "UNC N26 4G/5G Interworking Peer Commissioning (AMF <-> MME)",
        "ne_type": "UNC",
        "difficulty": 3,
        "scenario": "Enable seamless EPS Fallback & 4G/5G handover on CloudUNC by adding logical IP `AMF_N26_IP1` (`10.10.26.10`), configuring peer 4G MME `MME_METRO_01` (`10.10.26.50`, UDP `2123`), and verifying N26 peer configuration.",
        "initial_state": {"ne": "UNC_01", "n26peer": []},
        "steps": [
            {
                "instruction": "Add logical IP `AMF_N26_IP1` = `10.10.26.10/24` in `VPN_N26` for interface `N26`.",
                "expected_pattern": r"ADD\s+IPADDR:.*AMF_N26_IP1.*VPN_N26.*10\.10\.26\.10",
                "hint": 'ADD IPADDR: IPNAME="AMF_N26_IP1", VPNNAME="VPN_N26", IPADDR="10.10.26.10", MASK="255.255.255.0", INTERFACE="N26";',
                "points": 35,
            },
            {
                "instruction": "Add N26 peer `MME_METRO_01` (`10.10.26.50`, GTPv2-C port `2123`).",
                "expected_pattern": r"ADD\s+N26PEER:.*MME_METRO_01.*10\.10\.26\.50.*2123",
                "hint": 'ADD N26PEER: PEERNAME="MME_METRO_01", LOCALIPNAME="AMF_N26_IP1", PEERIP="10.10.26.50", PEERPORT=2123, MMEGI=32768, MMEC=1;',
                "points": 45,
            },
            {
                "instruction": "Verify N26 peer entries via `LST N26PEER`.",
                "expected_pattern": r"LST\s+N26PEER:?;?",
                "hint": "LST N26PEER:;",
                "points": 20,
            },
        ],
        "expected_rules": ["N26 runs GTPv2-C on UDP 2123", "Maps target 4G MMEGI/MMEC"],
        "solution_md": """```mml
ADD IPADDR: IPNAME="AMF_N26_IP1", VPNNAME="VPN_N26", IPADDR="10.10.26.10", MASK="255.255.255.0", INTERFACE="N26";
ADD N26PEER: PEERNAME="MME_METRO_01", LOCALIPNAME="AMF_N26_IP1", PEERIP="10.10.26.50", PEERPORT=2123, MMEGI=32768, MMEC=1;
LST N26PEER:;
```""",
    },
    {
        "id": "LAB16",
        "domain_id": "D2",
        "title": "Fault Lab: 5GMM Cause #20 (MAC Failure) Diagnosis & `MOD KI` Fix",
        "ne_type": "UDM",
        "difficulty": 3,
        "scenario": "Subscriber `460001234567899` fails Initial Registration with `5GMM Cause #20 (MAC failure)`. Inspection reveals `OPCVALUE` was mistyped (`FFFF...` instead of `A1B2C3D4E5F60718293A4B5C6D7E8F90`). Query the record, fix it with `MOD KI`, and re-verify.",
        "initial_state": {"ne": "UDM_01", "ki": [{"imsi": "460001234567899", "opc": "FFFFFFFFFFFFFFFFFFFFFFFFFFFFFFFF"}], "trace_error": "5GMM #20 MAC failure"},
        "steps": [
            {
                "instruction": "Inspect the current subscriber key record on CloudUDM via `LST KI`.",
                "expected_pattern": r"LST\s+KI:.*460001234567899",
                "hint": 'LST KI: IMSI="460001234567899";',
                "points": 30,
            },
            {
                "instruction": "Correct `OPCVALUE` to `A1B2C3D4E5F60718293A4B5C6D7E8F90` using `MOD KI`.",
                "expected_pattern": r"MOD\s+KI:.*460001234567899.*A1B2C3D4E5F60718293A4B5C6D7E8F90",
                "hint": 'MOD KI: IMSI="460001234567899", OPCVALUE="A1B2C3D4E5F60718293A4B5C6D7E8F90";',
                "points": 50,
            },
            {
                "instruction": "Re-verify updated Ki/OPc record via `LST KI`.",
                "expected_pattern": r"LST\s+KI:.*460001234567899",
                "hint": 'LST KI: IMSI="460001234567899";',
                "points": 20,
            },
        ],
        "expected_rules": ["5GMM #20 = Ki/OPc mismatch", "MOD KI repairs in place without deleting subscriber"],
        "solution_md": """```mml
LST KI: IMSI="460001234567899";
MOD KI: IMSI="460001234567899", OPCVALUE="A1B2C3D4E5F60718293A4B5C6D7E8F90";
LST KI: IMSI="460001234567899";
```""",
    },
    {
        "id": "LAB17",
        "domain_id": "D2",
        "title": "Fault Lab: N4 PFCP Cause 77 (`No established PFCP Association`) Recovery",
        "ne_type": "UNC",
        "difficulty": 4,
        "scenario": "All PDU Sessions toward `UPF_EAST_01` fail with `PFCP Cause 77`. `DSP PFCPNODE` shows `DOWN`, and `LST N4PEER` reveals a typo in `PEERIP` (`10.10.40.99` instead of `10.10.40.10`). Inspect alarms/status, correct `PEERIP`, and verify recovery.",
        "initial_state": {"ne": "UNC_01", "alarms": ["CRITICAL: N4 PFCP Association Down (UPF_EAST_01)"], "n4peer": [{"name": "UPF_EAST_01", "peerip": "10.10.40.99"}]},
        "steps": [
            {
                "instruction": "Inspect active alarms and live PFCP association status.",
                "expected_pattern": r"(LST\s+ALM|DSP\s+PFCPNODE)",
                "hint": "LST ALM:; / DSP PFCPNODE:;",
                "points": 25,
            },
            {
                "instruction": "List configured N4 peer parameters to spot the mistyped `PEERIP`.",
                "expected_pattern": r"LST\s+N4PEER:?;?",
                "hint": "LST N4PEER:;",
                "points": 25,
            },
            {
                "instruction": "Fix `UPF_EAST_01` `PEERIP` to `10.10.40.10` using `MOD N4PEER`.",
                "expected_pattern": r"MOD\s+N4PEER:.*UPF_EAST_01.*10\.10\.40\.10",
                "hint": 'MOD N4PEER: PEERNAME="UPF_EAST_01", PEERIP="10.10.40.10";',
                "points": 35,
            },
            {
                "instruction": "Confirm association returned to `NORMAL` via `DSP PFCPNODE`.",
                "expected_pattern": r"DSP\s+PFCPNODE:?;?",
                "hint": "DSP PFCPNODE:;",
                "points": 15,
            },
        ],
        "expected_rules": ["PFCP Cause 77 = no active PFCP Association", "Always verify recovery with DSP"],
        "solution_md": """```mml
LST ALM:;
DSP PFCPNODE:;
LST N4PEER:;
MOD N4PEER: PEERNAME="UPF_EAST_01", PEERIP="10.10.40.10";
DSP PFCPNODE:;
```""",
    },
    {
        "id": "LAB18",
        "domain_id": "D2",
        "title": "Fault Lab: 5GSM Cause #27 (`Missing or Unknown DNN`) on Enterprise Slice",
        "ne_type": "UNC",
        "difficulty": 3,
        "scenario": "Enterprise UEs on slice `NS_URLLC_01` (`SST=2, SD=AA0011`) fail PDU Session setup to DNN `mec.port` with `5GSM Cause #27`. `LST PNFDNN` confirms `mec.port` was never created on UNC SMF. Inspect `LST PNFDNN`, add `mec.port`, and verify.",
        "initial_state": {"ne": "UNC_01", "pnfns": ["NS_URLLC_01"], "pnfdnn": ["internet", "ims"], "trace_error": "5GSM #27 Missing or unknown DNN"},
        "steps": [
            {
                "instruction": "Audit existing DNN definitions on CloudUNC via `LST PNFDNN`.",
                "expected_pattern": r"LST\s+PNFDNN:?;?",
                "hint": "LST PNFDNN:;",
                "points": 25,
            },
            {
                "instruction": "Add missing DNN `mec.port` (`PDUTYPE=\"IPV4\"`, `SSCMODE=\"SSC3\"`, `POOLNAME=\"POOL_MEC\"`, `NSNAME=\"NS_URLLC_01\"`).",
                "expected_pattern": r"ADD\s+PNFDNN:.*mec\.port.*IPV4.*SSC3.*NS_URLLC_01",
                "hint": 'ADD PNFDNN: DNNNAME="mec.port", PDUTYPE="IPV4", SSCMODE="SSC3", IPALLOCMODE="SMF_POOL", POOLNAME="POOL_MEC", NSNAME="NS_URLLC_01";',
                "points": 55,
            },
            {
                "instruction": "Verify `mec.port` is now listed in `LST PNFDNN`.",
                "expected_pattern": r"LST\s+PNFDNN:?;?",
                "hint": "LST PNFDNN:;",
                "points": 20,
            },
        ],
        "expected_rules": ["5GSM #27 = missing DNN on SMF PNFDNN or UDM SMDATA"],
        "solution_md": """```mml
LST PNFDNN:;
ADD PNFDNN: DNNNAME="mec.port", PDUTYPE="IPV4", SSCMODE="SSC3", IPALLOCMODE="SMF_POOL", POOLNAME="POOL_MEC", NSNAME="NS_URLLC_01";
LST PNFDNN:;
```""",
    },
    {
        "id": "LAB19",
        "domain_id": "D2",
        "title": "Fault Lab: 5GMM Cause #62 (`No Network Slices Available`) Slice Alignment",
        "ne_type": "UNC",
        "difficulty": 3,
        "scenario": "A fleet of V2X connected vehicles (`SST=4, SD=000040`) fails Registration with `5GMM Cause #62`. CloudUDM already has the slice subscribed, and gNodeB broadcasts `SST=4, SD=000040`, but CloudUNC lacks the `PNFNS` entry. Audit `LST PNFNS`, add `NS_V2X_01`, and verify.",
        "initial_state": {"ne": "UNC_01", "pnfns": ["NS_EMBB_01"], "trace_error": "5GMM #62 No network slices available"},
        "steps": [
            {
                "instruction": "Check currently configured slices on CloudUNC via `LST PNFNS`.",
                "expected_pattern": r"LST\s+PNFNS:?;?",
                "hint": "LST PNFNS:;",
                "points": 30,
            },
            {
                "instruction": "Add missing V2X slice `NS_V2X_01` with `SST=4`, `SD=\"000040\"`.",
                "expected_pattern": r"ADD\s+PNFNS:.*NS_V2X_01.*SST=4.*000040",
                "hint": 'ADD PNFNS: NSNAME="NS_V2X_01", SST=4, SD="000040";',
                "points": 50,
            },
            {
                "instruction": "Confirm slice alignment via `LST PNFNS`.",
                "expected_pattern": r"LST\s+PNFNS:?;?",
                "hint": "LST PNFNS:;",
                "points": 20,
            },
        ],
        "expected_rules": ["SST=4 is standardized V2X per TS 23.501", "Slice must align across gNB, AMF/UNC, NSSF, and UDM"],
        "solution_md": """```mml
LST PNFNS:;
ADD PNFNS: NSNAME="NS_V2X_01", SST=4, SD="000040";
LST PNFNS:;
```""",
    },
    {
        "id": "LAB20",
        "domain_id": "D2",
        "title": "Fault Lab: 5GMM Cause #12 (`Tracking Area Not Allowed`) Missing 24-Bit TAC",
        "ne_type": "UNC",
        "difficulty": 2,
        "scenario": "UEs roaming into a newly integrated 5G site (`TAC=000305`) fail Mobility Registration Update with `5GMM Cause #12`. Check `LST TAI`, add the missing 24-bit TAC under `460-00` (`TAIGRP_WEST_01`), and map its `UPAREA` to `UPF_WEST_01`.",
        "initial_state": {"ne": "UNC_01", "tai": ["000101"], "trace_error": "5GMM #12 Tracking area not allowed"},
        "steps": [
            {
                "instruction": "Inspect configured TAIs on CloudUNC via `LST TAI`.",
                "expected_pattern": r"LST\s+TAI:?;?",
                "hint": "LST TAI:;",
                "points": 25,
            },
            {
                "instruction": "Add 24-bit TAC `000305` under PLMN `460-00` into `TAIGRP_WEST_01`.",
                "expected_pattern": r"ADD\s+TAI:.*460.*00.*000305.*TAIGRP_WEST_01",
                "hint": 'ADD TAI: MCC="460", MNC="00", TAC="000305", TAIGRP="TAIGRP_WEST_01";',
                "points": 40,
            },
            {
                "instruction": "Map `000305` to `UPF_WEST_01` via `ADD UPAREA` so new UEs can establish PDU sessions.",
                "expected_pattern": r"ADD\s+UPAREA:.*000305.*UPF_WEST_01",
                "hint": 'ADD UPAREA: UPAREANAME="UPA_WEST_01", MCC="460", MNC="00", TAC="000305", UPFNAME="UPF_WEST_01";',
                "points": 35,
            },
        ],
        "expected_rules": ["Adding TAI fixes Registration #12", "Adding UPAREA ensures UPF selection succeeds"],
        "solution_md": """```mml
LST TAI:;
ADD TAI: MCC="460", MNC="00", TAC="000305", TAIGRP="TAIGRP_WEST_01";
ADD UPAREA: UPAREANAME="UPA_WEST_01", MCC="460", MNC="00", TAC="000305", UPFNAME="UPF_WEST_01";
```""",
    },
    {
        "id": "LAB21",
        "domain_id": "D2",
        "title": "Fault Lab: Diameter Link Stuck DOWN (Both Peers Configured CLIENT)",
        "ne_type": "SPS",
        "difficulty": 3,
        "scenario": "On CloudSPS, `DSP DMLNK` shows `LNK_PCSCF_01` stuck `DOWN`. Both P-CSCF and CloudSPS were mistakenly configured as `ROLE=\"CLIENT\"`. Inspect `DSP DMLNK` / `LST DMLNK`, change CloudSPS side to `ROLE=\"SERVER\"`, and verify link recovery.",
        "initial_state": {"ne": "SPS_01", "dmlnk": [{"name": "LNK_PCSCF_01", "role": "CLIENT", "state": "DOWN"}]},
        "steps": [
            {
                "instruction": "Inspect live Diameter link state and static link config (`DSP DMLNK` / `LST DMLNK`).",
                "expected_pattern": r"(DSP|LST)\s+DMLNK:?;?",
                "hint": "DSP DMLNK:; / LST DMLNK:;",
                "points": 30,
            },
            {
                "instruction": "Modify `LNK_PCSCF_01` to `ROLE=\"SERVER\"` via `MOD DMLNK`.",
                "expected_pattern": r"MOD\s+DMLNK:.*LNK_PCSCF_01.*ROLE=\"?SERVER\"?",
                "hint": 'MOD DMLNK: LNKNAME="LNK_PCSCF_01", ROLE="SERVER";',
                "points": 50,
            },
            {
                "instruction": "Verify Diameter link transitioned to `OPEN` via `DSP DMLNK`.",
                "expected_pattern": r"DSP\s+DMLNK:?;?",
                "hint": "DSP DMLNK:;",
                "points": 20,
            },
        ],
        "expected_rules": ["One Diameter peer must listen as SERVER on port 3868"],
        "solution_md": """```mml
DSP DMLNK:;
LST DMLNK:;
MOD DMLNK: LNKNAME="LNK_PCSCF_01", ROLE="SERVER";
DSP DMLNK:;
```""",
    },
    {
        "id": "LAB22",
        "domain_id": "D2",
        "title": "Fault Lab: Targeted VIP Subscriber Trace (`ADD USRTRACE`) & Cleanup",
        "ne_type": "UNC",
        "difficulty": 2,
        "scenario": "A VIP customer (`IMSI=460009998887776`) reports intermittent VoNR drops on a live 500,000-subscriber CloudUNC. Start a safe targeted Subscriber Trace (`TRC_VIP_01`), inspect active traces, and cleanly remove the trace once captured so CPU is never impacted.",
        "initial_state": {"ne": "UNC_01", "traces": []},
        "steps": [
            {
                "instruction": "Create targeted Subscriber Trace `TRC_VIP_01` for `IMSI=\"460009998887776\"` across `N1_N2_N4_SBI`.",
                "expected_pattern": r"ADD\s+USRTRACE:.*TRC_VIP_01.*460009998887776",
                "hint": 'ADD USRTRACE: TRACENAME="TRC_VIP_01", IMSI="460009998887776", INTERFACES="N1_N2_N4_SBI";',
                "points": 45,
            },
            {
                "instruction": "Verify the active trace task status via `DSP TRACE`.",
                "expected_pattern": r"DSP\s+TRACE:?;?",
                "hint": "DSP TRACE:;",
                "points": 25,
            },
            {
                "instruction": "Remove trace task `TRC_VIP_01` via `RMV TRACE` after capturing the fault.",
                "expected_pattern": r"RMV\s+TRACE:.*TRC_VIP_01",
                "hint": 'RMV TRACE: TRACENAME="TRC_VIP_01";',
                "points": 30,
            },
        ],
        "expected_rules": ["Always use targeted USRTRACE instead of unfiltered IFTRACE on live core", "Always RMV TRACE after capture"],
        "solution_md": """```mml
ADD USRTRACE: TRACENAME="TRC_VIP_01", IMSI="460009998887776", INTERFACES="N1_N2_N4_SBI";
DSP TRACE:;
RMV TRACE: TRACENAME="TRC_VIP_01";
```""",
    },
    {
        "id": "LAB23",
        "domain_id": "D2",
        "title": "Fault Lab: 5GSM Cause #26 / PFCP Cause 73 UE IP Pool Expansion on UDG",
        "ne_type": "UDG",
        "difficulty": 3,
        "scenario": "New PDU sessions on DNN `internet` fail with `5GSM #26` / `PFCP Cause 73`. `DSP IPPOOL` on CloudUDG shows `POOL_INET_V4` at 99.8% utilization. Inspect pool status, expand with a new address segment `100.65.0.1–100.65.255.254` via `ADD IPSEG`, and verify available capacity.",
        "initial_state": {"ne": "UDG_01", "ippool": [{"name": "POOL_INET_V4", "util_pct": 99.8}]},
        "steps": [
            {
                "instruction": "Inspect live UE IP pool utilization on CloudUDG via `DSP IPPOOL`.",
                "expected_pattern": r"DSP\s+IPPOOL:?;?",
                "hint": "DSP IPPOOL:;",
                "points": 30,
            },
            {
                "instruction": "Add expansion IP segment `100.65.0.1` to `100.65.255.254` to `POOL_INET_V4` via `ADD IPSEG`.",
                "expected_pattern": r"ADD\s+IPSEG:.*POOL_INET_V4.*100\.65\.0\.1.*100\.65\.255\.254",
                "hint": 'ADD IPSEG: POOLNAME="POOL_INET_V4", STARTIP="100.65.0.1", ENDIP="100.65.255.254", MASK="255.255.0.0";',
                "points": 50,
            },
            {
                "instruction": "Re-verify pool utilization dropped below 80% via `DSP IPPOOL`.",
                "expected_pattern": r"DSP\s+IPPOOL:?;?",
                "hint": "DSP IPPOOL:;",
                "points": 20,
            },
        ],
        "expected_rules": ["Also advertise 100.65.0.0/16 return route on N6 router!", "Expand pools before crossing 80%"],
        "solution_md": """```mml
DSP IPPOOL:;
ADD IPSEG: POOLNAME="POOL_INET_V4", STARTIP="100.65.0.1", ENDIP="100.65.255.254", MASK="255.255.0.0";
DSP IPPOOL:;
```""",
    },
    {
        "id": "LAB24",
        "domain_id": "D3",
        "title": "MEC Local Breakout Commissioning: UDG UL CL Rule & Local N6 Route",
        "ne_type": "UDG",
        "difficulty": 4,
        "scenario": "Configure Uplink Classifier (`UL CL`) local breakout on Edge CloudUDG (`UPF_EDGE_01`) so enterprise destination `192.168.50.0/24` breaks out directly on local `VPN_N6_MEC` via gateway `10.10.66.1`, then verify routing and active GTP-U tunnels.",
        "initial_state": {"ne": "UDG_EDGE_01", "ulcl": [], "iprt": []},
        "steps": [
            {
                "instruction": "Add local MEC N6 logical IP `UPF_MEC_N6` = `10.10.66.10/24` in `VPN_N6_MEC`.",
                "expected_pattern": r"ADD\s+IPADDR:.*UPF_MEC_N6.*VPN_N6_MEC.*10\.10\.66\.10",
                "hint": 'ADD IPADDR: IPNAME="UPF_MEC_N6", VPNNAME="VPN_N6_MEC", IPADDR="10.10.66.10", MASK="255.255.255.0", INTERFACE="N6";',
                "points": 30,
            },
            {
                "instruction": "Configure UL CL traffic filter `ULCL_FACTORY` matching `192.168.50.0/24` to DNAI `DNAI_FACTORY_01`.",
                "expected_pattern": r"ADD\s+ULCL:.*ULCL_FACTORY.*192\.168\.50\.0.*DNAI_FACTORY_01",
                "hint": 'ADD ULCL: ULCLNAME="ULCL_FACTORY", DSTIP="192.168.50.0", DSTMASK="255.255.255.0", DNAI="DNAI_FACTORY_01";',
                "points": 40,
            },
            {
                "instruction": "Add local N6 route for `192.168.50.0/24` via `10.10.66.1` in `VPN_N6_MEC` and inspect `DSP GTPU`.",
                "expected_pattern": r"(ADD\s+IPRT:.*VPN_N6_MEC.*192\.168\.50\.0.*10\.10\.66\.1|DSP\s+GTPU)",
                "hint": 'ADD IPRT: VPNNAME="VPN_N6_MEC", DSTIP="192.168.50.0", DSTMASK="255.255.255.0", NEXTHOP="10.10.66.1"; / DSP GTPU:;',
                "points": 30,
            },
        ],
        "expected_rules": ["UL CL works for IPv4 transparently to UE", "Local breakout requires dedicated local N6 route"],
        "solution_md": """```mml
ADD IPADDR: IPNAME="UPF_MEC_N6", VPNNAME="VPN_N6_MEC", IPADDR="10.10.66.10", MASK="255.255.255.0", INTERFACE="N6";
ADD ULCL: ULCLNAME="ULCL_FACTORY", DSTIP="192.168.50.0", DSTMASK="255.255.255.0", DNAI="DNAI_FACTORY_01";
ADD IPRT: VPNNAME="VPN_N6_MEC", DSTIP="192.168.50.0", DSTMASK="255.255.255.0", NEXTHOP="10.10.66.1";
DSP GTPU:;
```""",
    },
    {
        "id": "LAB25",
        "domain_id": "D5",
        "title": "Routine O&M Full Health Audit & Pre-Maintenance Backup on CloudUNC",
        "ne_type": "UNC",
        "difficulty": 2,
        "scenario": "Execute a complete pre-maintenance routine health inspection on CloudUNC: check active alarms, CPU/memory utilization, license headroom, live user/session counts, SBI TLS certificate expiry, and trigger a full database backup (`BKP DB`).",
        "initial_state": {"ne": "UNC_01", "alarms": [], "backup_done": False},
        "steps": [
            {
                "instruction": "Check active alarms (`LST ALM`) and system CPU/Memory (`DSP CPU` / `DSP MEM`).",
                "expected_pattern": r"(LST\s+ALM|DSP\s+CPU|DSP\s+MEM)",
                "hint": "LST ALM:; / DSP CPU:; / DSP MEM:;",
                "points": 25,
            },
            {
                "instruction": "Audit license capacity (`DSP LICENSE`) and live registered UEs (`DSP USRNUM`).",
                "expected_pattern": r"(DSP\s+LICENSE|DSP\s+USRNUM)",
                "hint": "DSP LICENSE:; / DSP USRNUM:;",
                "points": 25,
            },
            {
                "instruction": "Audit SBI/TLS certificate validity via `LST CERT`.",
                "expected_pattern": r"LST\s+CERT:?;?",
                "hint": "LST CERT:;",
                "points": 25,
            },
            {
                "instruction": "Execute pre-maintenance database backup via `BKP DB`.",
                "expected_pattern": r"BKP\s+DB:?;?",
                "hint": "BKP DB:;",
                "points": 25,
            },
        ],
        "expected_rules": ["Zero Critical/Major alarms before maintenance", "Always verify off-NE backup before changes"],
        "solution_md": """```mml
LST ALM:;
DSP CPU:;
DSP MEM:;
DSP LICENSE:;
DSP USRNUM:;
LST CERT:;
BKP DB:;
```""",
    },
]


CHEATSHEETS: list[dict] = [
    {
        "id": "CS01",
        "domain_id": "D1",
        "title": "Huawei 5GC MML Commissioning Order (Creation vs Reverse Removal)",
        "category": "Commissioning",
        "summary": "Strict bottom-up object dependency order across UNC, UDG, UDM, UPCF, and SPS plus mandatory reverse removal order.",
        "columns": ["Stage", "NE", "Creation MML", "Verification MML", "Removal Order / Dependency Rule"],
        "rows": [
            ["1. Transport IP & Route", "UNC/UDG/UDM/UPCF/SPS", "ADD IPADDR -> ADD IPRT", "LST IPADDR / LST IPRT / PING", "Remove LAST (after all peers/links)"],
            ["2. Local Identity", "UNC (AMF)", "ADD GUAMI -> ADD TAI", "LST GUAMI / LST TAI", "Remove after N2/UPAREA"],
            ["3. N2 NGAP Transport", "UNC (AMF)", "ADD SCTPHOST -> ADD SCTPPEER", "DSP SCTPLNK / DSP NGAP", "RMV SCTPPEER -> RMV SCTPHOST"],
            ["4. SBI & NRF", "All 5GC NFs", "ADD NFPROFILE -> ADD SBISRV -> ADD NRFCLIENT", "DSP NRFREG / DSP HTTP2LNK", "Deregister -> RMV NRFCLIENT -> RMV SBISRV"],
            ["5. N4 PFCP Pairing", "UNC (SMF) & UDG (UPF)", "ADD N4PEER (UNC) / ADD PFCPPEER (UDG)", "DSP PFCPNODE / DSP PFCPPEER", "Deactivate -> RMV N4PEER before IPADDR"],
            ["6. Slice, Area, DNN, Pool", "UNC (SMF) & UDG (UPF)", "ADD PNFNS -> ADD UPAREA -> ADD IPPOOL -> ADD PNFDNN", "LST PNFNS / UPAREA / PNFDNN / DSP IPPOOL", "RMV PNFDNN -> RMV UPAREA -> RMV PNFNS"],
            ["7. Diameter Stack", "SPS / UPCF / UNC", "ADD DMPEER -> ADD DMLKS -> ADD DMLNK -> ADD DMRT", "DSP DMLNK / LST DMPEER", "Exact reverse: DMRT -> DMLNK -> DMLKS -> DMPEER"],
            ["8. Policy & VoNR", "UPCF (PCF)", "ADD PCCRULE -> ADD QOSRULE", "LST PCCRULE / DSP NRFREG", "RMV PCCRULE before slice/DNN removal"],
            ["9. Subscriber Provisioning", "UDM / AUSF / SIDF", "ADD HNKEY -> ADD KI -> ADD 5GSUB -> ADD SMDATA", "LST HNKEY / LST KI / LST SMDATA", "RMV SMDATA -> RMV 5GSUB -> RMV KI"],
        ],
    },
    {
        "id": "CS02",
        "domain_id": "D1",
        "title": "3GPP 5GC SBI Interface-to-NF & Protocol/Port Map",
        "category": "Architecture & Protocols",
        "summary": "Complete reference mapping of 3GPP TS 23.501 reference points, SBI service names, transport protocols, and standard ports.",
        "columns": ["Ref Point", "Endpoints", "Protocol / Service Name", "Transport & Port", "Primary Role"],
        "rows": [
            ["N1", "UE <-> AMF", "5G NAS (5GMM / 5GSM, TS 24.501)", "Over RRC + N2", "Registration, Auth, Mobility, PDU Session signaling"],
            ["N2", "gNodeB <-> AMF", "NGAP (TS 38.413)", "SCTP port 38412 (PPID 60)", "RAN-Core control plane, Paging, Handover, QoS setup"],
            ["N3", "gNodeB <-> UPF", "GTPv1-U (TS 29.281) + QFI Ext Hdr", "UDP port 2152", "Access-to-UPF user plane tunnel (1 tunnel/PDU session)"],
            ["N4", "SMF <-> UPF", "PFCP (TS 29.244)", "UDP port 8805", "CUPS control: PDR, FAR, QER, URR, BAR installation"],
            ["N5", "AF / P-CSCF <-> PCF", "Npcf_PolicyAuthorization (TS 29.514)", "HTTP/2 TCP 443/8443", "Dynamic VoNR 5QI=1 media & AF traffic routing policy"],
            ["N6", "UPF <-> External DN", "IPv4 / IPv6 / Ethernet", "L2/L3 Routing / BGP", "External Internet, IMS, or MEC enterprise data breakout"],
            ["N7", "SMF <-> PCF", "Npcf_SMPolicyControl (TS 29.512)", "HTTP/2 TCP 443/8443", "Session Management PCC rules & dynamic QoS"],
            ["N8", "AMF <-> UDM", "Nudm_SDM / Nudm_UECM (TS 29.503)", "HTTP/2 TCP 443/8443", "AM subscription data & serving AMF registration"],
            ["N9", "UPF <-> UPF", "GTPv1-U (TS 29.281)", "UDP port 2152", "I-UPF/UL-CL <-> PSA-UPF or V-UPF <-> H-UPF roaming"],
            ["N10", "SMF <-> UDM", "Nudm_SDM / Nudm_UECM (TS 29.503)", "HTTP/2 TCP 443/8443", "SM subscription data (DNN/5QI/Session-AMBR)"],
            ["N11", "AMF <-> SMF", "Nsmf_PDUSession / Namf_Comm", "HTTP/2 TCP 443/8443", "PDU Session SM Context create/update/release"],
            ["N12", "AMF <-> AUSF", "Nausf_UEAuthentication (TS 29.509)", "HTTP/2 TCP 443/8443", "5G-AKA / EAP-AKA' authentication & RES* confirmation"],
            ["N13", "AUSF <-> UDM", "Nudm_UEAuthentication (TS 29.503)", "HTTP/2 TCP 443/8443", "SUCI de-concealment & 5G HE AV retrieval"],
            ["N14", "AMF <-> AMF", "Namf_Communication (TS 29.518)", "HTTP/2 TCP 443/8443", "Inter-AMF mobility & N2 handover context transfer"],
            ["N15", "AMF <-> PCF", "Npcf_AMPolicy / UEPolicy (TS 29.507)", "HTTP/2 TCP 443/8443", "Service Area Restrictions, RFSP, URSP delivery"],
            ["N16", "V-SMF <-> H-SMF", "Nsmf_PDUSession (TS 29.502)", "HTTP/2 via N32 SEPP", "Home-Routed roaming PDU Session control"],
            ["N22", "AMF <-> NSSF", "Nnssf_NSSelection (TS 29.531)", "HTTP/2 TCP 443/8443", "Slice selection, Candidate AMF Set, Target NRF URI"],
            ["N26", "AMF <-> MME", "GTPv2-C (TS 29.274)", "UDP port 2123", "Seamless 4G/5G interworking & EPS Fallback handover"],
            ["N32-c/f", "vSEPP <-> hSEPP", "TLS (c) / PRINS JOSE (f) (TS 29.573)", "HTTP/2 TLS 443", "Secure inter-PLMN SBA roaming interconnect"],
            ["N35/N36", "UDM/PCF <-> UDR", "Nudr_DataRepository (TS 29.504)", "HTTP/2 TCP 443/8443", "Persistent subscription (N35) & policy (N36) DB access"],
            ["N40", "SMF <-> CHF", "Nchf_ConvergedCharging (TS 32.290)", "HTTP/2 TCP 443/8443", "Unified 5G online quota & offline CDR charging"],
        ],
    },
    {
        "id": "CS03",
        "domain_id": "D2",
        "title": "Master 5GC Cause Codes: HTTP/2 SBI, PFCP (N4), NGAP (N2) & NAS (5GMM/5GSM)",
        "category": "Troubleshooting",
        "summary": "Forensic cause-code decoder table for rapid signaling trace root-cause isolation.",
        "columns": ["Layer", "Code / Cause", "Exact Meaning", "Typical Root Cause", "First Fix Action"],
        "rows": [
            ["5GMM (N1)", "#3 Illegal UE", "UE rejected permanently", "Invalid/blacklisted PEI or auth rejection", "Check EIR / UDM subscription"],
            ["5GMM (N1)", "#11 PLMN not allowed", "PLMN barred", "Roaming agreement/PLMN disabled", "Verify allowed PLMN in AMF/UDM"],
            ["5GMM (N1)", "#12 Tracking area not allowed", "TAC barred", "24-bit TAC missing in AMF or UDM restriction", "Execute `ADD TAI` / check UDM AMData"],
            ["5GMM (N1)", "#20 MAC failure", "AKA XMAC mismatch", "Wrong Ki, OPc, or Milenage/TUAK on UDM", "Verify & run `MOD KI` on CloudUDM"],
            ["5GMM (N1)", "#21 Synch failure", "AKA SQN out of range", "USIM SQN ahead of UDM ARPF SQN", "Verify AUTS resync path to UDM"],
            ["5GMM (N1)", "#62 No network slices available", "Empty Allowed NSSAI", "S-NSSAI missing in gNB, AMF `PNFNS`, or UDM", "Align `ADD PNFNS` & `DEFAULTSLICE=YES`"],
            ["5GSM (N1)", "#26 Insufficient resources", "Session resource failure", "IP pool exhausted or UPF PFCP Cause 73", "Expand `ADD IPSEG` / check `DSP LICENSE`"],
            ["5GSM (N1)", "#27 Missing or unknown DNN", "Unrecognized DNN", "DNN absent from SMF `PNFDNN` or UDM `SMDATA`", "Check `LST PNFDNN` & `LST SMDATA`"],
            ["5GSM (N1)", "#67 Insuff. res. slice & DNN", "Slice+DNN congested", "Slice/DNN session limit hit (timer T3585)", "Inspect slice quota / UPF capacity"],
            ["PFCP (N4)", "Cause 1", "Request accepted", "Normal success", "None"],
            ["PFCP (N4)", "Cause 65", "Session context not found", "Stale F-SEID after peer restart/mismatch", "Audit Recovery Time Stamp / purge stale ctx"],
            ["PFCP (N4)", "Cause 66", "Mandatory IE missing", "SMF/UPF protocol version or IE mismatch", "Verify TS 29.244 release flags"],
            ["PFCP (N4)", "Cause 73", "No resources available", "UPF IP pool, TEID, or session license full", "Check `DSP IPPOOL`, `DSP SESSION`, `DSP LICENSE`"],
            ["PFCP (N4)", "Cause 77", "No established PFCP Assoc.", "N4 association down or not set up yet", "Check `DSP PFCPNODE`, UDP 8805, `N4PEER`"],
            ["NGAP (N2)", "Unknown PLMN", "NG Setup Failure", "No common PLMN between gNB and AMF", "Align MCC/MNC on gNB & `ADD GUAMI`"],
            ["NGAP (N2)", "Not supported 5QI value", "PDU Setup Failure", "Core sent 5QI not mapped in gNodeB", "Align 5QI/DRB profile on gNodeB & PCF"],
            ["SBI HTTP/2", "401 Unauthorized", "Invalid/expired JWT", "Expired OAuth2 token or NTP clock skew", "Sync NTP (`DSP NTP`); check NRF CA/certs"],
            ["SBI HTTP/2", "404 Not Found", "USER_NOT_FOUND / Context", "SUPI missing in UDM or UE IP missing in BSF", "Run `LST SMDATA`; disable NAT on `ims` N6"],
            ["SBI HTTP/2", "503 Service Unavailable", "Producer overloaded/down", "NF CPU overload or `SUSPENDED` in NRF", "Check `DSP CPU`, `DSP NRFREG`, OCI/LCI"],
            ["SBI HTTP/2", "504 Gateway Timeout", "Upstream NF timeout", "SCP/SEPP received no timely Producer reply", "Trace downstream NF & HTTP/2 link health"],
        ],
    },
    {
        "id": "CS04",
        "domain_id": "D4",
        "title": "Complete Standardized 5QI QoS Characteristics Table (3GPP TS 23.501 Table 5.7.4-1)",
        "category": "QoS & 5QI",
        "summary": "Exam-critical standardized 5QI values, Resource Types, Default Priority, PDB, PER, MDBV, and representative 5G services.",
        "columns": ["5QI", "Resource Type", "Default Priority", "PDB (ms)", "PER", "Default MDBV", "Example Services"],
        "rows": [
            ["1", "GBR", "20", "100 ms", "10^-2", "N/A", "Conversational Voice (VoNR / VoLTE)"],
            ["2", "GBR", "40", "150 ms", "10^-3", "N/A", "Conversational Video (Live Streaming / ViNR)"],
            ["3", "GBR", "30", "50 ms", "10^-3", "N/A", "Real-Time Gaming, V2X messages, Electricity dist."],
            ["4", "GBR", "50", "300 ms", "10^-6", "N/A", "Non-Conversational Video (Buffered Streaming)"],
            ["65", "GBR", "7", "75 ms", "10^-2", "N/A", "Mission Critical user plane Push To Talk (MCPTT)"],
            ["66", "GBR", "20", "100 ms", "10^-2", "N/A", "Non-Mission-Critical Push To Talk voice"],
            ["67", "GBR", "15", "100 ms", "10^-3", "N/A", "Mission Critical Video user plane"],
            ["5", "Non-GBR", "10", "100 ms", "10^-6", "N/A", "IMS Signalling (SIP — Default `ims` QoS Flow!)"],
            ["6", "Non-GBR", "60", "300 ms", "10^-6", "N/A", "Video (Buffered), TCP-based (WWW, email, FTP)"],
            ["7", "Non-GBR", "70", "100 ms", "10^-3", "N/A", "Voice, Video (Live), Interactive Gaming"],
            ["8", "Non-GBR", "80", "300 ms", "10^-6", "N/A", "Premium eMBB TCP internet traffic"],
            ["9", "Non-GBR", "90", "300 ms", "10^-6", "N/A", "Default Best-Effort eMBB Internet (`internet` DNN)"],
            ["69", "Non-GBR", "5", "60 ms", "10^-6", "N/A", "Mission Critical delay-sensitive signaling (MCPTT)"],
            ["70", "Non-GBR", "55", "200 ms", "10^-6", "N/A", "Mission Critical Data (e.g., public safety)"],
            ["79", "Non-GBR", "65", "50 ms", "10^-2", "N/A", "V2X messages (non-GBR)"],
            ["80", "Non-GBR", "68", "10 ms", "10^-6", "N/A", "Low Latency eMBB / Augmented Reality (AR)"],
            ["82", "Delay-Critical GBR", "19", "10 ms", "10^-4", "255 bytes", "Discrete Automation (small packets, URLLC)"],
            ["83", "Delay-Critical GBR", "22", "10 ms", "10^-4", "1354 bytes", "Discrete Automation (larger packets, URLLC)"],
            ["84", "Delay-Critical GBR", "24", "30 ms", "10^-5", "1354 bytes", "Intelligent Transport Systems (ITS)"],
            ["85", "Delay-Critical GBR", "21", "5 ms", "10^-5", "255 bytes", "Electricity Distribution — High Voltage (ultra-low PDB)"],
        ],
    },
    {
        "id": "CS05",
        "domain_id": "D3",
        "title": "Network Slicing (S-NSSAI / SST / SD) & NSSAI Lifecycle Reference",
        "category": "Network Slicing",
        "summary": "Standardized SST table, bit lengths, and exact NSSAI states across UE, gNodeB, AMF, NSSF, and UDM.",
        "columns": ["Concept / Value", "Format / Range", "Standard Meaning", "Key Rule / Exam Note"],
        "rows": [
            ["S-NSSAI", "8-bit SST + opt. 24-bit SD", "Single Network Slice Selection Assistance Info", "Max 32 bits; SST mandatory, SD optional (6 hex chars)"],
            ["SST = 1", "8-bit integer", "eMBB (Enhanced Mobile Broadband)", "High bandwidth consumer/enterprise data"],
            ["SST = 2", "8-bit integer", "URLLC (Ultra-Reliable Low-Latency Comm.)", "Industrial automation, remote surgery, smart grid"],
            ["SST = 3", "8-bit integer", "MIoT (Massive IoT)", "High-density low-power telemetry devices"],
            ["SST = 4", "8-bit integer", "V2X (Vehicle-to-Everything)", "Autonomous driving & cooperative ITS"],
            ["SST = 5", "8-bit integer", "HMTC (High-Performance Machine-Type Comm.)", "Added in 3GPP R16"],
            ["SST = 6", "8-bit integer", "HDLLC (High Data Rate & Low Latency Comm.)", "Added in 3GPP R17 (XR/industrial video)"],
            ["Configured NSSAI", "Max 16 S-NSSAIs (R15/16)", "Provisioned per PLMN in UE", "Delivered via UE Configuration Update / USIM"],
            ["Requested NSSAI", "Max 8 S-NSSAIs", "Sent by UE in Registration Request", "Subset of Configured NSSAI desired now"],
            ["Subscribed S-NSSAI", "Stored in UDM/UDR", "Operator-authorized slices per SUPI", "At least one marked `Default S-NSSAI`"],
            ["Allowed NSSAI", "Max 8 S-NSSAIs", "Returned by AMF in Registration Accept", "Intersection of Requested + Subscribed + TA support"],
            ["Rejected S-NSSAI", "Sent in Reg. Accept", "Unavailable slices with cause", "Cause: Not available in PLMN or Not available in RA"],
        ],
    },
    {
        "id": "CS06",
        "domain_id": "D1",
        "title": "5G Permanent & Temporary Identifiers Bit-Level Structure (3GPP TS 23.003)",
        "category": "Identifiers",
        "summary": "Exact formats, bit lengths, and privacy/allocation rules for PLMN, GUAMI, 5G-GUTI, TAI, SUPI, SUCI, PEI, and GPSI.",
        "columns": ["Identifier", "Exact Structure", "Length / Size", "Allocated / Stored By", "4G LTE Equivalent"],
        "rows": [
            ["PLMN ID", "MCC (3 digits) + MNC (2 or 3 digits)", "5–6 decimal digits", "ITU / National Regulator", "PLMN ID"],
            ["GUAMI", "PLMN + AMF Region (8b) + AMF Set (10b) + AMF Pointer (6b)", "PLMN + 24-bit AMF ID", "Configured on AMF (`ADD GUAMI`)", "GUMMEI (PLMN + 16b MMEGI + 8b MMEC)"],
            ["5G-GUTI", "GUAMI + 5G-TMSI (32 bits)", "GUAMI + 32 bits", "Dynamically assigned by AMF", "GUTI (GUMMEI + 32b M-TMSI)"],
            ["5G-S-TMSI", "AMF Set ID (10b) + AMF Pointer (6b) + 5G-TMSI (32b)", "48 bits", "Used in RRC Paging & Service Req", "S-TMSI (8b MMEC + 32b M-TMSI = 40b)"],
            ["TAI", "PLMN ID + 24-bit TAC (6 hex chars)", "PLMN + 24 bits", "gNodeB & AMF (`ADD TAI`)", "4G TAI uses 16-bit TAC (4 hex chars)!"],
            ["SUPI", "IMSI (`imsi-<MCC><MNC><MSIN>`) or NAI", "Max 15 digits (IMSI)", "USIM & UDM/UDR (`ADD 5GSUB`)", "IMSI (sent cleartext in 4G!)"],
            ["SUCI", "SUPI Type + MCC/MNC + Routing Ind (1-4d) + Scheme + HN Key ID + Encrypted MSIN", "Variable (ECIES Profile A/B)", "Computed by UE/USIM; decrypted by UDM SIDF", "None (New in 5G privacy!)"],
            ["PEI", "IMEI (15d) or IMEISV (16d: TAC+SNR+SV)", "15 or 16 decimal digits", "UE Hardware / checked via EIR", "IMEI / IMEISV"],
            ["GPSI", "MSISDN (`msisdn-...`) or External ID (`user@domain`)", "Variable", "UDM/UDR (external DN facing)", "MSISDN"],
        ],
    },
    {
        "id": "CS07",
        "domain_id": "D1",
        "title": "4G EPC Diameter vs 5G SA SBI Interworking & Protocol Comparison",
        "category": "Protocols",
        "summary": "Side-by-side comparison of legacy Diameter interfaces (RFC 6733) vs 5G SBA HTTP/2 interfaces (TS 29.500).",
        "columns": ["Dimension / Function", "4G EPC / IMS (Diameter)", "5G SA Core (SBA HTTP/2)", "Huawei Convergence / Notes"],
        "rows": [
            ["Transport & Port", "SCTP or TCP port 3868", "TCP + TLS 1.2/1.3 (HTTP/2 port 443/8443)", "CloudSPS hosts both DRA (Diameter) & SCP (SBI)"],
            ["Encoding Format", "Binary AVPs (Attribute-Value Pairs)", "JSON (+ multipart binary N1/N2)", "Defined via OpenAPI 3.0 YAML specs (TS 29.5xx)"],
            ["Keep-Alive Mechanism", "DWR / DWA (Device-Watchdog, Tw=30s)", "HTTP/2 PING frames + NRF PATCH heartBeatTimer", "Separate transport vs NRF liveness"],
            ["Discovery & Routing", "Static Peer/Realm/App-ID via DRA (`ADD DMRT`)", "Dynamic NRF (`Nnrf_NFDiscovery`) + SCP Models C/D", "Eliminates static full-mesh peer maintenance"],
            ["Subscriber Auth & Data", "S6a (App-ID 16777251): MME <-> HSS", "N12/N13 (AUSF) + N8/N10 (UDM)", "CloudUDM converges HSS + UDM/AUSF"],
            ["SM Policy Control", "Gx (App-ID 16777238): PGW-C <-> PCRF", "N7 (`Npcf_SMPolicyControl`): SMF <-> PCF", "CloudUPCF converges PCRF + PCF"],
            ["AF / IMS Voice Policy", "Rx (App-ID 16777236): P-CSCF <-> PCRF", "N5 (`Npcf_PolicyAuthorization`): AF <-> PCF", "BSF on CloudSPS resolves multi-PCF binding"],
            ["Online / Offline Charging", "Gy/Ro (4 / 16777238) & Gz/Rf", "N40 (`Nchf_ConvergedCharging`) to CHF", "Unified SBI replaces separate Gy & Gz"],
            ["Roaming Security", "DRA/DEA + IPX IPSec/TLS", "vSEPP <-> hSEPP over N32-c (TLS) & N32-f (PRINS)", "Prevents spoofing & unauthorized IPX edits"],
        ],
    },
    {
        "id": "CS08",
        "domain_id": "D4",
        "title": "N26 4G/5G Interworking & Context Mapping Reference (3GPP TS 23.501 §5.17)",
        "category": "Interworking",
        "summary": "Complete parameter, identifier, and node mapping between 5GS and EPS across combo nodes and N26.",
        "columns": ["Domain", "5G SA (5GS)", "4G LTE (EPS)", "Interworking Mechanism / Rule"],
        "rows": [
            ["Mobility CP Node", "AMF (CloudUNC)", "MME (CloudUNC)", "N26 GTPv2-C (UDP 2123) or internal combo interface"],
            ["Session CP Node", "SMF (CloudUNC)", "PGW-C (CloudUNC)", "Combo SMF+PGW-C preserves UE IP across 5G<->4G"],
            ["User Plane Node", "UPF (CloudUDG)", "PGW-U (CloudUDG)", "Combo UPF+PGW-U preserves N6 anchor during HO"],
            ["Subscriber DB", "UDM + UDR (CloudUDM)", "HSS (CloudUDM)", "Unified subscriber profile & AKA credentials"],
            ["Policy Node", "PCF (CloudUPCF)", "PCRF (CloudUPCF)", "Unified PCC & Vo5G/VoLTE voice policy"],
            ["Data Network ID", "DNN (e.g., `internet`, `ims`)", "APN (e.g., `internet`, `ims`)", "1-to-1 string mapping"],
            ["Temporary UE ID", "5G-GUTI (AMF Region/Set/Ptr + 5G-TMSI)", "4G GUTI (MMEGI + MMEC + M-TMSI)", "Bidirectional bit mapping per TS 23.003 §2.10"],
            ["Session / Bearer ID", "PDU Session ID + QFI", "EPS Bearer ID (EBI 5..15)", "SMF+PGW-C pre-allocates EBI via AMF for N26 UEs"],
            ["QoS Identifier", "5QI (1–9, 65–80)", "QCI (1–9, 65–80)", "1-to-1 standardized mapping (5QI 82–86 have no 4G QCI)"],
            ["Voice Fallback", "EPS Fallback (5QI=1 triggers HO)", "VoLTE (QCI=1 dedicated bearer)", "With N26: PS Handover; Without N26: RRC Redirection"],
        ],
    },
    {
        "id": "CS09",
        "domain_id": "D5",
        "title": "UNC / UDG / UDM / UPCF / SPS KPI Baselines & Routine O&M Thresholds",
        "category": "O&M & KPIs",
        "summary": "Operator SLA targets, warning/critical resource thresholds, and inspection commands across all 5 Huawei CloudCore NEs.",
        "columns": ["Metric / Inspection Item", "Target / Healthy Baseline", "Warning Threshold", "Critical Action Threshold", "Verification Command"],
        "rows": [
            ["Initial Registration Success Rate", ">= 99.0%", "< 98.5%", "< 97.0% (P1 triage)", "MAE KPI / `DSP USRNUM`"],
            ["PDU Session Est. Success Rate", ">= 99.0%", "< 98.5%", "< 97.0%", "MAE KPI / `DSP SESSION`"],
            ["N2 / Xn Handover Success Rate", ">= 98.5%", "< 97.5%", "< 95.0%", "MAE KPI / N2 trace"],
            ["Paging Success Rate", ">= 95.0%", "< 93.0%", "< 90.0%", "MAE KPI / tune T3512/T3513"],
            ["EPS Fallback Success Rate", ">= 98.5%", "< 97.0%", "< 95.0%", "MAE KPI / N26 trace"],
            ["Control / UP CPU Utilization", "< 60% peak", ">= 70% sustained", ">= 85% (scale-out / OCI)", "`DSP CPU:;`"],
            ["Memory Utilization", "< 70%", ">= 80%", ">= 90%", "`DSP MEM:;`"],
            ["UE IP Pool Utilization (per DNN)", "< 70%", ">= 80% (plan `ADD IPSEG`)", ">= 95% (`5GSM #26` risk)", "`DSP IPPOOL:;`"],
            ["NE License Capacity (Users / Gbps)", "< 75%", ">= 80% (order expansion)", ">= 95% (hard cap/drops)", "`DSP LICENSE:;`"],
            ["SBI / TLS Certificate Validity", "> 60 days remaining", "30–60 days (schedule)", "< 30 days (urgent renew)", "`LST CERT:;`"],
            ["NTP Clock Offset", "< 50 ms", "> 500 ms", "> 5 s (OAuth2 JWT fail)", "`DSP NTP:;`"],
            ["N2 / N4 / SBI / Diameter Links", "100% NORMAL/OPEN", "Standby path DOWN", "All paths DOWN", "`DSP NGAP/PFCPNODE/HTTP2LNK/DMLNK`"],
        ],
    },
    {
        "id": "CS10",
        "domain_id": "D6",
        "title": "ETSI NFV-MANO, OpenStack VIM & Kubernetes CNF Architecture Matrix",
        "category": "NFV & Cloud",
        "summary": "Complete mapping of ETSI MANO entities/reference points, OpenStack VIM services, K8s CNF objects, and UPF acceleration.",
        "columns": ["Layer / Framework", "Component / Interface", "Exact Function", "5GC Deployment Note"],
        "rows": [
            ["ETSI MANO", "NFVO", "End-to-end Network Service (NS) lifecycle & multi-VIM resource orchestration", "Connects to OSS/BSS via `Os-Ma-nfvo`"],
            ["ETSI MANO", "VNFM", "VNF lifecycle: Instantiate, Scale in/out, Heal, Upgrade, Terminate", "Connects to NFVO (`Or-Vnfm`), VIM (`Vi-Vnfm`), VNF/EMS (`Ve-Vnfm`)"],
            ["ETSI MANO", "VIM", "Manages NFVI compute, storage, and network virtualization (e.g., OpenStack)", "Connects to NFVO (`Or-Vi`), VNFM (`Vi-Vnfm`), NFVI (`Nf-Vi`)"],
            ["OpenStack VIM", "Keystone", "Identity, RBAC, and authentication token service", "Authenticates all OpenStack API calls"],
            ["OpenStack VIM", "Nova", "Compute scheduler & KVM VM lifecycle", "Enforces CPU pinning, NUMA, and Anti-Affinity server groups"],
            ["OpenStack VIM", "Neutron", "Virtual networking (OVS, VLAN/VXLAN, SR-IOV, Security Groups)", "Isolates N2, N3, N4, N6, SBI, and O&M networks"],
            ["OpenStack VIM", "Cinder / Swift / Glance", "Cinder = Block Storage; Swift = Object Storage; Glance = VM Images", "Cinder backs DB/OMU volumes; Glance stores VNF QCOW2 images"],
            ["Kubernetes CNF", "Pod / Deployment / StatefulSet", "Smallest deployable unit; stateless replica controller; stateful ordered pods", "Stateless AMF/SMF workers = Deployment; UDSF/DB = StatefulSet"],
            ["Kubernetes CNF", "HPA & Multus CNI", "HPA = Horizontal Pod Autoscaler; Multus = multi-interface Pod networking", "Multus attaches isolated O&M, SBI, N2, N4, and SR-IOV N3/N6 NICs"],
            ["UPF Acceleration", "DPDK + SR-IOV + NUMA + HugePages", "Kernel bypass poll-mode forwarding + PCIe VF passthrough + socket locality", "Mandatory on CloudUDG for 100G+ line-rate low-jitter forwarding"],
        ],
    },
]


CRAM_VAULT: list[dict] = [
    # ===================== EXAM_TRAP (16 entries) =====================
    {
        "id": "CV01",
        "domain_id": "D1",
        "category": "EXAM_TRAP",
        "title": "NGAP Port 38412/PPID 60 vs S1AP Port 36412/PPID 18",
        "body": "Public dumps love swapping 4G S1-MME and 5G N2 transport numbers. 4G S1AP = SCTP 36412, PPID 18. 5G N2 NGAP = SCTP 38412, PPID 60. Never mix them up!",
        "exam_impact": "HIGH",
        "tags": ["N2", "NGAP", "SCTP"],
    },
    {
        "id": "CV02",
        "domain_id": "D1",
        "category": "EXAM_TRAP",
        "title": "NFRegister Uses HTTP PUT (NOT POST!), Heartbeat Uses HTTP PATCH",
        "body": "Per 3GPP TS 29.510: Initial NRF Registration (`NFRegister`) is HTTP `PUT` (client provides `nfInstanceId` UUID). Periodic Heartbeat (`NFUpdate`) is HTTP `PATCH`. Discovery is `GET`. Deregistration is `DELETE`. OAuth2 Access Token is `POST`.",
        "exam_impact": "HIGH",
        "tags": ["NRF", "HTTP2", "TS29.510"],
    },
    {
        "id": "CV03",
        "domain_id": "D4",
        "category": "EXAM_TRAP",
        "title": "5QI=5 (IMS Signaling) Is Strictly Non-GBR — NEVER GBR!",
        "body": "Despite having Priority Level 10 (higher than 5QI=1 voice at Priority 20!), 5QI=5 (IMS SIP signaling) is a **Non-GBR** QoS flow per 3GPP TS 23.501 Table 5.7.4-1. Default QoS flow of DNN `ims` is ALWAYS 5QI=5; 5QI=1 is dynamically created per voice call.",
        "exam_impact": "HIGH",
        "tags": ["5QI", "IMS", "VoNR"],
    },
    {
        "id": "CV04",
        "domain_id": "D2",
        "category": "EXAM_TRAP",
        "title": "5GMM Cause #20 (MAC Failure) vs #21 (Synch Failure)",
        "body": "Cause #20 (`MAC failure`) = wrong `Ki` or `OPc` or algorithm (`MILENAGE`/`TUAK`) in CloudUDM `ADD KI` -> requires manual `MOD KI`. Cause #21 (`Synch failure`) = SQN drift -> UE sends `AUTS` and ARPF automatically resynchronizes SQN!",
        "exam_impact": "HIGH",
        "tags": ["Cause #20", "Cause #21", "5G-AKA"],
    },
    {
        "id": "CV05",
        "domain_id": "D1",
        "category": "EXAM_TRAP",
        "title": "SIDF on UDM (NOT AUSF!) Decrypts SUCI into SUPI",
        "body": "Even though AMF sends SUCI to AUSF first (`N12`), AUSF does NOT hold the Home Network Private Key. AUSF forwards SUCI to UDM (`N13`), where **SIDF** de-conceals SUCI -> SUPI before ARPF computes the 5G HE AV.",
        "exam_impact": "HIGH",
        "tags": ["SIDF", "SUCI", "UDM", "AUSF"],
    },
    {
        "id": "CV06",
        "domain_id": "D4",
        "category": "EXAM_TRAP",
        "title": "gNodeB Enforces UE-AMBR; UPF Enforces Session-AMBR",
        "body": "Because one UE can have multiple PDU Sessions anchored on DIFFERENT UPFs, only the gNodeB aggregates all sessions and enforces **UE-AMBR**. **UPF** enforces per-session **Session-AMBR** (and UE enforces UL Session-AMBR).",
        "exam_impact": "HIGH",
        "tags": ["UE-AMBR", "Session-AMBR", "QoS"],
    },
    {
        "id": "CV07",
        "domain_id": "D4",
        "category": "EXAM_TRAP",
        "title": "RRC_INACTIVE Looks Like CM-CONNECTED to the 5GC!",
        "body": "In `RRC_INACTIVE`, the gNodeB suspends the air interface to save UE battery, but N2 NGAP and N3 GTP-U stay UP! The AMF and UPF consider the UE **`CM-CONNECTED`**, NOT `CM-IDLE`!",
        "exam_impact": "HIGH",
        "tags": ["RRC_INACTIVE", "CM-CONNECTED", "AMF"],
    },
    {
        "id": "CV08",
        "domain_id": "D3",
        "category": "EXAM_TRAP",
        "title": "EPS Fallback Triggers on 5QI=1 Setup — NOT on SIP INVITE or SIP REGISTER",
        "body": "During EPS Fallback, IMS registration and SIP INVITE/183 execute completely over 5G NR (`5QI=5`). Fallback is triggered by gNodeB ONLY when SMF->AMF->gNB attempts to set up the **`5QI=1`** dedicated voice QoS flow!",
        "exam_impact": "HIGH",
        "tags": ["EPS Fallback", "5QI=1", "Vo5G"],
    },
    {
        "id": "CV09",
        "domain_id": "D1",
        "category": "EXAM_TRAP",
        "title": "5G TAC Is 24 Bits (6 Hex Chars), While 4G LTE TAC Is 16 Bits (4 Hex Chars)",
        "body": "Entering a 4-hex TAC or assuming 16 bits in 5G NR causes TAI alignment bugs. Always remember: 5G TAC = 24 bits (3 octets, `000000`–`FFFFFF`).",
        "exam_impact": "MEDIUM",
        "tags": ["TAC", "TAI", "TS23.003"],
    },
    {
        "id": "CV10",
        "domain_id": "D1",
        "category": "EXAM_TRAP",
        "title": "SUCI Profile A = Curve25519; Profile B = secp256r1 (NIST P-256)",
        "body": "Dumps frequently invert Profile A and Profile B. Remember: Profile A (Scheme ID 1) = **Curve25519**; Profile B (Scheme ID 2) = **secp256r1**; Null Scheme (ID 0) = cleartext MSIN.",
        "exam_impact": "MEDIUM",
        "tags": ["SUCI", "Profile A", "Profile B"],
    },
    {
        "id": "CV11",
        "domain_id": "D3",
        "category": "EXAM_TRAP",
        "title": "SSC Mode 2 = Break-Before-Make; SSC Mode 3 = Make-Before-Break",
        "body": "Never invert SSC2 and SSC3! SSC1 = permanent UPF/IP anchor; SSC2 = release old BEFORE creating new; SSC3 = create new BEFORE releasing old (zero-downtime MEC).",
        "exam_impact": "HIGH",
        "tags": ["SSC1", "SSC2", "SSC3", "MEC"],
    },
    {
        "id": "CV12",
        "domain_id": "D3",
        "category": "EXAM_TRAP",
        "title": "UL CL Works for IPv4/IPv6 Transparently; Branching Point (BP) Is IPv6 Only",
        "body": "For enterprise IPv4 MEC local breakout, you MUST use **UL CL** (transparent to UE). **Branching Point (BP)** relies on IPv6 Multi-Homing Router Advertisements with multiple `/64` prefixes.",
        "exam_impact": "HIGH",
        "tags": ["UL CL", "Branching Point", "MEC"],
    },
    {
        "id": "CV13",
        "domain_id": "D1",
        "category": "EXAM_TRAP",
        "title": "SBA Model C vs Model D: Who Queries NRF?",
        "body": "Both Model C and Model D route HTTP/2 through **SCP** (Indirect Communication). In **Model C**, the Consumer queries NRF itself. In **Model D**, the **SCP** performs **Delegated Discovery** using `3gpp-Sbi-Discovery-*` headers.",
        "exam_impact": "HIGH",
        "tags": ["SBA", "SCP", "Model C", "Model D"],
    },
    {
        "id": "CV14",
        "domain_id": "D1",
        "category": "EXAM_TRAP",
        "title": "LST Shows Static Config DB; DSP Shows Live Runtime Status",
        "body": "When troubleshooting whether N4 PFCP (`DSP PFCPNODE`), N2 NGAP (`DSP NGAP`), NRF (`DSP NRFREG`), or Diameter (`DSP DMLNK`) is actually UP right now, ALWAYS choose `DSP`, NOT `LST`!",
        "exam_impact": "HIGH",
        "tags": ["MML", "LST", "DSP"],
    },
    {
        "id": "CV15",
        "domain_id": "D4",
        "category": "EXAM_TRAP",
        "title": "Reflective QoS (RQI/RDI) Applies ONLY to Non-GBR Flows",
        "body": "3GPP TS 23.501 §5.7.5 restricts Reflective QoS strictly to **Non-GBR** QoS Flows. GBR and Delay-Critical GBR flows always require explicit signaled QoS rules.",
        "exam_impact": "MEDIUM",
        "tags": ["Reflective QoS", "RQI", "Non-GBR"],
    },
    {
        "id": "CV16",
        "domain_id": "D6",
        "category": "EXAM_TRAP",
        "title": "VNFM (NOT NFVO, NOT VIM!) Scales and Heals VNFs",
        "body": "ETSI MANO division of labor: **NFVO** = Network Service (NS) end-to-end orchestration; **VNFM** = VNF lifecycle (instantiate, scale, heal, upgrade, terminate); **VIM** = NFVI compute/storage/network virtualization.",
        "exam_impact": "HIGH",
        "tags": ["MANO", "VNFM", "NFVO", "VIM"],
    },

    # ===================== MUST_MEMORIZE (14 entries) =====================
    {
        "id": "CV17",
        "domain_id": "D1",
        "category": "MUST_MEMORIZE",
        "title": "5GC Essential Transport Ports & Protocols",
        "body": "N2 NGAP = SCTP **38412** (PPID 60) | N3 & N9 GTP-U = UDP **2152** | N4 PFCP = UDP **8805** | N26 GTPv2-C = UDP **2123** | Diameter (S6a/Gx/Rx/Gy) = SCTP/TCP **3868** | SBI HTTP/2 = TCP **443/8443** (TLS) or **80/8080**.",
        "exam_impact": "HIGH",
        "tags": ["ports", "protocols"],
    },
    {
        "id": "CV18",
        "domain_id": "D1",
        "category": "MUST_MEMORIZE",
        "title": "GUAMI & 5G-GUTI Exact Bit Widths (TS 23.003)",
        "body": "AMF ID = **24 bits** = AMF Region ID (**8 bits**) + AMF Set ID (**10 bits**) + AMF Pointer (**6 bits**). 5G-GUTI = GUAMI + **32-bit** 5G-TMSI. 5G-S-TMSI = **48 bits** (10b Set + 6b Ptr + 32b TMSI).",
        "exam_impact": "HIGH",
        "tags": ["GUAMI", "5G-GUTI", "bits"],
    },
    {
        "id": "CV19",
        "domain_id": "D3",
        "category": "MUST_MEMORIZE",
        "title": "Standardized SST Values & Slice Limits",
        "body": "SST: **1**=eMBB, **2**=URLLC, **3**=MIoT, **4**=V2X, **5**=HMTC, **6**=HDLLC. S-NSSAI = 8-bit SST + optional 24-bit SD. Max **8** S-NSSAIs in Allowed/Requested NSSAI; max **16** in Configured NSSAI; max **15** PDU Sessions per UE (PDU Session ID 1..15).",
        "exam_impact": "HIGH",
        "tags": ["SST", "S-NSSAI", "limits"],
    },
    {
        "id": "CV20",
        "domain_id": "D4",
        "category": "MUST_MEMORIZE",
        "title": "Key 5QI Numbers, PDBs & Resource Types",
        "body": "**5QI=1**: GBR Voice (100ms, $10^{-2}$, Prio 20) | **5QI=2**: GBR Video (150ms) | **5QI=5**: Non-GBR IMS Sig (100ms, $10^{-6}$, Prio 10) | **5QI=9**: Non-GBR Default Internet (300ms, Prio 90) | **5QI=82/83**: Delay-Critical GBR Discrete Auto (10ms, MDBV 255B/1354B) | **5QI=85**: HV Electricity (**5ms**!).",
        "exam_impact": "HIGH",
        "tags": ["5QI", "PDB", "MDBV"],
    },
    {
        "id": "CV21",
        "domain_id": "D2",
        "category": "MUST_MEMORIZE",
        "title": "Critical PFCP Cause Values (TS 29.244)",
        "body": "**1** = Request accepted | **64** = Request rejected | **65** = Session context not found | **66** = Mandatory IE missing | **69** = Invalid length | **70** = Mandatory IE incorrect | **72** = System failure | **73** = No resources available | **77** = No established PFCP Association.",
        "exam_impact": "HIGH",
        "tags": ["PFCP", "causes"],
    },
    {
        "id": "CV22",
        "domain_id": "D2",
        "category": "MUST_MEMORIZE",
        "title": "Critical 5GMM & 5GSM NAS Cause Codes (TS 24.501)",
        "body": "5GMM: **#3** Illegal UE | **#7** 5GS not allowed | **#11** PLMN not allowed | **#12** TA not allowed | **#13** Roaming not allowed in TA | **#20** MAC failure | **#21** Synch failure | **#62** No slices available. 5GSM: **#26** Insufficient resources | **#27** Missing/unknown DNN | **#28** Unknown PDU type | **#67** Insuff. res. slice+DNN | **#69** Insuff. res. slice.",
        "exam_impact": "HIGH",
        "tags": ["5GMM", "5GSM", "causes"],
    },
    {
        "id": "CV23",
        "domain_id": "D2",
        "category": "MUST_MEMORIZE",
        "title": "Key 5G NAS Timers (TS 24.501)",
        "body": "**T3510** = Registration Request (15s) | **T3511** = Registration retry (10s) | **T3512** = Periodic Registration Update (default 54 min) | **T3513** = Paging retransmission (AMF) | **T3550** = Registration Accept wait (6s) | **T3580** = PDU Session Establishment (16s) | **T3584/T3585** = Slice / Slice+DNN back-off.",
        "exam_impact": "MEDIUM",
        "tags": ["timers", "T3512", "T3513", "T3580"],
    },
    {
        "id": "CV24",
        "domain_id": "D1",
        "category": "MUST_MEMORIZE",
        "title": "3GPP Diameter Application IDs for `ADD DMRT`",
        "body": "**16777216** = Cx/Dx (IMS CSCF-HSS) | **16777236** = Rx (P-CSCF-PCRF/UPCF) | **16777238** = Gx (PGW-PCRF) | **16777251** = S6a/S6d (MME-HSS) | **4** = Base Accounting / Ro/Gy Credit-Control.",
        "exam_impact": "MEDIUM",
        "tags": ["Diameter", "AppID", "DMRT"],
    },
    {
        "id": "CV25",
        "domain_id": "D1",
        "category": "MUST_MEMORIZE",
        "title": "Subscriber ID Length Limits (TS 23.003)",
        "body": "IMSI (SUPI) = max **15** digits (3 MCC + 2/3 MNC + MSIN). IMEI = **15** digits. IMEISV (PEI) = **16** digits (14 + 2 SV). QFI = **6 bits** (0..63). Relative AMF Capacity = **0..255**.",
        "exam_impact": "MEDIUM",
        "tags": ["IMSI", "IMEISV", "QFI"],
    },
    {
        "id": "CV26",
        "domain_id": "D5",
        "category": "MUST_MEMORIZE",
        "title": "Routine O&M Capacity & SLA Red Lines",
        "body": "Registration & PDU Session SR >= **99.0%** | Handover SR >= **98.5%** | Paging SR >= **95.0%** | CPU warning **70%** / critical **85%** | License & UE IP Pool expansion trigger **80%** | TLS cert renewal window **30–60 days** ahead.",
        "exam_impact": "MEDIUM",
        "tags": ["KPI", "SLA", "thresholds"],
    },
    {
        "id": "CV27",
        "domain_id": "D4",
        "category": "MUST_MEMORIZE",
        "title": "5G-AKA Key Hierarchy (TS 33.501)",
        "body": "`K` (USIM/UDM) -> `CK, IK` -> `K_AUSF` (UDM ARPF) -> `K_SEAF` (AUSF, bound to SNN) -> `K_AMF` (AMF) -> `K_NASenc`, `K_NASint`, `K_gNB` -> `K_RRCenc`, `K_RRCint`, `K_UPenc`, `K_UPint`.",
        "exam_impact": "HIGH",
        "tags": ["5G-AKA", "keys", "security"],
    },
    {
        "id": "CV28",
        "domain_id": "D1",
        "category": "MUST_MEMORIZE",
        "title": "UDR & Charging Reference Points (N35 / N36 / N37 / N40)",
        "body": "**N35** = UDM <-> UDR | **N36** = PCF <-> UDR | **N37** = NEF <-> UDR | **N40** = SMF <-> CHF (Converged Charging) | **N32** = vSEPP <-> hSEPP (Roaming).",
        "exam_impact": "MEDIUM",
        "tags": ["N35", "N36", "N40", "N32"],
    },
    {
        "id": "CV29",
        "domain_id": "D6",
        "category": "MUST_MEMORIZE",
        "title": "ETSI MANO 6 Reference Points",
        "body": "**Os-Ma-nfvo** (OSS/BSS-NFVO) | **Or-Vnfm** (NFVO-VNFM) | **Or-Vi** (NFVO-VIM) | **Vi-Vnfm** (VIM-VNFM) | **Ve-Vnfm** (VNF/EMS-VNFM) | **Nf-Vi** (NFVI-VIM).",
        "exam_impact": "MEDIUM",
        "tags": ["ETSI", "MANO", "interfaces"],
    },
    {
        "id": "CV30",
        "domain_id": "D2",
        "category": "MUST_MEMORIZE",
        "title": "N3 GTP-U Overhead & Recommended Transport MTU",
        "body": "N3 GTP-U adds **36 bytes** (20B IPv4 + 8B UDP + 8B GTP-U) plus **8–12 bytes** for QFI PDU Session Container Extension Header = **44–48B** (more on IPv6). Underlay MTU should be **>= 1600 bytes** (or apply TCP MSS clamping ~1360B on UDG).",
        "exam_impact": "MEDIUM",
        "tags": ["MTU", "GTP-U", "MSS"],
    },

    # ===================== MNEMONIC (10 entries) =====================
    {
        "id": "CV31",
        "domain_id": "D1",
        "category": "MNEMONIC",
        "title": "GUAMI Bit Split: '8-10-6 = R-S-P' (Region-Set-Pointer)",
        "body": "Read **8-10-6** like an area code: **8**-bit Region, **10**-bit Set, **6**-bit Pointer = 24 bits total (then + 32-bit 5G-TMSI = 5G-GUTI).",
        "exam_impact": "HIGH",
        "tags": ["GUAMI", "mnemonic"],
    },
    {
        "id": "CV32",
        "domain_id": "D1",
        "category": "MNEMONIC",
        "title": "Diameter Stack Order: 'IP -> Peer -> Set -> Link -> Route'",
        "body": "`ADD IPADDR` -> `ADD DMPEER` -> `ADD DMLKS` -> `ADD DMLNK` -> `ADD DMRT`. Think: you build the **Set** (bucket) BEFORE dropping **Links** into it; delete in exact reverse!",
        "exam_impact": "HIGH",
        "tags": ["Diameter", "MML", "mnemonic"],
    },
    {
        "id": "CV33",
        "domain_id": "D1",
        "category": "MNEMONIC",
        "title": "PFCP Rules: 'P-F-Q-U-B' (Pick, Forward, QoS, Usage, Buffer)",
        "body": "**P**DR = Pick/detect packet | **F**AR = Forward/drop/buffer | **Q**ER = QoS/QFI/MBR | **U**RR = Usage charging report | **B**AR = Buffer idle DL packets.",
        "exam_impact": "HIGH",
        "tags": ["PFCP", "PDR", "FAR", "QER", "URR", "BAR"],
    },
    {
        "id": "CV34",
        "domain_id": "D1",
        "category": "MNEMONIC",
        "title": "Huawei CloudCore NE Roles: 'UNC Controls, UDG Data, UDM Data-of-Users, UPCF Policy, SPS Signals'",
        "body": "**UNC** = AMF/SMF/NSSF/NRF | **UDG** = UPF | **UDM** = UDM/AUSF/SIDF/ARPF | **UPCF** = PCF/PCRF | **SPS** = SCP/SEPP/BSF/DRA.",
        "exam_impact": "HIGH",
        "tags": ["CloudCore", "NE", "mnemonic"],
    },
    {
        "id": "CV35",
        "domain_id": "D1",
        "category": "MNEMONIC",
        "title": "NRF HTTP Verbs: 'PUT-in, PATCH-pulse, GET-find, DEL-bye, POST-token'",
        "body": "**PUT** = NFRegister | **PATCH** = Heartbeat/Update | **GET** = NFDiscovery | **DELETE** = NFDeregister | **POST** = OAuth2 AccessToken.",
        "exam_impact": "HIGH",
        "tags": ["NRF", "HTTP2", "mnemonic"],
    },
    {
        "id": "CV36",
        "domain_id": "D2",
        "category": "MNEMONIC",
        "title": "5GMM Auth Errors: '20 = Bad Key (MAC), 21 = Bad Clock (SQN)'",
        "body": "Cause **#20** = MAC failure (wrong Ki/OPc -> fix `MOD KI`). Cause **#21** = Synch failure (SQN drift -> auto-recovers via AUTS).",
        "exam_impact": "HIGH",
        "tags": ["Cause #20", "Cause #21", "mnemonic"],
    },
    {
        "id": "CV37",
        "domain_id": "D1",
        "category": "MNEMONIC",
        "title": "Diameter App-IDs: '6 is Rx, 8 is Gx, 51 is S6a'",
        "body": "All start with `167772`: `...36` = **Rx** (Voice AF), `...38` = **Gx** (SM Policy), `...51` = **S6a** (HSS Auth), `...16` = **Cx** (IMS CSCF).",
        "exam_impact": "MEDIUM",
        "tags": ["Diameter", "AppID", "mnemonic"],
    },
    {
        "id": "CV38",
        "domain_id": "D3",
        "category": "MNEMONIC",
        "title": "SBA Models A-B-C-D: 'A=Alone, B=Browse, C=Courier, D=Delegate'",
        "body": "**A** = Direct without NRF | **B** = Direct + Consumer browses NRF | **C** = Indirect via SCP courier (Consumer browses NRF) | **D** = Indirect + SCP delegates NRF discovery.",
        "exam_impact": "HIGH",
        "tags": ["SBA", "SCP", "mnemonic"],
    },
    {
        "id": "CV39",
        "domain_id": "D6",
        "category": "MNEMONIC",
        "title": "OpenStack Core 6: 'K-N-N-C-S-G'",
        "body": "**K**eystone (ID) | **N**ova (Compute) | **N**eutron (Network) | **C**inder (Block disk — like a cinder block!) | **S**wift (Object) | **G**lance (Images).",
        "exam_impact": "MEDIUM",
        "tags": ["OpenStack", "mnemonic"],
    },
    {
        "id": "CV40",
        "domain_id": "D3",
        "category": "MNEMONIC",
        "title": "SST 1-2-3-4: 'Broadband, Ultra-Low, IoT, Cars'",
        "body": "**1** = eMBB (Broadband), **2** = URLLC (Ultra-Low Latency), **3** = MIoT (Massive IoT), **4** = V2X (Vehicles/Cars), **5** = HMTC, **6** = HDLLC.",
        "exam_impact": "MEDIUM",
        "tags": ["SST", "slicing", "mnemonic"],
    },

    # ===================== VENDOR_MINDSET (10 entries) =====================
    {
        "id": "CV41",
        "domain_id": "D1",
        "category": "VENDOR_MINDSET",
        "title": "Huawei Converged Single-Core Strategy (2G/3G/4G/5G Combo Nodes)",
        "body": "Huawei strongly emphasizes converged NEs (`CloudUNC` = AMF+SMF+MME+SGW-C+PGW-C; `CloudUDG` = UPF+SGW-U+PGW-U; `CloudUDM` = UDM+HSS+AUSF) because combo nodes keep UE IPs intact during 4G<->5G N26 interworking and reduce inter-NE signaling hops.",
        "exam_impact": "HIGH",
        "tags": ["Huawei", "convergence", "CloudCore"],
    },
    {
        "id": "CV42",
        "domain_id": "D1",
        "category": "VENDOR_MINDSET",
        "title": "Huawei Strictly Separates Static Config (`LST`) vs Runtime Status (`DSP`)",
        "body": "In H35-651 scenario questions, Huawei tests whether you verify configuration (`LST`) AND operational state (`DSP`). Commissioning is NEVER considered complete until `DSP` confirms `NORMAL`/`REGISTERED`/`OPEN`!",
        "exam_impact": "HIGH",
        "tags": ["Huawei", "MML", "LST", "DSP"],
    },
    {
        "id": "CV43",
        "domain_id": "D2",
        "category": "VENDOR_MINDSET",
        "title": "Huawei Fault Isolation Discipline: Alarm -> Scope -> Change Log -> Targeted Trace",
        "body": "Huawei O&M methodology rejects blind reboots or parameter guessing. Always check `LST ALM` + `LST OPTLOG`, isolate single-UE vs single-gNB vs whole-DNN scope, then run a targeted `ADD USRTRACE` and read exact cause codes.",
        "exam_impact": "HIGH",
        "tags": ["Huawei", "troubleshooting", "SOP"],
    },
    {
        "id": "CV44",
        "domain_id": "D1",
        "category": "VENDOR_MINDSET",
        "title": "Huawei CloudCore Stateless Microservices + Distributed UDSF State Store",
        "body": "Expect Huawei exam items praising three-layer decoupling: Load Balancer (SLB) -> Stateless Business Logic Pods -> Distributed State DB (UDSF/UDR), enabling N+K redundancy and hitless in-service upgrades.",
        "exam_impact": "MEDIUM",
        "tags": ["Huawei", "cloud-native", "UDSF"],
    },
    {
        "id": "CV45",
        "domain_id": "D5",
        "category": "VENDOR_MINDSET",
        "title": "MAE (MBB Automation Engine) Is Huawei's Unified 5GC EMS",
        "body": "Huawei's EMS for 5GC CloudCore is **MAE** (formerly U2020), handling centralized alarm correlation, KPI dashboards, automated MML scripting, cross-NE end-to-end signaling trace, and scheduled backups.",
        "exam_impact": "MEDIUM",
        "tags": ["MAE", "EMS", "O&M"],
    },
    {
        "id": "CV46",
        "domain_id": "D3",
        "category": "VENDOR_MINDSET",
        "title": "Huawei Vo5G Target Architecture: VoNR with Seamless EPS Fallback Backup",
        "body": "Huawei positions **EPS Fallback via N26** as the pragmatic early-SA voice bridge while NR coverage matures, transitioning smoothly to native **VoNR (`5QI=1`)** with N26 handover backup at 5G coverage edges.",
        "exam_impact": "MEDIUM",
        "tags": ["Huawei", "VoNR", "EPS Fallback"],
    },
    {
        "id": "CV47",
        "domain_id": "D1",
        "category": "VENDOR_MINDSET",
        "title": "Strict VRF / VPN Plane Isolation in Huawei 5GC LLD",
        "body": "Huawei LLD templates strictly separate `VPN_OM`, `VPN_N2`, `VPN_N3`, `VPN_N4`, `VPN_N6`, `VPN_SBI`, and `VPN_N26` so user-plane traffic storms or external N6 attacks can never impact control-plane N2/N4/SBI stability.",
        "exam_impact": "MEDIUM",
        "tags": ["VPN", "VRF", "LLD", "security"],
    },
    {
        "id": "CV48",
        "domain_id": "D5",
        "category": "VENDOR_MINDSET",
        "title": "Zero-Risk Maintenance Rule: Backup Off-Box & Rollback Script Before Any Change",
        "body": "Huawei exam questions on software patches, license loads, or MML cutovers always grade `BKP DB` + alarm pre-check + rollback script verification as mandatory prerequisites.",
        "exam_impact": "MEDIUM",
        "tags": ["backup", "change-control", "O&M"],
    },
    {
        "id": "CV49",
        "domain_id": "D6",
        "category": "VENDOR_MINDSET",
        "title": "Huawei NFVI Telecom Acceleration Stack on CloudUDG",
        "body": "Huawei CloudUDG relies on bare-metal/container DPDK + SR-IOV + NUMA affinity + HugePages (not generic kernel OVS) to guarantee carrier-grade 100G–400G+ UPF forwarding.",
        "exam_impact": "MEDIUM",
        "tags": ["UDG", "DPDK", "SR-IOV"],
    },
    {
        "id": "CV50",
        "domain_id": "D1",
        "category": "VENDOR_MINDSET",
        "title": "Huawei Exam Weight Dominance: D1 (60%) + D2 (20%) = 80% of Your Score!",
        "body": "Four-fifths of H35-651 V1.0 comes from **5G SA Core Deployment & Commissioning (60%)** and **Advanced O&M & Troubleshooting (20%)**. Master MML commissioning order, N2/N4/SBI/UDM/SPS parameters, and cause-code trace diagnosis above all else!",
        "exam_impact": "HIGH",
        "tags": ["blueprint", "strategy", "H35-651"],
    },

    # ===================== DELTA_2026 (10 entries) =====================
    {
        "id": "CV51",
        "domain_id": "D1",
        "category": "DELTA_2026",
        "title": "Full Cloud-Native CNF (Kubernetes + Multus) Replaces Legacy VM VNFs",
        "body": "Modern Huawei CloudCore deployments run on Kubernetes CNFs with Multus multi-interface CNI, HPA horizontal pod autoscaling, and Helm/CNF LCM rather than static OpenStack VMs alone.",
        "exam_impact": "HIGH",
        "tags": ["CNF", "Kubernetes", "Multus"],
    },
    {
        "id": "CV52",
        "domain_id": "D1",
        "category": "DELTA_2026",
        "title": "SCP Model D (Delegated Discovery) Standard in Large-Scale 5G SA Meshes",
        "body": "3GPP R16+ large networks deploy **Model D** indirect communication via **CloudSPS (SCP)** so NFs offload discovery, circuit-breaking, canary routing, and overload shedding (`3gpp-Sbi-Oci`) to the service mesh.",
        "exam_impact": "HIGH",
        "tags": ["SCP", "Model D", "R16"],
    },
    {
        "id": "CV53",
        "domain_id": "D3",
        "category": "DELTA_2026",
        "title": "3GPP R16/R17 Standardized SSTs Expanded to SST=5 (HMTC) and SST=6 (HDLLC)",
        "body": "Beyond R15's SST 1–4 (eMBB, URLLC, MIoT, V2X), 3GPP TS 23.501 added **SST=5** (HMTC, R16) and **SST=6** (HDLLC for XR/industrial high-rate low-latency, R17).",
        "exam_impact": "MEDIUM",
        "tags": ["SST", "R16", "R17", "slicing"],
    },
    {
        "id": "CV54",
        "domain_id": "D3",
        "category": "DELTA_2026",
        "title": "VoNR Commercial Maturity & EVS-SWB High-Definition Voice",
        "body": "Commercial 5G SA networks increasingly enable native **VoNR** (`5QI=1` with EVS-SWB/FB codecs and BSF-backed multi-PCF routing) while keeping N26 EPS Fallback solely as an edge-of-coverage safety net.",
        "exam_impact": "MEDIUM",
        "tags": ["VoNR", "BSF", "EVS"],
    },
    {
        "id": "CV55",
        "domain_id": "D3",
        "category": "DELTA_2026",
        "title": "5G-Advanced (5G-A / R18) RedCap & Deterministic URLLC / TSN Integration",
        "body": "3GPP R17/R18 RedCap (Reduced Capability IoT) UEs register with explicit RedCap indicators in 5G Core (AMF/SMF/PCF), while industrial slices leverage **Ethernet PDU Sessions** + `5QI=82–85` + IEEE 802.1 TSN over UPF.",
        "exam_impact": "MEDIUM",
        "tags": ["5G-A", "RedCap", "TSN", "Ethernet"],
    },
    {
        "id": "CV56",
        "domain_id": "D1",
        "category": "DELTA_2026",
        "title": "Zero-Trust SBA Security: Mandatory mTLS 1.3 + OAuth 2.0 JWT + SUCI Profile A/B",
        "body": "Commercial SA cores disable Null-Scheme SUCI (enforcing ECIES Profile A/B via SIDF `ADD HNKEY`), enforce mTLS + NRF OAuth 2.0 client credentials across all SBI calls, and protect inter-PLMN roaming via SEPP N32-c/N32-f PRINS.",
        "exam_impact": "HIGH",
        "tags": ["Zero Trust", "mTLS", "OAuth2", "SUCI"],
    },
    {
        "id": "CV57",
        "domain_id": "D2",
        "category": "DELTA_2026",
        "title": "NWDAF & AI-Assisted Autonomous Core O&M (Autonomous Driving Network)",
        "body": "3GPP R16/R17 **NWDAF** (Network Data Analytics Function) ingests NF event exposure (`Namf_EventExposure`, `Nsmf_EventExposure`) to predict slice load, detect anomalous signaling storms, and trigger proactive CNF scaling.",
        "exam_impact": "MEDIUM",
        "tags": ["NWDAF", "ADN", "AIOps"],
    },
    {
        "id": "CV58",
        "domain_id": "D3",
        "category": "DELTA_2026",
        "title": "ATSSS (Access Traffic Steering, Switching and Splitting) with MAR PFCP Rules",
        "body": "3GPP R16/R17 **ATSSS** enables a Multi-Access PDU Session spanning 5G NR + Wi-Fi (N3IWF/TNGF) simultaneously using MPTCP/ATSSS-LL and **MAR (Multi-Access Rule)** over N4 PFCP.",
        "exam_impact": "LOW",
        "tags": ["ATSSS", "MAR", "PFCP"],
    },
    {
        "id": "CV59",
        "domain_id": "D1",
        "category": "DELTA_2026",
        "title": "N40 Converged Charging (CHF) Replaces Separate 4G Gy/Gz Charging Stacks",
        "body": "5G SA unifies online and offline charging onto **N40 (`Nchf_ConvergedCharging`)** over HTTP/2 SBI driven by UPF **URR** volume/time reports over N4 PFCP.",
        "exam_impact": "MEDIUM",
        "tags": ["N40", "CHF", "URR"],
    },
    {
        "id": "CV60",
        "domain_id": "D1",
        "category": "DELTA_2026",
        "title": "URSP-Driven Multi-Slice Smartphones & Enterprise Slice Steering",
        "body": "Modern Android/iOS 5G SA handsets consume **URSP** rules pushed from CloudUPCF via AMF (`N15 -> N1`) to steer specific enterprise apps, gaming, or XR streams automatically onto dedicated S-NSSAI slices and MEC DNNs.",
        "exam_impact": "MEDIUM",
        "tags": ["URSP", "slicing", "UPCF"],
    },
]


_RAW_FLASHCARDS: list[tuple[str, str, str, str, str, str, list[str]]] = [
    # ==================== DECK 1: MML Syntax & Cloze (80 cards) ====================
    ("D1", "MML Syntax & Cloze", "SYNTAX", "Huawei MML: Add logical IPv4 address for N2 on CloudUNC", 'ADD IPADDR: IPNAME="AMF_N2_IP1", VPNNAME="VPN_N2", IPADDR="10.10.2.10", MASK="255.255.255.0", INTERFACE="N2";', "Logical IP before SCTP", ["MML", "IPADDR", "N2"]),
    ("D1", "MML Syntax & Cloze", "SYNTAX", "Huawei MML: Add static IP route in VPN_N2 toward gNodeB subnet", 'ADD IPRT: VPNNAME="VPN_N2", DSTIP="10.20.0.0", DSTMASK="255.255.0.0", NEXTHOP="10.10.2.1";', "Static route inside VRF", ["MML", "IPRT", "N2"]),
    ("D1", "MML Syntax & Cloze", "SYNTAX", "Huawei MML: Add dual-homed N2 NGAP SCTP host on CloudUNC", 'ADD SCTPHOST: HOSTNAME="AMF_N2_SCTP1", VPNNAME="VPN_N2", IP1="10.10.2.10", IP2="10.10.2.11", PORT=38412, PROTOCOL="NGAP";', "Port 38412, dual IPs", ["MML", "SCTPHOST", "N2"]),
    ("D1", "MML Syntax & Cloze", "SYNTAX", "Huawei MML: Add static gNodeB SCTP peer on CloudUNC", 'ADD SCTPPEER: PEERNAME="GNB_001", HOSTNAME="AMF_N2_SCTP1", PEERIP1="10.20.1.50", PEERPORT=38412;', "Binds peer to SCTPHOST", ["MML", "SCTPPEER", "N2"]),
    ("D1", "MML Syntax & Cloze", "SYNTAX", "Huawei MML: Add local GUAMI on CloudUNC AMF", 'ADD GUAMI: MCC="460", MNC="00", AMFREGIONID=1, AMFSETID=10, AMFPTR=1;', "8b Region, 10b Set, 6b Ptr", ["MML", "GUAMI", "AMF"]),
    ("D1", "MML Syntax & Cloze", "SYNTAX", "Huawei MML: Add 24-bit 5G Tracking Area Identity on CloudUNC", 'ADD TAI: MCC="460", MNC="00", TAC="000101", TAIGRP="TAIGRP_SH_01";', "6 hex chars for 5G TAC", ["MML", "TAI", "TAC"]),
    ("D1", "MML Syntax & Cloze", "SYNTAX", "Huawei MML: Add 5G Network Slice (S-NSSAI) on CloudUNC", 'ADD PNFNS: NSNAME="NS_EMBB_01", SST=1, SD="010203";', "SST mandatory, SD optional", ["MML", "PNFNS", "S-NSSAI"]),
    ("D1", "MML Syntax & Cloze", "SYNTAX", "Huawei MML: Add User Plane Service Area mapping TAC to UPF on CloudUNC", 'ADD UPAREA: UPAREANAME="UPA_METRO_EAST", MCC="460", MNC="00", TAC="000101", UPFNAME="UPF_EAST_01";', "SMF UPF topology selection", ["MML", "UPAREA", "SMF"]),
    ("D1", "MML Syntax & Cloze", "SYNTAX", "Huawei MML: Add DNN profile (`internet`) on CloudUNC SMF", 'ADD PNFDNN: DNNNAME="internet", PDUTYPE="IPV4V6", SSCMODE="SSC1", IPALLOCMODE="SMF_POOL", POOLNAME="POOL_INET_V4", NSNAME="NS_EMBB_01";', "Binds DNN to pool & slice", ["MML", "PNFDNN", "DNN"]),
    ("D1", "MML Syntax & Cloze", "SYNTAX", "Huawei MML: Add N4 PFCP peer (UPF) on CloudUNC SMF", 'ADD N4PEER: PEERNAME="UPF_EAST_01", LOCALIPNAME="SMF_N4_IP1", PEERIP="10.10.40.10", PEERPORT=8805, HBTIMER=10;', "UDP 8805 to UDG", ["MML", "N4PEER", "PFCP"]),
    ("D1", "MML Syntax & Cloze", "SYNTAX", "Huawei MML: Modify N4 PFCP peer heartbeat timer on CloudUNC", 'MOD N4PEER: PEERNAME="UPF_EAST_01", HBTIMER=5;', "In-place update of HBTIMER", ["MML", "MOD", "N4PEER"]),
    ("D1", "MML Syntax & Cloze", "SYNTAX", "Huawei MML: Add SMF PFCP peer on CloudUDG (UPF)", 'ADD PFCPPEER: PEERNAME="SMF_UNC_01", LOCALIPNAME="UPF_N4_IP1", PEERIP="10.10.4.10", PEERPORT=8805;', "UPF side of N4", ["MML", "PFCPPEER", "UDG"]),
    ("D1", "MML Syntax & Cloze", "SYNTAX", "Huawei MML: Add UE IPv4 Pool on CloudUDG (UPF)", 'ADD IPPOOL: POOLNAME="POOL_INET_V4", STARTIP="100.64.0.1", ENDIP="100.64.255.254", MASK="255.255.0.0", DNN="internet";', "Non-overlapping per UPF", ["MML", "IPPOOL", "UDG"]),
    ("D1", "MML Syntax & Cloze", "SYNTAX", "Huawei MML: Expand an exhausted UE IP Pool on CloudUDG", 'ADD IPSEG: POOLNAME="POOL_INET_V4", STARTIP="100.65.0.1", ENDIP="100.65.255.254", MASK="255.255.0.0";', "Also add N6 return route", ["MML", "IPSEG", "UDG"]),
    ("D1", "MML Syntax & Cloze", "SYNTAX", "Huawei MML: Add local NFProfile for NRF registration", 'ADD NFPROFILE: NFINSTID="11111111-2222-3333-4444-555555555501", NFTYPE="AMF", PRIORITY=10, CAPACITY=100, HEARTBEATTIMER=60;', "UUID + NFType + heartbeat", ["MML", "NFPROFILE", "NRF"]),
    ("D1", "MML Syntax & Cloze", "SYNTAX", "Huawei MML: Add SBI HTTP/2 service endpoint", 'ADD SBISRV: SRVNAME="Namf_Communication", IPNAME="UNC_SBI_IP1", PORT=8443, SCHEME="HTTPS", VER="v1";', "Binds SBI service to IP", ["MML", "SBISRV", "SBI"]),
    ("D1", "MML Syntax & Cloze", "SYNTAX", "Huawei MML: Add Primary NRF client address", 'ADD NRFCLIENT: CLIENTNAME="NRF_PRI", NRFIP="10.10.100.10", NRFPORT=8443, SCHEME="HTTPS", PRIORITY=1;', "Lower PRIORITY = preferred", ["MML", "NRFCLIENT", "NRF"]),
    ("D1", "MML Syntax & Cloze", "SYNTAX", "Huawei MML: Add Remote Diameter Peer (`DMPEER`)", 'ADD DMPEER: PEERNAME="DRA_CORE_01", HOSTNAME="dra01.epc.mnc000.mcc460.3gppnetwork.org", REALM="epc.mnc000.mcc460.3gppnetwork.org";', "Step 1 of Diameter stack", ["MML", "DMPEER", "Diameter"]),
    ("D1", "MML Syntax & Cloze", "SYNTAX", "Huawei MML: Add Diameter Link Set (`DMLKS`) in load-share mode", 'ADD DMLKS: LKSNAME="LKS_DRA_01", PEERNAME="DRA_CORE_01", WORKMODE="LOADSHARE";', "Step 2 of Diameter stack", ["MML", "DMLKS", "Diameter"]),
    ("D1", "MML Syntax & Cloze", "SYNTAX", "Huawei MML: Add SCTP Diameter Link (`DMLNK`) on port 3868", 'ADD DMLNK: LNKNAME="LNK_DRA_01A", LKSNAME="LKS_DRA_01", PROTOCOL="SCTP", LOCALIP="10.10.50.10", LOCALPORT=3868, PEERIP="10.10.51.10", PEERPORT=3868, ROLE="CLIENT";', "Step 3 of Diameter stack", ["MML", "DMLNK", "Diameter"]),
    ("D1", "MML Syntax & Cloze", "SYNTAX", "Huawei MML: Add Diameter Route (`DMRT`) for Rx App-ID 16777236", 'ADD DMRT: RTNAME="RT_RX_IMS", DSTREALM="ims.mnc000.mcc460.3gppnetwork.org", APPID=16777236, LKSNAME="LKS_DRA_01", PRIORITY=1;', "Step 4 of Diameter stack", ["MML", "DMRT", "Rx"]),
    ("D1", "MML Syntax & Cloze", "SYNTAX", "Huawei MML: Provision subscriber Milenage Ki and OPc on CloudUDM", 'ADD KI: IMSI="460001234567890", KIVALUE="00112233445566778899AABBCCDDEEFF", KTYPE="MILENAGE", OPCTYPE="OPC", OPCVALUE="A1B2C3D4E5F60718293A4B5C6D7E8F90", SQN="000000000000";', "Must match USIM exactly", ["MML", "ADD KI", "UDM"]),
    ("D1", "MML Syntax & Cloze", "SYNTAX", "Huawei MML: Repair mismatched OPc on CloudUDM without deleting subscriber", 'MOD KI: IMSI="460001234567890", OPCVALUE="A1B2C3D4E5F60718293A4B5C6D7E8F90";', "Fixes 5GMM Cause #20", ["MML", "MOD KI", "UDM"]),
    ("D1", "MML Syntax & Cloze", "SYNTAX", "Huawei MML: Add SIDF Home Network Private Key for SUCI Profile A", 'ADD HNKEY: KEYID=1, SCHEME="PROFILE_A", PRIVKEY="<64-hex-privkey>";', "Profile A = Curve25519", ["MML", "HNKEY", "SIDF"]),
    ("D1", "MML Syntax & Cloze", "SYNTAX", "Huawei MML: Create 5G base subscriber record on CloudUDM", 'ADD 5GSUB: SUPI="imsi-460001234567890", GPSI="msisdn-8613900000001", UEAMBRUL=500000, UEAMBRDL=1000000;', "Sets SUPI, GPSI, UE-AMBR", ["MML", "5GSUB", "UDM"]),
    ("D1", "MML Syntax & Cloze", "SYNTAX", "Huawei MML: Bind subscribed slice and DNN (`SMDATA`) on CloudUDM", 'ADD SMDATA: SUPI="imsi-460001234567890", SST=1, SD="010203", DEFAULTSLICE="YES", DNN="internet", DEFAULTDNN="YES", DEF5QI=9, ARP=8, SESSAMBRUL=500000, SESSAMBRDL=1000000;', "Mark at least 1 default slice", ["MML", "SMDATA", "UDM"]),
    ("D1", "MML Syntax & Cloze", "SYNTAX", "Huawei MML: Add dynamic VoNR 5QI=1 PCC rule on CloudUPCF", 'ADD PCCRULE: RULENAME="PCC_VONR_VOICE", QOS5QI=1, ARP=2, GBRUL=64, GBRDL=64, MBRUL=128, MBRDL=128, PRECEDENCE=10;', "5QI=1 GBR voice rule", ["MML", "PCCRULE", "UPCF"]),
    ("D1", "MML Syntax & Cloze", "SYNTAX", "Huawei MML: Configure N26 GTPv2-C MME peer on CloudUNC", 'ADD N26PEER: PEERNAME="MME_METRO_01", LOCALIPNAME="AMF_N26_IP1", PEERIP="10.10.26.50", PEERPORT=2123, MMEGI=32768, MMEC=1;', "UDP 2123 to 4G MME", ["MML", "N26PEER", "UNC"]),
    ("D1", "MML Syntax & Cloze", "SYNTAX", "Huawei MML: Configure UL CL local breakout rule on Edge CloudUDG", 'ADD ULCL: ULCLNAME="ULCL_FACTORY", DSTIP="192.168.50.0", DSTMASK="255.255.255.0", DNAI="DNAI_FACTORY_01";', "MEC IPv4 transparent breakout", ["MML", "ULCL", "UDG"]),
    ("D2", "MML Syntax & Cloze", "SYNTAX", "Huawei MML: Start targeted VIP subscriber signaling trace on CloudUNC", 'ADD USRTRACE: TRACENAME="TRC_VIP_01", IMSI="460009998887776", INTERFACES="N1_N2_N4_SBI";', "Low overhead on live NE", ["MML", "USRTRACE", "trace"]),
    ("D2", "MML Syntax & Cloze", "SYNTAX", "Huawei MML: Stop and remove a completed signaling trace task", 'RMV TRACE: TRACENAME="TRC_VIP_01";', "Always clean up traces", ["MML", "RMV TRACE", "trace"]),
    ("D1", "MML Syntax & Cloze", "SYNTAX", "Huawei MML: Display live N4 PFCP association status on CloudUNC", "DSP PFCPNODE:;", "Runtime UP/DOWN state", ["MML", "DSP", "PFCP"]),
    ("D1", "MML Syntax & Cloze", "SYNTAX", "Huawei MML: Display live N4 PFCP peer status on CloudUDG", "DSP PFCPPEER:;", "UDG-side N4 check", ["MML", "DSP", "UDG"]),
    ("D1", "MML Syntax & Cloze", "SYNTAX", "Huawei MML: Display live N2 SCTP and NGAP link status on CloudUNC", "DSP SCTPLNK:; and DSP NGAP:;", "Verify gNodeB associations", ["MML", "DSP", "NGAP"]),
    ("D1", "MML Syntax & Cloze", "SYNTAX", "Huawei MML: Display live NRF registration status on any 5GC NF", "DSP NRFREG:;", "Checks REGISTERED vs SUSPENDED", ["MML", "DSP", "NRF"]),
    ("D1", "MML Syntax & Cloze", "SYNTAX", "Huawei MML: Display live SBI HTTP/2 TCP/TLS connections", "DSP HTTP2LNK:;", "Checks SBI transport health", ["MML", "DSP", "HTTP2"]),
    ("D1", "MML Syntax & Cloze", "SYNTAX", "Huawei MML: Display live Diameter link status on CloudSPS/UPCF", "DSP DMLNK:;", "Checks OPEN/DOWN state", ["MML", "DSP", "Diameter"]),
    ("D1", "MML Syntax & Cloze", "SYNTAX", "Huawei MML: Display live registered UE count on CloudUNC", "DSP USRNUM:;", "ATP & daily KPI check", ["MML", "DSP", "USRNUM"]),
    ("D1", "MML Syntax & Cloze", "SYNTAX", "Huawei MML: Display active PDU Sessions on CloudUNC / CloudUDG", "DSP SESSION:;", "Live session table count", ["MML", "DSP", "SESSION"]),
    ("D5", "MML Syntax & Cloze", "SYNTAX", "Huawei MML: Query active alarms and historical alarm log", 'LST ALM:; and LST ALMLOG: STARTTIME="...", ENDTIME="...";', "Always first triage step", ["MML", "ALM", "O&M"]),
    ("D5", "MML Syntax & Cloze", "SYNTAX", "Huawei MML: Query recent configuration operation logs for change correlation", "LST OPTLOG:;", "Finds recent bad cutovers", ["MML", "OPTLOG", "O&M"]),
    ("D5", "MML Syntax & Cloze", "SYNTAX", "Huawei MML: Check live CPU, Memory, and License utilization", "DSP CPU:; DSP MEM:; DSP LICENSE:;", "Daily & weekly health check", ["MML", "CPU", "LICENSE"]),
    ("D5", "MML Syntax & Cloze", "SYNTAX", "Huawei MML: Verify SBI/TLS certificate validity dates", "LST CERT:;", "Renew 30-60 days pre-expiry", ["MML", "CERT", "O&M"]),
    ("D5", "MML Syntax & Cloze", "SYNTAX", "Huawei MML: Trigger full NE database/config backup before patching", "BKP DB:;", "Export off-NE to MAE/SFTP", ["MML", "BKP DB", "O&M"]),
    ("D5", "MML Syntax & Cloze", "SYNTAX", "Huawei MML: Check live NTP synchronization status", "DSP NTP:;", "Prevents OAuth2 JWT clock skew", ["MML", "NTP", "O&M"]),
    ("D1", "MML Syntax & Cloze", "SYNTAX", "Huawei MML: Check NE software version and installed patches", "LST VER:;", "Baseline version audit", ["MML", "VER", "O&M"]),
    ("D1", "MML Syntax & Cloze", "SYNTAX", "Huawei MML: Display live UE IP Pool utilization on CloudUDG", "DSP IPPOOL:;", "Warn at >=80% utilization", ["MML", "IPPOOL", "UDG"]),
    ("D1", "MML Syntax & Cloze", "SYNTAX", "Huawei MML: Display live GTP-U N3/N9 status on CloudUDG", "DSP GTPU:;", "User-plane tunnel check", ["MML", "GTPU", "UDG"]),
    ("D1", "MML Syntax & Cloze", "CLOZE", "Diameter creation order: ADD IPADDR -> {{c1::ADD DMPEER}} -> {{c2::ADD DMLKS}} -> ADD DMLNK -> ADD DMRT", "Peer -> Link Set -> Link -> Route", "Set before Link", ["MML", "Diameter", "order"]),
    ("D1", "MML Syntax & Cloze", "CLOZE", "Diameter removal order: RMV DMRT -> {{c1::RMV DMLNK}} -> {{c2::RMV DMLKS}} -> RMV DMPEER -> RMV IPADDR", "Exact reverse of creation order", "Links before Link Set", ["MML", "RMV", "Diameter"]),
    ("D1", "MML Syntax & Cloze", "CLOZE", "In Huawei MML, `{{c1::LST}}` queries static DB configuration while `{{c2::DSP}}` queries live operational runtime state.", "LST = static; DSP = dynamic", "List vs Display", ["MML", "LST", "DSP"]),
    ("D1", "MML Syntax & Cloze", "CLOZE", "Changing a primary key attribute (e.g., `DNNNAME`) in Huawei MML cannot use `MOD`; you must execute `{{c1::RMV}}` followed by `{{c2::ADD}}`.", "Primary keys are immutable in MOD", "Remove then re-add", ["MML", "MOD", "RMV"]),
    ("D1", "MML Syntax & Cloze", "CLOZE", "To bind a geographic TAC/TAI to a candidate UPF on CloudUNC SMF, execute `{{c1::ADD UPAREA}}`.", "User Plane Area mapping", "TAC -> UPF", ["MML", "UPAREA"]),
    ("D1", "MML Syntax & Cloze", "CLOZE", "To configure a 5G Network Slice (SST + SD) on CloudUNC, execute `{{c1::ADD PNFNS}}`.", "Packet Network Function Network Slice", "Slice config on UNC", ["MML", "PNFNS"]),
    ("D1", "MML Syntax & Cloze", "CLOZE", "To configure a Data Network Name (DNN), PDU type, and SSC mode on CloudUNC, execute `{{c1::ADD PNFDNN}}`.", "Packet Network Function DNN", "DNN config on UNC", ["MML", "PNFDNN"]),
    ("D1", "MML Syntax & Cloze", "CLOZE", "In `ADD NRFCLIENT`, a {{c1::lower}} numerical `PRIORITY` value indicates the preferred Primary NRF.", "Priority 1 beats Priority 2", "Smaller = higher preference", ["MML", "NRFCLIENT"]),
    ("D1", "MML Syntax & Cloze", "CLOZE", "In `ADD DMLKS`, setting `WORKMODE=\"{{c1::LOADSHARE}}\"` distributes Diameter transactions across all active links in the set.", "Active-active Diameter load sharing", "Opposite of ACTIVE_STANDBY", ["MML", "DMLKS"]),
    ("D1", "MML Syntax & Cloze", "CLOZE", "To prevent `5GMM Cause #62` when a UE omits Requested NSSAI, at least one slice in `ADD SMDATA` must set `{{c1::DEFAULTSLICE=\"YES\"}}`.", "Default subscribed S-NSSAI on UDM", "UDM subscriber provisioning", ["MML", "SMDATA", "Cause #62"]),
    ("D1", "MML Syntax & Cloze", "CLOZE", "For DNN `ims` in CloudUDM `ADD SMDATA`, set `DEF5QI={{c1::5}}` (IMS SIP signaling), NEVER `5QI=1`.", "5QI=5 is default IMS flow", "5QI=1 is dynamic per call", ["MML", "SMDATA", "IMS"]),
    ("D1", "MML Syntax & Cloze", "CLOZE", "In `ADD DMLNK`, if both ends of a Diameter connection are set to `ROLE=\"CLIENT\"`, fix one end using `{{c1::MOD DMLNK}}` to `ROLE=\"SERVER\"`.", "One peer must passively listen on 3868", "Diameter transport role", ["MML", "DMLNK", "MOD"]),
    ("D1", "MML Syntax & Cloze", "SYNTAX", "Huawei MML: Remove an obsolete DNN profile on CloudUNC", 'RMV PNFDNN: DNNNAME="old.iot";', "Remove DNN before removing its PNFNS", ["MML", "RMV", "PNFDNN"]),
    ("D1", "MML Syntax & Cloze", "SYNTAX", "Huawei MML: Remove an obsolete User Plane Area on CloudUNC", 'RMV UPAREA: UPAREANAME="UPA_OLD";', "Clean up stale TAC->UPF mapping", ["MML", "RMV", "UPAREA"]),
    ("D1", "MML Syntax & Cloze", "SYNTAX", "Huawei MML: Remove an obsolete Network Slice on CloudUNC", 'RMV PNFNS: NSNAME="NS_OLD";', "Remove referencing PNFDNN first", ["MML", "RMV", "PNFNS"]),
    ("D1", "MML Syntax & Cloze", "SYNTAX", "Huawei MML: Remove an obsolete logical IP address", 'RMV IPADDR: IPNAME="OLD_IP1";', "Remove all referencing links/hosts first", ["MML", "RMV", "IPADDR"]),
    ("D1", "MML Syntax & Cloze", "SYNTAX", "Huawei MML: Remove a subscriber's authentication key on CloudUDM", 'RMV KI: IMSI="460001234567890";', "Remove 5GSUB/SMDATA cleanly too", ["MML", "RMV", "KI"]),
    ("D1", "MML Syntax & Cloze", "SYNTAX", "Huawei MML: Modify DNN SSC mode on CloudUNC in place", 'MOD PNFDNN: DNNNAME="mec.factory", SSCMODE="SSC3";', "Updates non-key DNN attribute", ["MML", "MOD", "PNFDNN"]),
    ("D1", "MML Syntax & Cloze", "SYNTAX", "Huawei MML: Modify User Plane Area target UPF on CloudUNC", 'MOD UPAREA: UPAREANAME="UPA_METRO_EAST", UPFNAME="UPF_EAST_02";', "Steers TAC traffic to new UPF", ["MML", "MOD", "UPAREA"]),
    ("D1", "MML Syntax & Cloze", "SYNTAX", "Huawei MML: Modify Diameter Peer Realm on CloudSPS", 'MOD DMPEER: PEERNAME="DRA_CORE_01", REALM="ims.mnc000.mcc460.3gppnetwork.org";', "PEERNAME primary key stays unchanged", ["MML", "MOD", "DMPEER"]),
    ("D1", "MML Syntax & Cloze", "SYNTAX", "Huawei MML: Modify Diameter Link Set work mode to Active/Standby", 'MOD DMLKS: LKSNAME="LKS_DRA_01", WORKMODE="ACTIVE_STANDBY";', "Switches from LOADSHARE", ["MML", "MOD", "DMLKS"]),
    ("D1", "MML Syntax & Cloze", "SYNTAX", "Huawei MML: Modify 5G subscriber UE-AMBR on CloudUDM", 'MOD 5GSUB: SUPI="imsi-460001234567890", UEAMBRDL=2000000;', "Upgrades UE DL cap to 2 Gbps", ["MML", "MOD", "5GSUB"]),
    ("D1", "MML Syntax & Cloze", "SYNTAX", "Huawei MML: List all configured static IP routes", "LST IPRT:;", "Verify next-hop gateways per VPN", ["MML", "LST", "IPRT"]),
    ("D1", "MML Syntax & Cloze", "SYNTAX", "Huawei MML: List all configured N4 PFCP peers on CloudUNC", "LST N4PEER:;", "Checks static PEERIP/HBTIMER", ["MML", "LST", "N4PEER"]),
    ("D1", "MML Syntax & Cloze", "SYNTAX", "Huawei MML: List all configured SIDF Home Network Private Keys on CloudUDM", "LST HNKEY:;", "Verify KEYID and PROFILE_A/B", ["MML", "LST", "HNKEY"]),
    ("D1", "MML Syntax & Cloze", "SYNTAX", "Huawei MML: List all configured Diameter Peers and Link Sets", "LST DMPEER:; and LST DMLKS:;", "Static Diameter topology audit", ["MML", "LST", "DMPEER"]),
    ("D1", "MML Syntax & Cloze", "SYNTAX", "Huawei MML: List all configured PCC Rules on CloudUPCF", "LST PCCRULE:;", "Verify 5QI, ARP, GBR/MBR", ["MML", "LST", "PCCRULE"]),
    ("D1", "MML Syntax & Cloze", "SYNTAX", "Huawei MML: Test Layer-3 gateway reachability inside a specific VRF/VPN", 'PING: VPNNAME="VPN_N2", DSTIP="10.10.2.1";', "Always specify exact VPNNAME", ["MML", "PING", "VPN"]),
    ("D1", "MML Syntax & Cloze", "SYNTAX", "Huawei MML: Display overall NE system status and board/pod health", "DSP SYS:;", "Checks overall NE health", ["MML", "DSP", "SYS"]),
    ("D1", "MML Syntax & Cloze", "SYNTAX", "Huawei MML: Configure SCP routing rule on CloudSPS for indirect SBI", 'ADD SCPRT: RTNAME="RT_UDM_01", NFTYPE="UDM", NEXTHOP="10.10.100.20", PRIORITY=1;', "Model C/D HTTP/2 routing", ["MML", "SCPRT", "SPS"]),
    ("D1", "MML Syntax & Cloze", "SYNTAX", "Huawei MML: Configure SEPP inter-PLMN N32 roaming peer on CloudSPS", 'ADD SEPPPEER: PEERNAME="VSEPP_PARTNER", REMOTEPLMN="26201", FQDN="sepp.mnc001.mcc262.3gppnetwork.org", SECMODE="PRINS";', "N32-c TLS + N32-f PRINS", ["MML", "SEPPPEER", "N32"]),
    ("D1", "MML Syntax & Cloze", "TRIGGER_WORD", "Trigger: 'Check whether an N4 or Diameter link is operationally UP right now'", "Use `DSP PFCPNODE` / `DSP DMLNK` (NEVER `LST`, which only reads static DB config!).", "Operational live check = DSP", ["MML", "DSP", "trigger"]),

    # ==================== DECK 2: 3GPP SBA & Interfaces (80 cards) ====================
    ("D1", "3GPP SBA & Interfaces", "PROTOCOL_PORT", "N2 interface (gNodeB <-> AMF) protocol, port, and PPID", "NGAP (TS 38.413) over SCTP port 38412, PPID 60.", "NOT 36412/PPID 18 (that is S1AP)", ["N2", "NGAP", "SCTP"]),
    ("D1", "3GPP SBA & Interfaces", "PROTOCOL_PORT", "N3 interface (gNodeB <-> UPF) protocol and port", "GTPv1-U (TS 29.281) over UDP port 2152 (with PDU Session Container QFI Extension Header).", "1 tunnel per PDU session", ["N3", "GTP-U", "UDP 2152"]),
    ("D1", "3GPP SBA & Interfaces", "PROTOCOL_PORT", "N4 interface (SMF <-> UPF) protocol and port", "PFCP (TS 29.244) over UDP port 8805.", "CUPS CP-UP control protocol", ["N4", "PFCP", "UDP 8805"]),
    ("D1", "3GPP SBA & Interfaces", "PROTOCOL_PORT", "N9 interface (UPF <-> UPF) protocol and port", "GTPv1-U (TS 29.281) over UDP port 2152.", "I-UPF/UL-CL <-> PSA-UPF or V-UPF <-> H-UPF", ["N9", "GTP-U", "UDP 2152"]),
    ("D1", "3GPP SBA & Interfaces", "PROTOCOL_PORT", "N26 interface (AMF <-> 4G MME) protocol and port", "GTPv2-C (TS 29.274) over UDP port 2123.", "4G/5G interworking & EPS FB HO", ["N26", "GTPv2-C", "UDP 2123"]),
    ("D1", "3GPP SBA & Interfaces", "PROTOCOL_PORT", "Diameter interfaces (S6a/Gx/Rx/Gy) transport and port", "Diameter Base Protocol (RFC 6733) over SCTP or TCP port 3868.", "Uses CER/CEA & DWR/DWA", ["Diameter", "3868"]),
    ("D1", "3GPP SBA & Interfaces", "PROTOCOL_PORT", "5GC SBI (Service-Based Interface) protocol stack", "HTTP/2 (RFC 9113) + JSON (+ multipart binary) over TCP + TLS 1.2/1.3 (port 443/8443).", "Defined via OpenAPI 3.0", ["SBI", "HTTP2", "TLS"]),
    ("D1", "3GPP SBA & Interfaces", "PROTOCOL_PORT", "4G S1-MME (eNodeB <-> MME) protocol, port, and PPID (contrast with N2!)", "S1AP (TS 36.413) over SCTP port 36412, PPID 18.", "Legacy 4G LTE control plane", ["S1AP", "36412"]),
    ("D1", "3GPP SBA & Interfaces", "DEFINITION", "N1 interface endpoints and protocol", "UE <-> AMF carrying 5G NAS (5GMM + 5GSM, TS 24.501) transparently over RRC + N2.", "Non-Access Stratum", ["N1", "NAS"]),
    ("D1", "3GPP SBA & Interfaces", "DEFINITION", "N5 interface endpoints and SBI service", "AF (e.g., P-CSCF) <-> PCF using `Npcf_PolicyAuthorization` (TS 29.514).", "5G successor to Diameter Rx", ["N5", "PCF", "AF"]),
    ("D1", "3GPP SBA & Interfaces", "DEFINITION", "N6 interface endpoints and protocol", "UPF (PSA-UPF) <-> external Data Network (Internet, IMS, MEC) using native IPv4/IPv6/Ethernet.", "5G successor to 4G SGi", ["N6", "UPF"]),
    ("D1", "3GPP SBA & Interfaces", "DEFINITION", "N7 interface endpoints and SBI service", "SMF <-> PCF using `Npcf_SMPolicyControl` (TS 29.512).", "5G successor to Diameter Gx", ["N7", "SMF", "PCF"]),
    ("D1", "3GPP SBA & Interfaces", "DEFINITION", "N8 interface endpoints and SBI services", "AMF <-> UDM using `Nudm_SDM` and `Nudm_UECM` (TS 29.503).", "Mobility subscription & serving AMF reg", ["N8", "AMF", "UDM"]),
    ("D1", "3GPP SBA & Interfaces", "DEFINITION", "N10 interface endpoints and SBI services", "SMF <-> UDM using `Nudm_SDM` and `Nudm_UECM` (TS 29.503).", "SM subscription (DNN, 5QI, Session-AMBR)", ["N10", "SMF", "UDM"]),
    ("D1", "3GPP SBA & Interfaces", "DEFINITION", "N11 interface endpoints and SBI services", "AMF <-> SMF using `Nsmf_PDUSession` and `Namf_Communication`.", "PDU Session SM Context setup/update", ["N11", "AMF", "SMF"]),
    ("D1", "3GPP SBA & Interfaces", "DEFINITION", "N12 interface endpoints and SBI service", "AMF <-> AUSF using `Nausf_UEAuthentication` (TS 29.509).", "5G-AKA / EAP-AKA' auth exchange", ["N12", "AMF", "AUSF"]),
    ("D1", "3GPP SBA & Interfaces", "DEFINITION", "N13 interface endpoints and SBI service", "AUSF <-> UDM using `Nudm_UEAuthentication` (TS 29.503).", "SUCI -> SUPI & 5G HE AV retrieval", ["N13", "AUSF", "UDM"]),
    ("D1", "3GPP SBA & Interfaces", "DEFINITION", "N14 interface endpoints and SBI service", "AMF <-> AMF using `Namf_Communication` (TS 29.518).", "Inter-AMF mobility & N2 HO context transfer", ["N14", "AMF"]),
    ("D1", "3GPP SBA & Interfaces", "DEFINITION", "N15 interface endpoints and SBI services", "AMF <-> PCF using `Npcf_AMPolicyControl` & `Npcf_UEPolicyControl` (URSP).", "Service Area Restrictions & URSP", ["N15", "AMF", "PCF"]),
    ("D1", "3GPP SBA & Interfaces", "DEFINITION", "N16 interface endpoints and role", "V-SMF <-> H-SMF (`Nsmf_PDUSession`) in Home-Routed (HR) 5G SA roaming.", "Traverses vSEPP/hSEPP N32", ["N16", "SMF", "roaming"]),
    ("D1", "3GPP SBA & Interfaces", "DEFINITION", "N22 interface endpoints and SBI service", "AMF <-> NSSF using `Nnssf_NSSelection` (TS 29.531).", "Network slice & Candidate AMF Set selection", ["N22", "AMF", "NSSF"]),
    ("D1", "3GPP SBA & Interfaces", "DEFINITION", "N32-c vs N32-f interface roles between vSEPP and hSEPP", "N32-c = mutual TLS control handshake negotiating security capabilities; N32-f = PRINS (JOSE JWE/JWS) or TLS forwarding of inter-PLMN SBI messages.", "TS 29.573 roaming security", ["N32", "SEPP", "PRINS"]),
    ("D1", "3GPP SBA & Interfaces", "DEFINITION", "N35, N36, and N37 interface endpoints", "N35 = UDM <-> UDR; N36 = PCF <-> UDR; N37 = NEF <-> UDR (all via `Nudr_DataRepository`).", "Stateless NF <-> Persistent UDR", ["N35", "N36", "N37", "UDR"]),
    ("D1", "3GPP SBA & Interfaces", "DEFINITION", "N40 interface endpoints and SBI service", "SMF <-> CHF using `Nchf_ConvergedCharging` (TS 32.290).", "Unified 5G online/offline charging", ["N40", "CHF", "SMF"]),
    ("D1", "3GPP SBA & Interfaces", "DEFINITION", "Nnrf_NFManagement: HTTP method & URI for NFRegister", "`PUT /nnrf-nfm/v1/nf-instances/{nfInstanceId}` (idempotent client-UUID registration).", "PUT, never POST!", ["NRF", "NFRegister", "PUT"]),
    ("D1", "3GPP SBA & Interfaces", "DEFINITION", "Nnrf_NFManagement: HTTP method for NF Heartbeat / NFUpdate", "`PATCH /nnrf-nfm/v1/nf-instances/{nfInstanceId}` using JSON Patch (RFC 6902).", "Keeps NF REGISTERED", ["NRF", "PATCH", "heartbeat"]),
    ("D1", "3GPP SBA & Interfaces", "DEFINITION", "Nnrf_NFManagement: HTTP method for NFDeregister", "`DELETE /nnrf-nfm/v1/nf-instances/{nfInstanceId}`.", "Graceful maintenance removal", ["NRF", "DELETE"]),
    ("D1", "3GPP SBA & Interfaces", "DEFINITION", "Nnrf_NFDiscovery: HTTP method & two mandatory query parameters", "`GET /nnrf-disc/v1/nf-instances` with mandatory `target-nf-type` and `requester-nf-type`.", "TS 29.510 Table 6.2.3.2.3.1-1", ["NRF", "NFDiscovery", "GET"]),
    ("D1", "3GPP SBA & Interfaces", "DEFINITION", "Nnrf_AccessToken: HTTP method, URI, and OAuth 2.0 grant type", "`POST /oauth2/token` with `grant_type=client_credentials` returning a signed JWT (JWS).", "TS 33.501 §13.4.1", ["NRF", "OAuth2", "JWT"]),
    ("D1", "3GPP SBA & Interfaces", "DEFINITION", "SBA Communication Model A", "Direct communication WITHOUT NRF discovery (static local Producer config on Consumer).", "Direct, no NRF", ["SBA", "Model A"]),
    ("D1", "3GPP SBA & Interfaces", "DEFINITION", "SBA Communication Model B", "Direct communication WITH NRF discovery (Consumer queries NRF, connects directly to Producer).", "Direct + NRF", ["SBA", "Model B"]),
    ("D1", "3GPP SBA & Interfaces", "DEFINITION", "SBA Communication Model C", "Indirect communication via SCP WITHOUT Delegated Discovery (Consumer queries NRF, routes via SCP).", "SCP courier only", ["SBA", "Model C", "SCP"]),
    ("D1", "3GPP SBA & Interfaces", "DEFINITION", "SBA Communication Model D", "Indirect communication via SCP WITH Delegated Discovery (SCP queries NRF via `3gpp-Sbi-Discovery-*` headers, selects Producer, and handles failover).", "Full service mesh via CloudSPS", ["SBA", "Model D", "SCP"]),
    ("D1", "3GPP SBA & Interfaces", "DEFINITION", "Role of BSF (`Nbsf_Management`, TS 29.521)", "Stores `(UE IP, DNN, S-NSSAI, SUPI) -> PCF Instance` binding so AF/P-CSCF finds the exact PCF serving a PDU session in multi-PCF deployments.", "Hosted on Huawei CloudSPS", ["BSF", "PCF", "SPS"]),
    ("D1", "3GPP SBA & Interfaces", "DEFINITION", "Role of UDSF (Unstructured Data Storage Function)", "Stores dynamic transient UE/Session state decoupled from stateless AMF/SMF front-end pods so AMF Set members can take over seamlessly on pod crash.", "Stateless compute/state split", ["UDSF", "AMF Set"]),
    ("D1", "3GPP SBA & Interfaces", "DEFINITION", "Role of UDR (Unified Data Repository)", "Stores structured persistent subscription data (for UDM/N35), policy data (for PCF/N36), and exposure data (for NEF/N37).", "Structured persistent DB", ["UDR", "UDM", "PCF"]),
    ("D1", "3GPP SBA & Interfaces", "DEFINITION", "Role of NEF (Network Exposure Function)", "Securely exposes 5GC capabilities/events (QoS, location, MEC AF traffic influence) to external 3rd-party Application Functions via REST APIs.", "Northbound API gateway", ["NEF", "AF"]),
    ("D1", "3GPP SBA & Interfaces", "DEFINITION", "Role of NWDAF (Network Data Analytics Function)", "Collects telemetry/events from 5GC NFs and OAM to deliver AI/ML load predictions, slice SLA analytics, and anomaly detection.", "TS 23.288 analytics NF", ["NWDAF", "analytics"]),
    ("D1", "3GPP SBA & Interfaces", "DEFINITION", "Role of SIDF inside CloudUDM", "Subscription Identifier De-concealing Function: holds Home Network Private Keys (`ADD HNKEY`) and decrypts SUCI -> SUPI.", "NOT on AUSF!", ["SIDF", "SUCI", "UDM"]),
    ("D1", "3GPP SBA & Interfaces", "DEFINITION", "Role of ARPF inside CloudUDM", "Authentication Credential Repository and Processing Function: stores long-term K/OPc/SQN (`ADD KI`) and computes 5G HE AV.", "Home authentication engine", ["ARPF", "5G-AKA", "UDM"]),
    ("D1", "3GPP SBA & Interfaces", "DEFINITION", "Role of AUSF (Authentication Server Function)", "Derives `HXRES*` and `K_SEAF` from UDM's 5G HE AV, verifies UE `RES* == XRES*` during 5G-AKA confirmation, and returns `SUPI + K_SEAF` to AMF.", "Home auth verification anchor", ["AUSF", "5G-AKA"]),
    ("D1", "3GPP SBA & Interfaces", "DEFINITION", "Huawei CloudUNC integrated 3GPP NFs", "AMF, SMF, NRF, NSSF (+ legacy MME, SGSN, SGW-C, PGW-C).", "Converged Control Plane NE", ["UNC", "Huawei"]),
    ("D1", "3GPP SBA & Interfaces", "DEFINITION", "Huawei CloudUDG integrated 3GPP NFs", "UPF (I-UPF, PSA-UPF, UL CL / BP) + legacy SGW-U, PGW-U.", "Converged User Plane NE", ["UDG", "Huawei"]),
    ("D1", "3GPP SBA & Interfaces", "DEFINITION", "Huawei CloudUDM integrated 3GPP NFs", "UDM, AUSF, UDR, ARPF, SIDF + legacy HSS, HLR, AuC, EIR.", "Converged Subscriber Data NE", ["UDM", "Huawei"]),
    ("D1", "3GPP SBA & Interfaces", "DEFINITION", "Huawei CloudUPCF integrated 3GPP NFs", "PCF (AM/SM/UE Policy) + legacy 4G PCRF.", "Converged Policy Control NE", ["UPCF", "Huawei"]),
    ("D1", "3GPP SBA & Interfaces", "DEFINITION", "Huawei CloudSPS integrated 3GPP NFs", "SCP, SEPP, BSF + legacy 4G DRA / STP.", "Converged Signaling Proxy NE", ["SPS", "Huawei"]),
    ("D1", "3GPP SBA & Interfaces", "DEFINITION", "PFCP Rule: PDR (Packet Detection Rule)", "Matches UL (`ACCESS`) or DL (`CORE`) packets via PDI (F-TEID, UE IP, QFI, SDF filter) and links to FAR/QER/URR/BAR.", "P = Pick/Detect", ["PFCP", "PDR"]),
    ("D1", "3GPP SBA & Interfaces", "DEFINITION", "PFCP Rule: FAR (Forwarding Action Rule)", "Defines packet disposition (`FORW`, `DROP`, `BUFF`, `NOCP`, `DUPL`) and GTP-U Outer Header Creation/Removal.", "F = Forward/Buffer", ["PFCP", "FAR"]),
    ("D1", "3GPP SBA & Interfaces", "DEFINITION", "PFCP Rule: QER (QoS Enforcement Rule)", "Enforces Gate Status (`OPEN`/`CLOSED`), UL/DL MBR/GBR policing, QFI marking, and RQI bit for Reflective QoS.", "Q = QoS/QFI", ["PFCP", "QER"]),
    ("D1", "3GPP SBA & Interfaces", "DEFINITION", "PFCP Rule: URR (Usage Reporting Rule)", "Measures traffic volume/duration/events on UPF and triggers PFCP Session Report to SMF for N40/CHF charging.", "U = Usage report", ["PFCP", "URR"]),
    ("D1", "3GPP SBA & Interfaces", "DEFINITION", "PFCP Rule: BAR (Buffering Action Rule)", "Controls downlink packet buffering duration/count on UPF while UE is `CM-IDLE` pending paging.", "B = Buffer idle DL", ["PFCP", "BAR"]),
    ("D1", "3GPP SBA & Interfaces", "DEFINITION", "PFCP Rule: MAR (Multi-Access Rule)", "Used in 3GPP R16+ ATSSS multi-access PDU sessions to steer/switch/split flows across 3GPP and Non-3GPP accesses.", "M = Multi-Access ATSSS", ["PFCP", "MAR"]),
    ("D1", "3GPP SBA & Interfaces", "DEFINITION", "Diameter Application ID 16777251", "3GPP S6a / S6d (MME/SGSN <-> HSS).", "51 = S6a", ["Diameter", "S6a"]),
    ("D1", "3GPP SBA & Interfaces", "DEFINITION", "Diameter Application ID 16777238", "3GPP Gx (PGW-C <-> PCRF).", "8 = Gx", ["Diameter", "Gx"]),
    ("D1", "3GPP SBA & Interfaces", "DEFINITION", "Diameter Application ID 16777236", "3GPP Rx (P-CSCF/AF <-> PCRF/UPCF).", "6 = Rx", ["Diameter", "Rx"]),
    ("D1", "3GPP SBA & Interfaces", "DEFINITION", "Diameter Application ID 16777216", "3GPP Cx / Dx (I/S-CSCF <-> HSS in IMS).", "16 = Cx/Dx", ["Diameter", "Cx"]),
    ("D1", "3GPP SBA & Interfaces", "CLOZE", "HTTP/2 improves SBI efficiency over HTTP/1.1 using binary framing, {{c1::HPACK}} header compression, and stream {{c2::multiplexing}} over a single TCP/TLS connection.", "RFC 9113 + TS 29.500", "No head-of-line blocking", ["HTTP2", "HPACK"]),
    ("D1", "3GPP SBA & Interfaces", "CLOZE", "When an NF stops sending `PATCH` heartbeats to NRF before `heartBeatTimer` expires, NRF changes its `nfStatus` to `{{c1::SUSPENDED}}`.", "Excluded from NFDiscovery", "TS 29.510 §5.2.2.3.2", ["NRF", "SUSPENDED"]),
    ("D1", "3GPP SBA & Interfaces", "CLOZE", "In 3GPP TS 29.500, SBI error bodies use MIME type `application/problem+json` (RFC 7807) carrying a `{{c1::ProblemDetails}}` JSON object.", "Standardized `cause` field", "RFC 7807 / TS 29.571", ["SBI", "ProblemDetails"]),
    ("D1", "3GPP SBA & Interfaces", "CLOZE", "In Home-Routed (HR) roaming, V-SMF connects to H-SMF over {{c1::N16}} and V-UPF tunnels user traffic to H-UPF over {{c2::N9}}.", "Traffic breaks out at HPLMN N6", "Contrast with LBO", ["roaming", "N16", "N9"]),
    ("D1", "3GPP SBA & Interfaces", "CLOZE", "In Local Breakout (LBO) roaming, user traffic exits directly to external DN at the visited {{c1::V-UPF N6}} without N9/N16 to HPLMN.", "Lower latency roaming", "TS 23.501 §4.2.4", ["roaming", "LBO"]),
    ("D1", "3GPP SBA & Interfaces", "CLOZE", "During NG Setup on N2, AMF sends `{{c1::Relative AMF Capacity}}` (0–255) so gNodeB can weight-balance UE registrations across an AMF Set.", "NNSF load balancing weight", "TS 38.413 §9.2.6.2", ["NGAP", "AMF", "NNSF"]),
    ("D1", "3GPP SBA & Interfaces", "CLOZE", "PFCP `{{c1::Association Setup}}` MUST complete before any `PFCP Session Establishment Request` can succeed; otherwise UPF returns Cause `{{c2::77}}`.", "Node-level before session-level", "TS 29.244 §6.2.6", ["PFCP", "Cause 77"]),
    ("D1", "3GPP SBA & Interfaces", "CLOZE", "PFCP `{{c1::Recovery Time Stamp}}` enables SMF and UPF to detect peer restarts and clean up orphaned sessions.", "NTP boot seconds IE", "TS 29.244 §8.2.18", ["PFCP", "Recovery"]),
    ("D1", "3GPP SBA & Interfaces", "CLOZE", "For IPv6 SLAAC PDU Sessions, SMF sends the 64-bit IID in NAS Accept and then delivers the `/64` prefix via user-plane {{c1::ICMPv6 Router Advertisement (RA)}}.", "TS 23.501 §5.8.2.2.1", "Check ICMPv6 PDR if IPv6 fails", ["IPv6", "SLAAC", "RA"]),
    ("D1", "3GPP SBA & Interfaces", "CLOZE", "URSP rules are pushed from PCF to AMF over {{c1::N15}} (`Npcf_UEPolicyControl`) and delivered transparently to UE over {{c2::N1 NAS}}.", "App-to-Slice/DNN steering", "TS 23.503 §6.6.2", ["URSP", "N15", "PCF"]),
    ("D1", "3GPP SBA & Interfaces", "CLOZE", "AMF invokes `{{c1::Nudm_UECM_Registration}}` to register itself as serving AMF in UDM and `{{c2::Nudm_SDM_Get}}` to fetch subscription data.", "UECM = Context; SDM = Data", "TS 29.503", ["UDM", "UECM", "SDM"]),
    ("D1", "3GPP SBA & Interfaces", "CLOZE", "To signal SBI overload and throttle incoming consumer traffic, a Producer NF includes the HTTP/2 header `{{c1::3gpp-Sbi-Oci}}`.", "Overload Control Info (TS 29.500)", "LCI = normal load; OCI = overload", ["SBI", "OCI", "overload"]),
    ("D1", "3GPP SBA & Interfaces", "CLOZE", "In 5G SA, `{{c1::3gpp-Sbi-Lci}}` carries Load Control Information for proportional traffic steering across healthy Producers.", "TS 29.500 §6.3", "Normal load balancing", ["SBI", "LCI"]),
    ("D1", "3GPP SBA & Interfaces", "CLOZE", "SCTP multi-homing uses `{{c1::HEARTBEAT}}` chunks to monitor secondary IP paths and fail over seamlessly without resetting NGAP.", "RFC 9260", "Zero dropped UE contexts", ["SCTP", "multihoming"]),
    ("D1", "3GPP SBA & Interfaces", "DEFINITION", "Four-way SCTP association establishment handshake", "`INIT` -> `INIT-ACK` -> `COOKIE-ECHO` -> `COOKIE-ACK`.", "Prevents SYN-flood spoofing", ["SCTP", "handshake"]),
    ("D1", "3GPP SBA & Interfaces", "DEFINITION", "Diameter peer opening & keep-alive message pairs (RFC 6733)", "`CER/CEA` (Capabilities-Exchange) opens the peer; `DWR/DWA` (Device-Watchdog, default 30s) checks liveness; `DPR/DPA` disconnects gracefully.", "RFC 6733 §5", ["Diameter", "CER", "DWR"]),
    ("D1", "3GPP SBA & Interfaces", "DEFINITION", "5G PDU Session Types standardized in 3GPP TS 23.501", "`IPv4`, `IPv6`, `IPv4v6`, `Ethernet` (L2 frames/TSN), and `Unstructured` (opaque CIoT).", "Ethernet is brand new in 5G!", ["PDU Session Type", "Ethernet"]),
    ("D1", "3GPP SBA & Interfaces", "DEFINITION", "N3IWF (Non-3GPP InterWorking Function)", "Connects untrusted Wi-Fi / Non-3GPP access devices to 5GC AMF (N2) and UPF (N3) via IPSec IKEv2 tunnels.", "5G successor to 4G ePDG", ["N3IWF", "Wi-Fi"]),
    ("D1", "3GPP SBA & Interfaces", "DEFINITION", "EIR / 5G-EIR (`N5g-eir_EquipmentIdentityCheck`)", "Checks UE PEI (IMEI/IMEISV) against White/Grey/Black lists over N17 during Registration.", "Blocks stolen devices", ["5G-EIR", "N17", "PEI"]),
    ("D1", "3GPP SBA & Interfaces", "DEFINITION", "SMSF (SMS Function) over N20 / N21", "Handles SMS over NAS in 5G SA (N20 AMF <-> SMSF; N21 SMSF <-> UDM).", "5G native SMS over NAS", ["SMSF", "N20", "N21"]),
    ("D1", "3GPP SBA & Interfaces", "DEFINITION", "LMF (Location Management Function) over NLs", "Computes UE geographic position (for emergency E911/commercial LCS) interfacing with AMF over NLs.", "5G positioning engine", ["LMF", "NLs"]),
    ("D1", "3GPP SBA & Interfaces", "TRIGGER_WORD", "Trigger: 'Multi-PCF network where P-CSCF needs to find which PCF holds the UE's IMS session'", "BSF (`Nbsf_Management` on CloudSPS).", "PCF session binding registry", ["BSF", "VoNR", "trigger"]),
    ("D1", "3GPP SBA & Interfaces", "TRIGGER_WORD", "Trigger: 'Inter-PLMN 5G SA roaming message security allowing authorized IPX edits'", "SEPP over N32-f using PRINS (JOSE JWE/JWS).", "TS 29.573", ["SEPP", "PRINS", "trigger"]),
    ("D1", "3GPP SBA & Interfaces", "TRIGGER_WORD", "Trigger: 'AMF cannot serve all requested slices and needs a Candidate AMF Set'", "Invoke NSSF over N22 (`Nnssf_NSSelection`).", "TS 29.531", ["NSSF", "N22", "trigger"]),
]


_RAW_FLASHCARDS.extend([
    # ==================== DECK 3: 5QI & QoS Parameters (70 cards) ====================
    ("D4", "5QI & QoS Parameters", "DEFINITION", "5QI = 1: Resource Type, Default Priority, PDB, PER, Service", "GBR | Priority 20 | PDB 100 ms | PER 10^-2 | Conversational Voice (VoNR / VoLTE).", "Dedicated per-call voice flow", ["5QI", "VoNR", "GBR"]),
    ("D4", "5QI & QoS Parameters", "DEFINITION", "5QI = 2: Resource Type, Default Priority, PDB, PER, Service", "GBR | Priority 40 | PDB 150 ms | PER 10^-3 | Conversational Video (Live Streaming / ViNR).", "Dedicated video call flow", ["5QI", "ViNR", "GBR"]),
    ("D4", "5QI & QoS Parameters", "DEFINITION", "5QI = 3: Resource Type, Default Priority, PDB, PER, Service", "GBR | Priority 30 | PDB 50 ms | PER 10^-3 | Real-Time Gaming, V2X messages, Electricity dist.", "50 ms low-latency GBR", ["5QI", "gaming", "GBR"]),
    ("D4", "5QI & QoS Parameters", "DEFINITION", "5QI = 4: Resource Type, Default Priority, PDB, PER, Service", "GBR | Priority 50 | PDB 300 ms | PER 10^-6 | Non-Conversational Video (Buffered Streaming).", "High-reliability buffered GBR", ["5QI", "video", "GBR"]),
    ("D4", "5QI & QoS Parameters", "DEFINITION", "5QI = 5: Resource Type, Default Priority, PDB, PER, Service", "Non-GBR | Priority 10 | PDB 100 ms | PER 10^-6 | IMS Signalling (SIP).", "Non-GBR despite Priority 10!", ["5QI", "IMS", "Non-GBR"]),
    ("D4", "5QI & QoS Parameters", "DEFINITION", "5QI = 6: Resource Type, Default Priority, PDB, PER, Service", "Non-GBR | Priority 60 | PDB 300 ms | PER 10^-6 | Buffered video & TCP apps (WWW, email, chat, FTP).", "Reliable TCP Non-GBR", ["5QI", "Non-GBR"]),
    ("D4", "5QI & QoS Parameters", "DEFINITION", "5QI = 7: Resource Type, Default Priority, PDB, PER, Service", "Non-GBR | Priority 70 | PDB 100 ms | PER 10^-3 | Voice, Live Video, Interactive Gaming (Non-GBR).", "Lower PDB than 5QI 6/8/9", ["5QI", "Non-GBR"]),
    ("D4", "5QI & QoS Parameters", "DEFINITION", "5QI = 8: Resource Type, Default Priority, PDB, PER, Service", "Non-GBR | Priority 80 | PDB 300 ms | PER 10^-6 | Premium eMBB TCP-based internet traffic.", "Higher priority than 5QI=9", ["5QI", "Non-GBR"]),
    ("D4", "5QI & QoS Parameters", "DEFINITION", "5QI = 9: Resource Type, Default Priority, PDB, PER, Service", "Non-GBR | Priority 90 | PDB 300 ms | PER 10^-6 | Default Best-Effort eMBB Internet (`internet` DNN).", "Standard default internet", ["5QI", "default", "Non-GBR"]),
    ("D4", "5QI & QoS Parameters", "DEFINITION", "5QI = 65: Resource Type, Default Priority, PDB, PER, Service", "GBR | Priority 7 | PDB 75 ms | PER 10^-2 | Mission Critical User Plane Push To Talk (MCPTT).", "Public safety voice", ["5QI", "MCPTT", "GBR"]),
    ("D4", "5QI & QoS Parameters", "DEFINITION", "5QI = 66: Resource Type, Default Priority, PDB, PER, Service", "GBR | Priority 20 | PDB 100 ms | PER 10^-2 | Non-Mission-Critical Push To Talk voice.", "Commercial PTT", ["5QI", "PTT", "GBR"]),
    ("D4", "5QI & QoS Parameters", "DEFINITION", "5QI = 67: Resource Type, Default Priority, PDB, PER, Service", "GBR | Priority 15 | PDB 100 ms | PER 10^-3 | Mission Critical Video user plane.", "Public safety video", ["5QI", "MCVideo", "GBR"]),
    ("D4", "5QI & QoS Parameters", "DEFINITION", "5QI = 69: Resource Type, Default Priority, PDB, PER, Service", "Non-GBR | Priority 5 | PDB 60 ms | PER 10^-6 | Mission Critical delay-sensitive signalling (MCPTT).", "Highest standard priority (5)", ["5QI", "MCPTT", "Non-GBR"]),
    ("D4", "5QI & QoS Parameters", "DEFINITION", "5QI = 70: Resource Type, Default Priority, PDB, PER, Service", "Non-GBR | Priority 55 | PDB 200 ms | PER 10^-6 | Mission Critical Data.", "Public safety data", ["5QI", "MCData", "Non-GBR"]),
    ("D4", "5QI & QoS Parameters", "DEFINITION", "5QI = 79: Resource Type, Default Priority, PDB, PER, Service", "Non-GBR | Priority 65 | PDB 50 ms | PER 10^-2 | V2X messages (Non-GBR).", "Automotive V2X", ["5QI", "V2X", "Non-GBR"]),
    ("D4", "5QI & QoS Parameters", "DEFINITION", "5QI = 80: Resource Type, Default Priority, PDB, PER, Service", "Non-GBR | Priority 68 | PDB 10 ms | PER 10^-6 | Low Latency eMBB / Augmented Reality (AR).", "10 ms Non-GBR AR/XR", ["5QI", "AR", "Non-GBR"]),
    ("D4", "5QI & QoS Parameters", "DEFINITION", "5QI = 82: Resource Type, Default Priority, PDB, PER, MDBV, Service", "Delay-Critical GBR | Priority 19 | PDB 10 ms | PER 10^-4 | MDBV 255 bytes | Discrete Automation (small packets).", "New 5G URLLC 5QI", ["5QI", "Delay-Critical GBR", "URLLC"]),
    ("D4", "5QI & QoS Parameters", "DEFINITION", "5QI = 83: Resource Type, Default Priority, PDB, PER, MDBV, Service", "Delay-Critical GBR | Priority 22 | PDB 10 ms | PER 10^-4 | MDBV 1354 bytes | Discrete Automation (large packets).", "1354B MDBV URLLC", ["5QI", "Delay-Critical GBR", "URLLC"]),
    ("D4", "5QI & QoS Parameters", "DEFINITION", "5QI = 84: Resource Type, Default Priority, PDB, PER, MDBV, Service", "Delay-Critical GBR | Priority 24 | PDB 30 ms | PER 10^-5 | MDBV 1354 bytes | Intelligent Transport Systems (ITS).", "Autonomous ITS", ["5QI", "Delay-Critical GBR", "ITS"]),
    ("D4", "5QI & QoS Parameters", "DEFINITION", "5QI = 85: Resource Type, Default Priority, PDB, PER, MDBV, Service", "Delay-Critical GBR | Priority 21 | PDB 5 ms | PER 10^-5 | MDBV 255 bytes | Electricity Distribution — High Voltage.", "Ultra-low 5 ms PDB!", ["5QI", "Delay-Critical GBR", "SmartGrid"]),
    ("D4", "5QI & QoS Parameters", "DEFINITION", "5QI = 86: Resource Type, Default Priority, PDB, PER, MDBV, Service", "Delay-Critical GBR | Priority 18 | PDB 5 ms | PER 10^-4 | MDBV 1354 bytes | V2X Remote Driving / Platooning (R16).", "5 ms V2X Delay-Critical", ["5QI", "Delay-Critical GBR", "V2X"]),
    ("D4", "5QI & QoS Parameters", "DEFINITION", "Three 5QI Resource Types in 3GPP TS 23.501 §5.7.2.1", "1) GBR, 2) Non-GBR, and 3) Delay-Critical GBR (brand new in 5G!).", "4G LTE only had GBR & Non-GBR", ["5QI", "Resource Type"]),
    ("D4", "5QI & QoS Parameters", "DEFINITION", "QFI (QoS Flow Identifier) bit width and scope", "6-bit integer (0–63), unique within a single PDU Session, carried in N3 GTP-U Extension Header (`PDU Session Container`) and NR SDAP header.", "Finest QoS granularity in 5GS", ["QFI", "GTP-U", "SDAP"]),
    ("D4", "5QI & QoS Parameters", "DEFINITION", "SDAP (Service Data Adaptation Protocol)", "New 5G NR radio protocol layer sitting above PDCP that maps 5GC QoS Flows (QFIs) to NR Data Radio Bearers (DRBs) and handles RDI for Reflective QoS.", "Does NOT exist in 4G LTE!", ["SDAP", "QFI", "DRB"]),
    ("D4", "5QI & QoS Parameters", "DEFINITION", "ARP (Allocation and Retention Priority) 3 sub-parameters", "1) Priority Level (1–15, where 1 is highest), 2) Pre-emption Capability (PCI: may/shall not), 3) Pre-emption Vulnerability (PVI: pre-emptable/not).", "Controls admission & preemption, NOT packet scheduling!", ["ARP", "PCI", "PVI"]),
    ("D4", "5QI & QoS Parameters", "DEFINITION", "GFBR vs MFBR (GBR QoS Flows only)", "GFBR = Guaranteed Flow Bit Rate (minimum assured rate); MFBR = Maximum Flow Bit Rate (ceiling rate; excess packets dropped/shaped).", "Separate UL and DL values", ["GFBR", "MFBR", "GBR"]),
    ("D4", "5QI & QoS Parameters", "DEFINITION", "Session-AMBR scope and enforcement points", "Aggregate Maximum Bit Rate across all Non-GBR QoS Flows within a SINGLE PDU Session; enforced by **UPF** (DL & UL) and UE (UL).", "Per-PDU-Session Non-GBR cap", ["Session-AMBR", "UPF"]),
    ("D4", "5QI & QoS Parameters", "DEFINITION", "UE-AMBR scope and enforcement point", "Aggregate Maximum Bit Rate across all Non-GBR QoS Flows of ALL PDU Sessions of a UE; enforced exclusively by **NG-RAN (gNodeB)**.", "Per-UE Non-GBR cap at gNB!", ["UE-AMBR", "gNodeB"]),
    ("D4", "5QI & QoS Parameters", "DEFINITION", "MDBV (Maximum Data Burst Volume)", "Unique to Delay-Critical GBR 5QIs (82–86): the largest burst of data (in bytes) the 5G-AN must serve within the Packet Delay Budget (PDB).", "Critical for URLLC factories", ["MDBV", "Delay-Critical GBR"]),
    ("D4", "5QI & QoS Parameters", "DEFINITION", "Default Averaging Window (TS 23.501 §5.7.3.6)", "Duration (default **2000 ms**) over which GFBR and MFBR are calculated for GBR and Delay-Critical GBR QoS Flows.", "2000 ms default", ["Averaging Window", "GBR"]),
    ("D4", "5QI & QoS Parameters", "DEFINITION", "PDB (Packet Delay Budget) composition in 5GS", "Total allowable one-way delay between UE and UPF N6 termination = AN PDB (UE<->gNB) + CN PDB (gNB<->UPF, typically 1–5 ms).", "Includes CN + AN delay", ["PDB", "QoS"]),
    ("D4", "5QI & QoS Parameters", "DEFINITION", "PER (Packet Error Rate) definition in 5GS", "Upper bound for the rate of non-congestion-related lost SDUs between sender and receiver (e.g., 10^-2 for voice, 10^-6 for TCP/IMS signaling).", "Lower exponent = stricter reliability", ["PER", "QoS"]),
    ("D4", "5QI & QoS Parameters", "DEFINITION", "Notification Control parameter on GBR QoS Flows", "Instructs NG-RAN to notify SMF (and PCF/AF) whenever GFBR can no longer be fulfilled (or is fulfilled again) due to radio congestion.", "Enables codec adaptation", ["Notification Control", "GBR"]),
    ("D4", "5QI & QoS Parameters", "DEFINITION", "Reflective QoS Attribute (RQA) & RQI / RDI / RQ Timer", "Non-GBR optimization: UPF marks `RQI=1` on DL GTP-U -> gNB marks `RDI=1` on DL SDAP -> UE auto-creates matching UL QoS rule expiring after `RQ Timer`.", "Zero NAS signaling for UL QoS", ["Reflective QoS", "RQI", "RDI"]),
    ("D4", "5QI & QoS Parameters", "DEFINITION", "5G Default QoS Rule (DQR)", "Every PDU Session MUST have exactly ONE Default QoS Rule (Non-GBR, match-all packet filter, lowest precedence) so unmatched packets have a valid QFI.", "Mandatory per PDU session", ["DQR", "QoS Rule"]),
    ("D4", "5QI & QoS Parameters", "DEFINITION", "5G QoS Rule Precedence direction", "Lower integer value = evaluated FIRST (higher priority). Default QoS Rule always carries the highest integer (lowest precedence, e.g., 255).", "Same as PCC Rule precedence", ["QoS Rule", "precedence"]),
    ("D4", "5QI & QoS Parameters", "DEFINITION", "Standardized vs Dynamically Assigned vs Pre-configured 5QIs", "Standardized = 1-to-1 TS 23.501 Table 5.7.4-1 (1–9, 65–86); Pre-configured = operator static table (128–254); Dynamic = SMF signals full QoS Characteristics explicitly over N2.", "Custom 5QIs need gNB alignment", ["5QI", "dynamic"]),
    ("D4", "5QI & QoS Parameters", "DEFINITION", "5QI Priority Level vs ARP Priority Level", "5QI Priority Level (0.5–127) governs **radio/packet scheduling order** among active flows; ARP Priority Level (1–15) governs **admission control and preemption** during congestion.", "Scheduling vs Admission!", ["5QI Priority", "ARP"]),
    ("D4", "5QI & QoS Parameters", "DEFINITION", "Difference between 4G EPS Bearer and 5G QoS Flow on User Plane", "4G creates 1 separate S1-U GTP-U tunnel per EPS Bearer (QCI); 5G multiplexes multiple QoS Flows (QFIs) inside ONE N3 GTP-U tunnel per PDU Session.", "Major 5G efficiency upgrade", ["EPS Bearer", "QoS Flow"]),
    ("D4", "5QI & QoS Parameters", "DEFINITION", "Maximum QoS Flows per PDU Session", "Up to **64** QoS Flows per PDU Session (6-bit QFI = 0..63, typically 1..63 usable).", "6-bit QFI limit", ["QFI", "limits"]),
    ("D4", "5QI & QoS Parameters", "CLOZE", "In 3GPP TS 23.501, `5QI=5` (IMS Signaling) is strictly a `{{c1::Non-GBR}}` flow with Default Priority `{{c2::10}}` and PER `10^-6`.", "Never GBR!", "VoNR default IMS bearer", ["5QI=5", "IMS"]),
    ("D4", "5QI & QoS Parameters", "CLOZE", "The lowest Packet Delay Budget in the standardized 5QI table is `{{c1::5 ms}}`, used by Delay-Critical GBR `5QI={{c2::85}}` (HV Electricity) and `5QI=86`.", "5 ms ultra-low latency", "Delay-Critical GBR", ["5QI=85", "PDB"]),
    ("D4", "5QI & QoS Parameters", "CLOZE", "Reflective QoS (`RQA`/`RQI`/`RDI`) is supported ONLY for `{{c1::Non-GBR}}` QoS Flows.", "Never for GBR or Delay-Critical GBR", "TS 23.501 §5.7.5", ["Reflective QoS", "Non-GBR"]),
    ("D4", "5QI & QoS Parameters", "CLOZE", "`{{c1::UE-AMBR}}` is enforced by the gNodeB across all PDU Sessions of a UE, while `{{c2::Session-AMBR}}` is enforced by the UPF per single PDU Session.", "RAN vs UPF enforcement", "TS 23.501 §5.7.2.6", ["UE-AMBR", "Session-AMBR"]),
    ("D4", "5QI & QoS Parameters", "CLOZE", "In a `PFCP Session Establishment Request`, QFI marking and UL/DL MBR policing are enforced by the `{{c1::QER}}` (QoS Enforcement Rule) on UPF.", "QoS Enforcement Rule", "TS 29.244 §5.2.4", ["QER", "QFI"]),
    ("D4", "5QI & QoS Parameters", "CLOZE", "Multiple 5G QoS Flows inside one PDU Session can be mapped by the gNodeB's `{{c1::SDAP}}` layer onto one or more Data Radio Bearers (`DRBs`).", "N-to-M QFI-to-DRB mapping", "New 5G NR radio layer", ["SDAP", "DRB"]),
    ("D4", "5QI & QoS Parameters", "CLOZE", "Delay-Critical GBR 5QIs (`82`–`86`) introduce two mandatory characteristics beyond standard GBR: `{{c1::MDBV}}` and `{{c2::Averaging Window}}`.", "Maximum Data Burst Volume", "TS 23.501 §5.7.3", ["MDBV", "Delay-Critical GBR"]),
    ("D4", "5QI & QoS Parameters", "CLOZE", "On N3 GTP-U packets, the 6-bit QFI and 1-bit RQI are carried inside the `{{c1::PDU Session Container}}` GTP-U Extension Header (TS 38.415).", "Ext Header Type 0x85", "UPF <-> gNodeB", ["GTP-U", "QFI"]),
    ("D4", "5QI & QoS Parameters", "CLOZE", "When interworking with 4G EPC over N26, standardized 5QIs `1–9` map `{{c1::1-to-1}}` to 4G QCIs `1–9`, whereas Delay-Critical GBR `5QI 82–86` have `{{c2::no direct 4G QCI equivalent}}`.", "4G lacks Delay-Critical GBR", "TS 23.501 §5.17", ["5QI", "QCI", "N26"]),
    ("D4", "5QI & QoS Parameters", "CLOZE", "In 5G QoS, a **lower** 5QI Priority Level integer means `{{c1::higher}}` scheduling priority (e.g., `5QI=69` at Priority `5` beats `5QI=5` at `10`, which beats `5QI=1` at `20`).", "Smaller number = higher priority", "TS 23.501 Table 5.7.4-1", ["5QI", "priority"]),
    ("D4", "5QI & QoS Parameters", "DEFINITION", "Packet Filter Set (SDF Template) in a QoS Rule", "5-tuple IP filter (Source/Dest IP, Source/Dest Port, Protocol ID, DSCP/Flow Label, or Ethernet MAC/VLAN) matching traffic to a QFI.", "Used on UE (UL) and UPF PDR (DL)", ["SDF", "QoS Rule"]),
    ("D4", "5QI & QoS Parameters", "DEFINITION", "DSCP Mapping on N3 Transport Underlay", "CloudUDG UPF maps each QoS Flow's 5QI/ARP to an outer IP DSCP codepoint (e.g., EF=46 for 5QI=1 voice, AF41 for video) so IP backhaul routers prioritize voice/URLLC.", "Core-to-Transport QoS alignment", ["DSCP", "N3", "UDG"]),
    ("D4", "5QI & QoS Parameters", "DEFINITION", "Maximum Packet Loss Rate (UL/DL) on 5QI=1 Voice", "Optional QoS parameter signaled on N2 for VoNR `5QI=1` telling gNodeB the maximum tolerable radio packet loss rate to maintain voice MOS quality.", "TS 23.501 §5.7.2.8", ["MPLR", "VoNR"]),
    ("D4", "5QI & QoS Parameters", "DEFINITION", "Alternative QoS Profile List (3GPP R16)", "Ordered list of fallback GFBR/PDB/PER targets sent by PCF/SMF for GBR/V2X flows so NG-RAN can gracefully adapt instead of dropping the flow during radio fades.", "R16 V2X / XR resilience", ["Alternative QoS", "R16"]),
    ("D4", "5QI & QoS Parameters", "DEFINITION", "Subscribed Default 5QI & ARP location", "Stored per `(S-NSSAI, DNN)` inside CloudUDM `SMDATA` (`ADD SMDATA`), fetched by SMF over N10, and optionally overridden by CloudUPCF over N7.", "UDM default -> PCF override", ["UDM", "PCF", "5QI"]),
    ("D4", "5QI & QoS Parameters", "DEFINITION", "Dedicated QoS Flow Trigger for VoNR (`5QI=1`)", "P-CSCF receives SDP in SIP `183`/`200 OK` -> sends `N5` (`Npcf_PolicyAuthorization`) -> PCF pushes `5QI=1` PCC rule over `N7` -> SMF updates UPF (`N4 QER`) & gNB (`N2 PDU Session Resource Modify`).", "Dynamic media bearer", ["VoNR", "5QI=1", "N5", "N7"]),
    ("D4", "5QI & QoS Parameters", "DEFINITION", "5QI = 71, 72, 73, 74, 76 (Live Uplink Streaming)", "GBR 5QIs added for live uplink/downlink video streaming (PDB 150–500 ms, PER 10^-6 / 10^-4).", "TS 23.501 Table 5.7.4-1", ["5QI", "streaming"]),
    ("D4", "5QI & QoS Parameters", "DEFINITION", "5QI = 75 (V2X GBR Messages)", "GBR | Priority 25 | PDB 50 ms | PER 10^-2 | V2X safety/cooperative driving messages.", "50 ms GBR V2X", ["5QI=75", "V2X"]),
    ("D4", "5QI & QoS Parameters", "DEFINITION", "Dynamic PCC Rule vs Predefined PCC Rule on CloudUPCF", "Dynamic PCC rules are pushed with full SDF/QoS details over N7 from PCF; Predefined PCC rules are locally stored on SMF/UPF and merely activated by rule name from PCF.", "Reduces N7 signaling size", ["PCC Rule", "UPCF"]),
    ("D4", "5QI & QoS Parameters", "DEFINITION", "QoS Flow Binding at SMF", "Process where SMF maps PCC rules sharing the same `(5QI, ARP, QNC, RQA)` characteristics onto a single QFI/QoS Flow to avoid wasting QFIs.", "TS 23.503 §6.1.3.2.4", ["QoS Binding", "SMF"]),
    ("D4", "5QI & QoS Parameters", "TRIGGER_WORD", "Trigger: 'gNodeB returns NGAP Cause: Not supported 5QI value during PDU setup'", "Core assigned a 5QI (e.g., 82–85 or custom 128+) missing from the gNodeB's radio QoS/DRB mapping table.", "Align core & RAN 5QI tables", ["5QI", "NGAP", "trigger"]),
    ("D4", "5QI & QoS Parameters", "TRIGGER_WORD", "Trigger: 'Both TCP and UDP throughput are flat-capped at exactly 50 Mbps with zero packet loss'", "Inspect UDM `SESSAMBRDL`/`UEAMBRDL` (`LST SMDATA`) and UPCF rate-limiting `PCCRULE` / UPF QER.", "Deliberate AMBR/QER policing", ["AMBR", "QER", "trigger"]),
    ("D4", "5QI & QoS Parameters", "TRIGGER_WORD", "Trigger: 'Industrial robotics slice needs 10 ms PDB and guaranteed 255-byte burst delivery'", "Delay-Critical GBR `5QI=82` (PDB 10 ms, PER 10^-4, MDBV 255 bytes).", "TS 23.501 Table 5.7.4-1", ["5QI=82", "URLLC", "trigger"]),
    ("D4", "5QI & QoS Parameters", "TRIGGER_WORD", "Trigger: 'High-voltage smart grid differential protection needs 5 ms PDB'", "Delay-Critical GBR `5QI=85` (PDB 5 ms, PER 10^-5, MDBV 255 bytes).", "Fastest standardized 5QI", ["5QI=85", "SmartGrid", "trigger"]),
    ("D4", "5QI & QoS Parameters", "TRIGGER_WORD", "Trigger: 'Mission-critical public safety Push-To-Talk signaling vs media 5QIs'", "Signaling = `5QI=69` (Non-GBR, Priority 5, PDB 60ms); Voice Media = `5QI=65` (GBR, Priority 7, PDB 75ms).", "Public safety pair", ["5QI=65", "5QI=69", "MCPTT"]),
    ("D4", "5QI & QoS Parameters", "DEFINITION", "PDU Session AMBR vs QoS Flow MFBR interaction", "GBR flows consume up to their MFBR independently of Session-AMBR; ALL Non-GBR flows in the PDU session share and are capped by Session-AMBR.", "GBR excluded from AMBR", ["AMBR", "MFBR"]),
    ("D4", "5QI & QoS Parameters", "DEFINITION", "ARP Pre-emption Capability (PCI) vs Vulnerability (PVI)", "High-priority emergency/IMS flows set `PCI=MAY_PREEMPT, PVI=NOT_PREEMPTABLE`; best-effort `5QI=9` sets `PCI=SHALL_NOT, PVI=PREEMPTABLE` so voice calls can displace background downloads during congestion.", "Emergency & VoNR protection", ["ARP", "PCI", "PVI"]),
    ("D4", "5QI & QoS Parameters", "DEFINITION", "UPF Gate Status inside QER (`OPEN` vs `CLOSED`)", "`OPEN` forwards matching traffic; `CLOSED` drops packets silently (used by PCF/CHF when online quota hits zero or parental/policy block activates).", "Policy enforcement gating", ["QER", "Gate Status"]),
    ("D4", "5QI & QoS Parameters", "DEFINITION", "Core Network Packet Delay Budget (CN PDB)", "Portion of total 5QI PDB consumed between gNodeB N3 and UPF N6 (typically 1–2 ms on local MEC UPF, 5–10 ms on regional UPF); remaining budget goes to AN PDB.", "Why MEC cuts latency", ["CN PDB", "MEC"]),
    ("D4", "5QI & QoS Parameters", "DEFINITION", "Default 5QI for consumer internet vs IMS signaling vs VoNR voice vs ViNR video", "Internet = `5QI=9` (Non-GBR); IMS SIP = `5QI=5` (Non-GBR); VoNR Voice = `5QI=1` (GBR); ViNR Video = `5QI=2` (GBR).", "Big 4 commercial 5QIs", ["5QI", "VoNR", "internet"]),

    # ==================== DECK 4: Signaling & Fault Root-Cause (80 cards) ====================
    ("D2", "Signaling & Fault Root-Cause", "SYMPTOM_CAUSE", "Symptom: UE replies `Authentication Failure` with **5GMM Cause #20 (MAC failure)**", "Root Cause: `Ki`, `OP/OPc`, or algorithm (`MILENAGE`/`TUAK`) in CloudUDM `ADD KI` mismatches the physical USIM. Fix via `MOD KI`.", "NOT SQN drift!", ["Cause #20", "MAC failure", "UDM"]),
    ("D2", "Signaling & Fault Root-Cause", "SYMPTOM_CAUSE", "Symptom: UE replies `Authentication Failure` with **5GMM Cause #21 (Synch failure)** carrying `AUTS`", "Root Cause: USIM `SQN` is ahead of UDM ARPF `SQN`. AMF forwards `RAND+AUTS` to AUSF->UDM for automatic SQN resynchronization.", "Self-healing via AUTS", ["Cause #21", "Synch failure", "SQN"]),
    ("D2", "Signaling & Fault Root-Cause", "SYMPTOM_CAUSE", "Symptom: UE receives `Registration Reject` with **5GMM Cause #3 (Illegal UE)**", "Root Cause: Unknown/invalid SUPI, authentication rejection by home network, or PEI blacklisted in 5G-EIR.", "Check UDM & EIR", ["Cause #3", "Illegal UE"]),
    ("D2", "Signaling & Fault Root-Cause", "SYMPTOM_CAUSE", "Symptom: UE receives `Registration Reject` with **5GMM Cause #7 (5GS services not allowed)**", "Root Cause: Subscriber provisioned only for 4G EPS (no 5G SA subscription `ADD 5GSUB` in UDM) or barred from 5G NR access.", "Provision 5G SA on UDM", ["Cause #7", "UDM"]),
    ("D2", "Signaling & Fault Root-Cause", "SYMPTOM_CAUSE", "Symptom: UE receives `Registration Reject` with **5GMM Cause #11 (PLMN not allowed)**", "Root Cause: Roaming agreement/PLMN barred in UDM subscription or PLMN absent from AMF allowed roaming table.", "Check PLMN config", ["Cause #11", "PLMN"]),
    ("D2", "Signaling & Fault Root-Cause", "SYMPTOM_CAUSE", "Symptom: UE receives `Registration Reject` with **5GMM Cause #12 (Tracking area not allowed)**", "Root Cause: gNodeB's 24-bit TAC missing from AMF (`ADD TAI`) or barred by UDM/PCF Service Area Restrictions.", "Run `LST TAI` / `ADD TAI`", ["Cause #12", "TAC", "TAI"]),
    ("D2", "Signaling & Fault Root-Cause", "SYMPTOM_CAUSE", "Symptom: UE receives `Registration Reject` with **5GMM Cause #13 (Roaming not allowed in this TA)**", "Root Cause: Roaming UE entered a Tracking Area restricted by regional roaming policy on AMF/UDM.", "Regional roaming restriction", ["Cause #13", "roaming"]),
    ("D2", "Signaling & Fault Root-Cause", "SYMPTOM_CAUSE", "Symptom: UE receives `Registration Reject` with **5GMM Cause #22 (Congestion)**", "Root Cause: AMF overload protection / signaling storm throttling active (accompanied by back-off timer `T3346`).", "Check `DSP CPU` & overload", ["Cause #22", "congestion"]),
    ("D2", "Signaling & Fault Root-Cause", "SYMPTOM_CAUSE", "Symptom: UE receives `Registration Reject` with **5GMM Cause #62 (No network slices available)**", "Root Cause: Zero intersection between UE Requested/Default S-NSSAI, UDM `SMDATA`, gNodeB TA slices, and AMF `ADD PNFNS`.", "Check `DEFAULTSLICE=YES` & `PNFNS`", ["Cause #62", "S-NSSAI"]),
    ("D2", "Signaling & Fault Root-Cause", "SYMPTOM_CAUSE", "Symptom: UE receives `PDU Session Establishment Reject` with **5GSM Cause #26 (Insufficient resources)**", "Root Cause: UE IP pool exhausted (SMF/UDG), UPF PFCP Cause 73, or license session ceiling reached.", "Check `DSP IPPOOL` & `DSP LICENSE`", ["Cause #26", "IPPOOL"]),
    ("D2", "Signaling & Fault Root-Cause", "SYMPTOM_CAUSE", "Symptom: UE receives `PDU Session Establishment Reject` with **5GSM Cause #27 (Missing or unknown DNN)**", "Root Cause: Requested DNN absent from UNC SMF `ADD PNFDNN` OR not subscribed under the active S-NSSAI in UDM `SMDATA`.", "Check `LST PNFDNN` & `LST SMDATA`", ["Cause #27", "DNN"]),
    ("D2", "Signaling & Fault Root-Cause", "SYMPTOM_CAUSE", "Symptom: UE receives `PDU Session Establishment Reject` with **5GSM Cause #28 (Unknown PDU session type)**", "Root Cause: UE requested `Ethernet` or `IPv6`-only on a DNN configured only for `IPv4` in `ADD PNFDNN` / UDM.", "Align `PDUTYPE` in `PNFDNN`", ["Cause #28", "PDUTYPE"]),
    ("D2", "Signaling & Fault Root-Cause", "SYMPTOM_CAUSE", "Symptom: UE receives `PDU Session Establishment Reject` with **5GSM Cause #29 (User authentication or authorization failed)**", "Root Cause: External DN-AAA (RADIUS/EAP) rejected secondary authentication for an enterprise DNN, or subscriber unauthorized for DNN.", "Check DN-AAA / UDM", ["Cause #29", "DN-AAA"]),
    ("D2", "Signaling & Fault Root-Cause", "SYMPTOM_CAUSE", "Symptom: UE receives `PDU Session Establishment Reject` with **5GSM Cause #67 (Insufficient resources for specific slice and DNN)**", "Root Cause: Slice+DNN congestion or max-session quota hit (accompanied by back-off timer `T3585`).", "Compare with #69 (slice only)", ["Cause #67", "T3585"]),
    ("D2", "Signaling & Fault Root-Cause", "SYMPTOM_CAUSE", "Symptom: UE receives `PDU Session Establishment Reject` with **5GSM Cause #69 (Insufficient resources for specific slice)**", "Root Cause: Entire network slice reached max-session / NSAC admission quota (accompanied by back-off timer `T3584`).", "Compare with #67 (slice+DNN)", ["Cause #69", "T3584"]),
    ("D2", "Signaling & Fault Root-Cause", "SYMPTOM_CAUSE", "Symptom: UDG replies to SMF with **PFCP Cause 65 (`Session context not found`)**", "Root Cause: SMF sent `PFCP Session Modification/Deletion` for an F-SEID that UPF already purged (e.g., after UPF pod failover/restart).", "Check Recovery Time Stamp", ["PFCP Cause 65", "N4"]),
    ("D2", "Signaling & Fault Root-Cause", "SYMPTOM_CAUSE", "Symptom: UDG replies to SMF with **PFCP Cause 66 (`Mandatory IE missing`)**", "Root Cause: Protocol release / IE encoding mismatch between SMF and UPF (common after partial software upgrade).", "Align TS 29.244 release flags", ["PFCP Cause 66", "N4"]),
    ("D2", "Signaling & Fault Root-Cause", "SYMPTOM_CAUSE", "Symptom: UDG replies to SMF with **PFCP Cause 70 (`Mandatory IE incorrect`)**", "Root Cause: Malformed IE value (e.g., invalid F-TEID, out-of-range QFI, or bad Node ID) sent by SMF over N4.", "Capture N4 Wireshark trace", ["PFCP Cause 70", "N4"]),
    ("D2", "Signaling & Fault Root-Cause", "SYMPTOM_CAUSE", "Symptom: UDG replies to SMF with **PFCP Cause 73 (`No resources available`)**", "Root Cause: UPF exhausted UE IP pool, GTP-U TEID space, forwarding table memory, or Gbps/session license.", "Translates to 5GSM #26", ["PFCP Cause 73", "UDG"]),
    ("D2", "Signaling & Fault Root-Cause", "SYMPTOM_CAUSE", "Symptom: UDG replies to SMF with **PFCP Cause 77 (`No established PFCP Association`)**", "Root Cause: N4 PFCP Association dropped (heartbeat timeout / UPF restart) or `ADD N4PEER` IP/port mistyped.", "Run `DSP PFCPNODE` & `LST N4PEER`", ["PFCP Cause 77", "N4"]),
    ("D2", "Signaling & Fault Root-Cause", "SYMPTOM_CAUSE", "Symptom: N2 `NG Setup Failure` with NGAP Cause **`Unknown PLMN`**", "Root Cause: Zero PLMN overlap between gNodeB Broadcast PLMN list and AMF's `ADD GUAMI` / PLMN Support List.", "Align MCC+MNC", ["NGAP", "Unknown PLMN"]),
    ("D2", "Signaling & Fault Root-Cause", "SYMPTOM_CAUSE", "Symptom: `DSP SCTPLNK` stuck in **`DOWN (COOKIE-WAIT)`** on N2", "Root Cause: Missing `ADD IPRT` in `VPN_N2`, IP/port 38412 mismatch, or firewall dropping IP protocol 132 (SCTP).", "Check `LST IPRT` & `PING`", ["SCTP", "COOKIE-WAIT", "N2"]),
    ("D2", "Signaling & Fault Root-Cause", "SYMPTOM_CAUSE", "Symptom: `N2 PDU Session Resource Setup` fails with NGAP Cause **`Not supported 5QI value`**", "Root Cause: Core authorized a 5QI (e.g., 82–85 or custom 128+) not configured in gNodeB's radio QoS mapping table.", "Align 5QI on gNB & PCF/UDM", ["NGAP", "5QI"]),
    ("D2", "Signaling & Fault Root-Cause", "SYMPTOM_CAUSE", "Symptom: SBI call returns **HTTP 401 Unauthorized** across all NFs after cert rotation or reboot", "Root Cause: Invalid/expired OAuth 2.0 JWT, untrusted CA certificate, or NTP clock skew invalidating JWT `nbf`/`exp` timestamps.", "Check `DSP NTP` & `LST CERT`", ["HTTP 401", "OAuth2", "NTP"]),
    ("D2", "Signaling & Fault Root-Cause", "SYMPTOM_CAUSE", "Symptom: SBI `Nudm_SDM_Get` returns **HTTP 404 (`USER_NOT_FOUND`)**", "Root Cause: SUPI missing from CloudUDM (`ADD 5GSUB`/`ADD SMDATA`) or NRF routed to wrong UDM SUPI range.", "Run `LST SMDATA` on UDM", ["HTTP 404", "UDM"]),
    ("D2", "Signaling & Fault Root-Cause", "SYMPTOM_CAUSE", "Symptom: VoNR `N5` / BSF lookup returns **HTTP 404 (`CONTEXT_NOT_FOUND`)** and `5QI=1` never sets up", "Root Cause: PCF failed to register UE IP in BSF (`Nbsf_Management_Register`), OR unintended SNAT on UPF N6 altered the UE's IMS IP seen by P-CSCF!", "NEVER NAT `ims` DNN!", ["BSF", "VoNR", "NAT"]),
    ("D2", "Signaling & Fault Root-Cause", "SYMPTOM_CAUSE", "Symptom: SBI calls return **HTTP 503 Service Unavailable** during busy hour", "Root Cause: Producer NF overloaded (CPU > 90%, OCI throttling), `SUSPENDED` in NRF, or HTTP/2 link down.", "Check `DSP CPU`, `DSP NRFREG`, OCI", ["HTTP 503", "overload"]),
    ("D2", "Signaling & Fault Root-Cause", "SYMPTOM_CAUSE", "Symptom: CloudSPS (SCP) returns **HTTP 504 Gateway Timeout**", "Root Cause: Downstream Producer NF failed to respond before SCP transaction timeout (network drop or DB lock).", "Trace Producer NF logs", ["HTTP 504", "SCP"]),
    ("D2", "Signaling & Fault Root-Cause", "SYMPTOM_CAUSE", "Symptom: Every Profile-A/B USIM fails Initial Registration at UDM with **`UNABLE_TO_DECONCEAL_SUCI`**", "Root Cause: `ADD HNKEY` on CloudUDM SIDF has wrong `KEYID`, wrong curve (`PROFILE_A` vs `PROFILE_B`), or mismatched private key.", "Check `LST HNKEY`", ["SUCI", "SIDF", "HNKEY"]),
    ("D2", "Signaling & Fault Root-Cause", "SYMPTOM_CAUSE", "Symptom: Uplink packets leave UPF N6 and N6 replies arrive at UPF, but UE gets **ZERO downlink packets**", "Root Cause: `PFCP Session Modification` (step 2 installing gNodeB's DL N3 TEID into DL FAR) failed, OR UPF lacks N3 return route toward gNodeB!", "One-way traffic classic!", ["PFCP", "FAR", "one-way"]),
    ("D2", "Signaling & Fault Root-Cause", "SYMPTOM_CAUSE", "Symptom: Small pings & UDP reach 900+ Mbps, but large HTTPS/TCP downloads stall at ~10 Mbps or hang", "Root Cause: N3 GTP-U overhead (36–48B) exceeds 1500B underlay MTU (PMTUD blackhole). Enable >=1600B jumbo MTU + TCP MSS clamping (~1360B) on UDG.", "MTU/MSS blackhole", ["MTU", "MSS", "GTP-U"]),
    ("D2", "Signaling & Fault Root-Cause", "SYMPTOM_CAUSE", "Symptom: Both TCP and UDP throughput are flat-capped at 50 Mbps despite -75 dBm 5G NR radio", "Root Cause: Low `SESSAMBRDL`/`UEAMBRDL` provisioned in CloudUDM `SMDATA` or active PCF QER policing rule on CloudUPCF.", "Check `LST SMDATA` & `LST PCCRULE`", ["AMBR", "throughput"]),
    ("D2", "Signaling & Fault Root-Cause", "SYMPTOM_CAUSE", "Symptom: UE obtains IPv4 cleanly on `IPv4v6` DNN, but receives **NO IPv6 address**", "Root Cause: UPF/SMF failed to transmit user-plane **ICMPv6 Router Advertisement (RA)** carrying the `/64` prefix (check IPv6 pool & ICMPv6 PDR).", "SLAAC requires RA!", ["IPv6", "RA", "SLAAC"]),
    ("D2", "Signaling & Fault Root-Cause", "SYMPTOM_CAUSE", "Symptom: `DSP DMLNK` stays **`DOWN`** with TCP RST / SCTP ABORT on port 3868", "Root Cause: Both Diameter peers configured `ROLE=\"CLIENT\"` (neither listening passively), or firewall blocking port 3868.", "Set one end `ROLE=SERVER`", ["Diameter", "DMLNK"]),
    ("D2", "Signaling & Fault Root-Cause", "SYMPTOM_CAUSE", "Symptom: `DSP DMLNK` flaps **`OPEN` <-> `DOWN` every 30 seconds** after `CER/CEA`", "Root Cause: `DWR/DWA` (Device-Watchdog) keep-alives timing out (stateful firewall drop, asymmetric route, or remote peer freeze).", "RFC 6733 Tw = 30s", ["Diameter", "DWR", "flapping"]),
    ("D2", "Signaling & Fault Root-Cause", "SYMPTOM_CAUSE", "Symptom: `DSP NRFREG` shows SMF status changed to **`SUSPENDED`** while N4 PFCP stays `NORMAL`", "Root Cause: SBI HTTP/2 `PATCH` heartbeats from SMF to NRF failed before `heartBeatTimer` expired.", "Check `DSP HTTP2LNK` & SBI route", ["NRF", "SUSPENDED"]),
    ("D2", "Signaling & Fault Root-Cause", "SYMPTOM_CAUSE", "Symptom: Intermittent downlink packet drops across two UPFs serving the same DNN", "Root Cause: Overlapping UE IP Pool subnets configured on both UPFs causing asymmetric N6 router return paths.", "Allocate unique CIDRs per UPF", ["IPPOOL", "N6", "UDG"]),
    ("D2", "Signaling & Fault Root-Cause", "SYMPTOM_CAUSE", "Symptom: Low **Paging Success Rate** (<90%) on CloudUNC with no N2 link alarms", "Root Cause: AMF Implicit Deregistration Timer mis-aligned with `T3512` (must be > `T3512`), narrow paging scope (enable multi-step gNB -> TA -> TAI List), or radio paging congestion.", "Tune T3512/T3513 & smart paging", ["Paging", "KPI", "T3512"]),
    ("D2", "Signaling & Fault Root-Cause", "SYMPTOM_CAUSE", "Symptom: EPS Fallback with N26 fails right at `Forward Relocation Request` toward 4G MME", "Root Cause: N26 UDP 2123 unreachable, missing target 4G TAC/MMEGI mapping in `LST N26PEER`, or SMF+PGW-C failed to pre-allocate EPS Bearer ID (EBI).", "Check `LST N26PEER` & EBI", ["EPS Fallback", "N26"]),
    ("D2", "Signaling & Fault Root-Cause", "SYMPTOM_CAUSE", "Symptom: Intra-AMF Xn Handover fails `Path Switch Request` when moving into a new metro zone", "Root Cause: Target gNodeB outside old PSA-UPF's `UPAREA` and SMF failed to insert an Intermediate UPF (`I-UPF`) over N9.", "Verify `UPAREA` & N9 link", ["Xn Handover", "I-UPF", "N9"]),
    ("D2", "Signaling & Fault Root-Cause", "SYMPTOM_CAUSE", "Symptom: Single UE fails Registration while all other UEs on the same gNodeB succeed", "Root Cause: Subscriber-specific issue—check CloudUDM `LST KI`, `LST SMDATA`, SIM card, PEI blacklist, or handset 5G SA config.", "Scope isolation rule!", ["triage", "scope"]),
    ("D2", "Signaling & Fault Root-Cause", "SYMPTOM_CAUSE", "Symptom: ALL UEs under ONE gNodeB fail Registration while other gNodeBs work fine", "Root Cause: Site/gNB-specific issue—check `DSP NGAP`, `DSP SCTPLNK`, 24-bit TAC in `LST TAI`, and slice list broadcast by that gNodeB.", "Scope isolation rule!", ["triage", "gNodeB"]),
    ("D2", "Signaling & Fault Root-Cause", "SYMPTOM_CAUSE", "Symptom: ALL UEs across ALL gNodeBs fail PDU setup ONLY for one specific DNN", "Root Cause: DNN-specific issue—check `LST PNFDNN`, SMF/UPF `DSP IPPOOL`, N4 PFCP to that DNN's UPF, or N6 firewall.", "Scope isolation rule!", ["triage", "DNN"]),
    ("D2", "Signaling & Fault Root-Cause", "SYMPTOM_CAUSE", "Symptom: `RMV DMPEER` or `RMV IPADDR` rejected with `Object is referenced` error", "Root Cause: Child objects (`DMRT`, `DMLNK`, `DMLKS`, `SCTPHOST`, `N4PEER`) still reference the target; remove in strict reverse order!", "Reverse dependency rule", ["MML", "RMV", "dependency"]),
    ("D2", "Signaling & Fault Root-Cause", "DEFINITION", "5G-AKA Dual Verification (Serving + Home Network)", "1) AMF verifies `HRES* == HXRES*` locally; 2) AMF sends `RES*` to AUSF (`PUT .../5g-aka-confirm`); 3) AUSF verifies `RES* == XRES*` and returns `SUPI + K_SEAF`.", "Upgrades 4G EPS-AKA security", ["5G-AKA", "HXRES*", "RES*"]),
    ("D2", "Signaling & Fault Root-Cause", "DEFINITION", "Initial Registration 10-Step Core Sequence (TS 23.502 §4.2.2.2.2)", "1. N2 Initial UE Msg (SUCI) -> 2. NRF disc AUSF/UDM -> 3. N12/N13 SUCI de-conceal + 5G HE AV -> 4. NAS Auth Req/Resp -> 5. AUSF RES* confirm -> 6. NAS Security Mode -> 7. N8 UECM Reg + SDM Get -> 8. N15 AM Policy -> 9. N2 Initial Context Setup + Reg Accept -> 10. Reg Complete.", "Master call flow", ["Registration", "call flow"]),
    ("D2", "Signaling & Fault Root-Cause", "DEFINITION", "PDU Session Establishment 8-Step Core Sequence (TS 23.502 §4.3.2.2.1)", "1. UL NAS Transport (PDU Est Req) -> 2. AMF selects SMF (`N11 CreateSMContext`) -> 3. SMF queries UDM (`N10`) & PCF (`N7`) -> 4. SMF selects UPF & sends `N4 PFCP Session Est` -> 5. `N1N2MessageTransfer` -> 6. `N2 PDU Session Resource Setup` (gNB allocates DL TEID) -> 7. SMF sends `N4 PFCP Session Mod` (installs DL TEID in DL FAR) -> 8. DL/UL Data flows!", "Step 7 is critical for DL!", ["PDU Session", "call flow"]),
    ("D2", "Signaling & Fault Root-Cause", "DEFINITION", "Network-Triggered Service Request (Downlink Paging Flow)", "DL packet hits UPF (`FAR: BUFF+NOCP`) -> UPF sends `PFCP Session Report` (DDN) to SMF -> SMF sends `N1N2MessageTransfer` to AMF -> AMF sends `N2 Paging` to gNodeBs in TAI List -> UE sends NAS `Service Request` -> SMF updates DL FAR to `FORW`!", "Idle-to-Connected wakeup", ["Paging", "BUFF", "NOCP"]),
    ("D2", "Signaling & Fault Root-Cause", "DEFINITION", "Xn-Based Handover Core Procedure (TS 23.502 §4.9.1.2)", "Source & Target gNB coordinate directly over Xn -> UE switches radio -> Target gNB sends `N2 Path Switch Request` to AMF -> SMF updates UPF DL FAR (`N4 PFCP Mod`) + UPF sends GTP-U **End Marker** to Source gNB -> `Path Switch Request Ack`.", "No AMF involvement during prep", ["Xn Handover", "End Marker"]),
    ("D2", "Signaling & Fault Root-Cause", "DEFINITION", "N2-Based Handover Core Procedure (TS 23.502 §4.9.1.3)", "Used when Xn absent or Inter-AMF: Source gNB sends `NGAP Handover Required` -> Source AMF -> (Target AMF via N14) -> `Handover Request` to Target gNB -> `Handover Command` to Source gNB -> UE switches -> `Handover Notify` -> SMF switches N3 path.", "Core-mediated handover", ["N2 Handover", "N14"]),
    ("D2", "Signaling & Fault Root-Cause", "DEFINITION", "GTP-U End Marker Packet role during Handover", "Sent by UPF down the OLD N3 tunnel right after switching DL forwarding to the Target gNodeB so Source gNodeB knows the final forwarded packet and preserves in-order delivery.", "Prevents TCP out-of-order drops", ["End Marker", "GTP-U", "handover"]),
    ("D2", "Signaling & Fault Root-Cause", "DEFINITION", "Timer T3510 (TS 24.501)", "UE Registration Request supervision timer (default **15 seconds**); expiry triggers retry up to 5 attempts.", "UE NAS timer", ["T3510", "timers"]),
    ("D2", "Signaling & Fault Root-Cause", "DEFINITION", "Timer T3512 (TS 24.501)", "UE Periodic Registration Update timer (default **54 minutes**); must be shorter than AMF's Mobile Reachable / Implicit Deregistration Timer.", "Periodic keep-alive", ["T3512", "timers"]),
    ("D2", "Signaling & Fault Root-Cause", "DEFINITION", "Timer T3513 (TS 24.501)", "AMF Paging retransmission timer controlling wait interval between consecutive paging attempts across gNodeB -> TA -> TAI List.", "AMF paging timer", ["T3513", "timers"]),
    ("D2", "Signaling & Fault Root-Cause", "DEFINITION", "Timer T3550 (TS 24.501)", "AMF timer (default **6 seconds**) waiting for UE `Registration Complete` after sending `Registration Accept` (when a new 5G-GUTI was assigned).", "GUTI confirmation timer", ["T3550", "timers"]),
    ("D2", "Signaling & Fault Root-Cause", "DEFINITION", "Timer T3580 (TS 24.501)", "UE timer (default **16 seconds**) waiting for `PDU Session Establishment Accept/Reject` from SMF.", "5GSM setup timer", ["T3580", "timers"]),
    ("D2", "Signaling & Fault Root-Cause", "DEFINITION", "Timer T3584 & T3585 (TS 24.501)", "Back-off timers sent by SMF for slice congestion: `T3584` pairs with Cause #69 (slice only); `T3585` pairs with Cause #67 (slice + DNN).", "Congestion back-off", ["T3584", "T3585"]),
    ("D2", "Signaling & Fault Root-Cause", "DEFINITION", "Huawei 4-Level Alarm Severity Hierarchy", "Critical (service outage) > Major (redundancy loss / KPI drop) > Minor (localized non-impacting) > Warning (preventive threshold crossed).", "Always clear root Critical alarms first", ["alarms", "severity"]),
    ("D2", "Signaling & Fault Root-Cause", "DEFINITION", "Root Alarm vs Derivative (Symptom) Alarm", "A physical/transport outage (e.g., N4 link down) is the Root Alarm; resulting PDU Session KPI drops or PFCP timeout alarms are Derivative Alarms—fix the Root Alarm first!", "Core alarm correlation rule", ["alarms", "RCA"]),
    ("D2", "Signaling & Fault Root-Cause", "DEFINITION", "5-Step Systematic 5GC Fault Locating Workflow", "1) Define scope (1 UE / 1 gNB / 1 DNN / whole NE) -> 2) Check `LST ALM` & `LST OPTLOG` -> 3) Separate CP vs UP vs NFVI -> 4) Capture targeted `ADD USRTRACE` -> 5) Decode exact cause code & verify fix.", "Huawei O&M SOP", ["troubleshooting", "SOP"]),
    ("D2", "Signaling & Fault Root-Cause", "CLOZE", "In 5G-AKA, AMF checks `{{c1::HRES* == HXRES*}}` locally while AUSF verifies `{{c2::RES* == XRES*}}` in the home network.", "Dual serving + home verification", "TS 33.501 §6.1.3", ["5G-AKA", "HRES*"]),
    ("D2", "Signaling & Fault Root-Cause", "CLOZE", "In a `PFCP Session Establishment Response`, Cause `{{c1::1}}` = Accepted, `{{c2::73}}` = No resources available, and `{{c3::77}}` = No established PFCP Association.", "Top 3 PFCP causes", "TS 29.244 Table 8.2.1-1", ["PFCP", "causes"]),
    ("D2", "Signaling & Fault Root-Cause", "CLOZE", "To troubleshoot a single VIP UE on a live commercial CloudUNC safely, always launch a targeted `{{c1::Subscriber Trace (ADD USRTRACE)}}` rather than an unfiltered Interface Trace.", "Avoids live CPU spikes", "Always RMV TRACE after!", ["USRTRACE", "trace"]),
    ("D2", "Signaling & Fault Root-Cause", "CLOZE", "When AMF's Implicit Deregistration Timer is set MUCH longer than `T3512`, AMF wastes paging capacity on powered-off UEs and degrades `{{c1::Paging Success Rate}}`.", "Keep Implicit Dereg slightly > T3512", "KPI optimization", ["Paging", "T3512"]),
    ("D2", "Signaling & Fault Root-Cause", "CLOZE", "On CloudUDG, `FAR Apply Action = {{c1::BUFF + NOCP}}` tells UPF to buffer idle-UE downlink packets and send a Downlink Data Report (`PFCP Session Report`) to SMF.", "Triggers network paging", "TS 29.244 §5.2.3", ["FAR", "BUFF", "NOCP"]),
    ("D2", "Signaling & Fault Root-Cause", "CLOZE", "During Registration, if AMF receives `HTTP 404 USER_NOT_FOUND` from UDM, the subscriber is missing `{{c1::ADD 5GSUB / ADD SMDATA}}` or NRF routed to the wrong UDM partition.", "Check UDM subscription & SUPI range", "TS 29.503", ["HTTP 404", "UDM"]),
    ("D2", "Signaling & Fault Root-Cause", "SYMPTOM_CAUSE", "Symptom: `N2 Initial Context Setup` fails right after NAS Security Mode Complete with `Radio Network: Unspecified` or ciphering error", "Root Cause: Supported NR encryption/integrity algorithms (`NEA1/NEA2/NIA1/NIA2`) configured on AMF/gNB mismatch UE 5G Security Capabilities.", "Align NEA/NIA priority lists", ["security", "NEA", "NIA"]),
    ("D2", "Signaling & Fault Root-Cause", "SYMPTOM_CAUSE", "Symptom: UE registers on 5G SA, establishes `ims` PDU session, but SIP `REGISTER` never reaches P-CSCF", "Root Cause: SMF failed to send P-CSCF IPv6/IPv4 address inside PCO/ePCO (`ADD PNFDNN` P-CSCF config missing) OR N6 route from UPF to IMS P-CSCF is broken.", "Check ePCO P-CSCF IP & N6 route", ["IMS", "P-CSCF", "ePCO"]),
    ("D2", "Signaling & Fault Root-Cause", "SYMPTOM_CAUSE", "Symptom: Two gNodeBs repeatedly disconnect and reconnect on N2 every few seconds", "Root Cause: Duplicate **Global gNodeB ID** configured on two different physical gNodeBs colliding on the same AMF!", "Verify unique Global gNB IDs", ["NGAP", "gNB ID", "flapping"]),
    ("D2", "Signaling & Fault Root-Cause", "SYMPTOM_CAUSE", "Symptom: Multi-UDM core fails SUCI authentication only for SIM batch #2 (`Routing Indicator 0002`)", "Root Cause: UDM #2's `NFProfile` registered in NRF is missing `routingIndicators: [\"0002\"]`, so NRF discovery returns empty!", "Check UDM routingIndicators in NRF", ["SUCI", "Routing Indicator", "NRF"]),
    ("D2", "Signaling & Fault Root-Cause", "SYMPTOM_CAUSE", "Symptom: UE stays camped on 4G LTE permanently after an EPS Fallback voice call finishes", "Root Cause: 4G eNodeB lacks **Fast Return to 5G NR** neighbor/redirect configuration upon VoLTE `QCI=1` release.", "Configure LTE->NR Fast Return", ["EPS Fallback", "Fast Return"]),
    ("D2", "Signaling & Fault Root-Cause", "SYMPTOM_CAUSE", "Symptom: Offline/Online charging records suddenly stop appearing in Billing Gateway (CG/BSS) while data still works", "Root Cause: `N40` HTTP/2 link between SMF and CHF is down (`DSP HTTP2LNK`) or SMF failed to push `URR` rules to UPF (check fallback charging policy).", "Inspect N40 & URR rules", ["N40", "CHF", "URR"]),
    ("D2", "Signaling & Fault Root-Cause", "SYMPTOM_CAUSE", "Symptom: LADN enterprise app stops working whenever technician walks out of factory building and does not auto-reconnect inside", "Root Cause: Expected LADN boundary release outside LADN TAIs; check LADN TAI list on AMF/SMF if factory gNodeB TAC was omitted!", "Verify LADN Service Area TAIs", ["LADN", "MEC", "TAI"]),
    ("D2", "Signaling & Fault Root-Cause", "SYMPTOM_CAUSE", "Symptom: `N32-f` roaming signaling rejected by partner hSEPP with JOSE/PRINS verification error", "Root Cause: IPX intermediary modified a protected IE not permitted in the N32-c Protection Policy, or vSEPP/hSEPP signing certificates expired.", "Check N32-c policy & SEPP certs", ["SEPP", "N32-f", "PRINS"]),
    ("D2", "Signaling & Fault Root-Cause", "SYMPTOM_CAUSE", "Symptom: During `CM-IDLE -> CM-CONNECTED` Service Request, UE gets `Service Reject` Cause #9 (`UE identity cannot be derived by the network`)", "Root Cause: AMF lost UE's `5G-GUTI` context (e.g., AMF/UDSF restart without backup or stale GUTI from unreachable old AMF); UE must fall back to Initial Registration with SUCI.", "Normal GUTI recovery trigger", ["Cause #9", "5G-GUTI"]),
    ("D2", "Signaling & Fault Root-Cause", "TRIGGER_WORD", "Trigger: 'UE gets IPv4 & UL leaves N6 + N6 replies arrive at UPF, but DL to UE = 0 packets'", "Check `PFCP Session Modification` (DL FAR missing gNB DL TEID) and UPF->gNB N3 downlink routing!", "Classic 5GC data-plane fault", ["one-way", "PFCP", "N3"]),
    ("D2", "Signaling & Fault Root-Cause", "TRIGGER_WORD", "Trigger: 'Small pings pass & UDP hits 950 Mbps, while large HTTPS/TCP stalls'", "N3 GTP-U MTU blackhole! Raise underlay MTU >= 1600B and enable TCP MSS clamping (~1360B) on CloudUDG.", "Classic GTP-U MTU signature", ["MTU", "MSS", "UDG"]),
    ("D2", "Signaling & Fault Root-Cause", "TRIGGER_WORD", "Trigger: 'HTTP 401 INVALID_TOKEN across SBI right after NF reboot'", "Check NTP time sync (`DSP NTP`) and X.509 CA truststore (`LST CERT`).", "Clock skew kills JWTs!", ["HTTP 401", "NTP", "trigger"]),
    ("D2", "Signaling & Fault Root-Cause", "TRIGGER_WORD", "Trigger: 'BSF returns HTTP 404 during VoNR call setup while SIP REGISTER works'", "Verify PCF `Nbsf_Management_Register` AND ensure SNAT is DISABLED on `ims` DNN N6!", "NAT breaks BSF UE-IP lookup", ["BSF", "VoNR", "trigger"]),
    ("D2", "Signaling & Fault Root-Cause", "TRIGGER_WORD", "Trigger: 'PFCP Cause 73 on UDG + 5GSM Cause #26 to UE'", "UE IP pool (`DSP IPPOOL`), session table, or license (`DSP LICENSE`) exhausted on UPF/SMF!", "Expand `ADD IPSEG` / license", ["Cause 73", "Cause #26", "trigger"]),
])


_RAW_FLASHCARDS.extend([
    # ==================== DECK 5: Acronyms & Identifiers (70 cards) ====================
    ("D4", "Acronyms & Identifiers", "ACRONYM", "AMF", "Access and Mobility Management Function (Registration, Connection, Reachability, Mobility, NAS security termination, N2 NGAP).", "Hosted on CloudUNC", ["AMF", "acronym"]),
    ("D4", "Acronyms & Identifiers", "ACRONYM", "SMF", "Session Management Function (PDU Session lifecycle, UE IP allocation, UPF selection, N4 PFCP control, N40 charging).", "Hosted on CloudUNC", ["SMF", "acronym"]),
    ("D4", "Acronyms & Identifiers", "ACRONYM", "UPF", "User Plane Function (Packet routing/forwarding, N3/N9 GTP-U, N6 DN anchor, QFI marking, AMBR policing, URR reporting).", "Hosted on CloudUDG", ["UPF", "acronym"]),
    ("D4", "Acronyms & Identifiers", "ACRONYM", "UDM", "Unified Data Management (Stateless subscriber data front-end, ARPF, SIDF, 5G-AKA vector generation, N8/N10/N13).", "Hosted on CloudUDM", ["UDM", "acronym"]),
    ("D4", "Acronyms & Identifiers", "ACRONYM", "UDR", "Unified Data Repository (Persistent structured database for UDM N35, PCF N36, and NEF N37).", "Backend DB for UDM/PCF", ["UDR", "acronym"]),
    ("D4", "Acronyms & Identifiers", "ACRONYM", "UDSF", "Unstructured Data Storage Function (Distributed in-memory dynamic state store for stateless AMF/SMF pods).", "Enables AMF Set failover", ["UDSF", "acronym"]),
    ("D4", "Acronyms & Identifiers", "ACRONYM", "AUSF", "Authentication Server Function (5G-AKA / EAP-AKA' home verification anchor, computes HXRES* & K_SEAF, N12/N13).", "Hosted on CloudUDM", ["AUSF", "acronym"]),
    ("D4", "Acronyms & Identifiers", "ACRONYM", "ARPF", "Authentication Credential Repository and Processing Function (Stores K/OPc/SQN inside UDM; runs Milenage/TUAK).", "Inside UDM", ["ARPF", "acronym"]),
    ("D4", "Acronyms & Identifiers", "ACRONYM", "SIDF", "Subscription Identifier De-concealing Function (Holds Home Network Private Key inside UDM; decrypts SUCI -> SUPI).", "Inside UDM, NOT AUSF!", ["SIDF", "acronym"]),
    ("D4", "Acronyms & Identifiers", "ACRONYM", "PCF", "Policy Control Function (AM/UE policy over N15, SM PCC policy over N7, AF policy over N5, UDR policy over N36).", "Hosted on CloudUPCF", ["PCF", "acronym"]),
    ("D4", "Acronyms & Identifiers", "ACRONYM", "NRF", "Network Repository Function (NF registration PUT, heartbeat PATCH, discovery GET, OAuth2 JWT token POST).", "SBA service registry", ["NRF", "acronym"]),
    ("D4", "Acronyms & Identifiers", "ACRONYM", "NSSF", "Network Slice Selection Function (Returns Allowed NSSAI, Candidate AMF Set, Target NRF URI over N22).", "Hosted on CloudUNC", ["NSSF", "acronym"]),
    ("D4", "Acronyms & Identifiers", "ACRONYM", "SCP", "Service Communication Proxy (Indirect HTTP/2 SBI routing, load balancing, failover, Model D delegated discovery).", "Hosted on CloudSPS", ["SCP", "acronym"]),
    ("D4", "Acronyms & Identifiers", "ACRONYM", "SEPP", "Security Edge Protection Proxy (Non-transparent inter-PLMN roaming proxy protecting N32-c TLS and N32-f PRINS).", "Hosted on CloudSPS", ["SEPP", "acronym"]),
    ("D4", "Acronyms & Identifiers", "ACRONYM", "BSF", "Binding Support Function (Maps UE IP + DNN + S-NSSAI to serving PCF instance in multi-PCF deployments).", "Hosted on CloudSPS", ["BSF", "acronym"]),
    ("D4", "Acronyms & Identifiers", "ACRONYM", "CHF", "Charging Function (5G Converged Charging over N40 `Nchf_ConvergedCharging`, unifying online & offline billing).", "Replaces OCS+CDF", ["CHF", "acronym"]),
    ("D4", "Acronyms & Identifiers", "ACRONYM", "NEF", "Network Exposure Function (Exposes 5GC capabilities/events/QoS/location to external 3rd-party AFs securely).", "Northbound REST gateway", ["NEF", "acronym"]),
    ("D4", "Acronyms & Identifiers", "ACRONYM", "NWDAF", "Network Data Analytics Function (3GPP AI/ML telemetry & slice/load analytics NF).", "TS 23.288", ["NWDAF", "acronym"]),
    ("D4", "Acronyms & Identifiers", "ACRONYM", "N3IWF", "Non-3GPP InterWorking Function (Connects untrusted Wi-Fi to 5GC AMF/UPF over IPSec IKEv2).", "5G successor to ePDG", ["N3IWF", "acronym"]),
    ("D4", "Acronyms & Identifiers", "ACRONYM", "SMSF", "Short Message Service Function (Supports native SMS over 5G NAS via N20/N21).", "TS 23.501", ["SMSF", "acronym"]),
    ("D4", "Acronyms & Identifiers", "ACRONYM", "LMF", "Location Management Function (Computes UE geographic positioning over NLs interface with AMF).", "E911 / LCS positioning", ["LMF", "acronym"]),
    ("D4", "Acronyms & Identifiers", "ACRONYM", "SBA", "Service-Based Architecture (5GC control-plane paradigm using HTTP/2 JSON REST microservices + NRF discovery).", "Core 5G SA principle", ["SBA", "acronym"]),
    ("D4", "Acronyms & Identifiers", "ACRONYM", "SBI", "Service-Based Interface (HTTP/2 + JSON + TLS + OAuth2 interface between 5GC control-plane NFs).", "Namf, Nsmf, Nudm, Npcf...", ["SBI", "acronym"]),
    ("D4", "Acronyms & Identifiers", "ACRONYM", "CUPS", "Control and User Plane Separation (Decoupling SMF CP on CloudUNC from UPF UP on CloudUDG via N4 PFCP).", "Enables edge/MEC UPFs", ["CUPS", "acronym"]),
    ("D4", "Acronyms & Identifiers", "ACRONYM", "PFCP", "Packet Forwarding Control Protocol (3GPP TS 29.244 control protocol over UDP 8805 on N4 between SMF and UPF).", "PDR/FAR/QER/URR/BAR", ["PFCP", "acronym"]),
    ("D4", "Acronyms & Identifiers", "ACRONYM", "NGAP", "NG Application Protocol (3GPP TS 38.413 control protocol on N2 over SCTP 38412, PPID 60).", "5G successor to S1AP", ["NGAP", "acronym"]),
    ("D4", "Acronyms & Identifiers", "ACRONYM", "SUPI", "Subscription Permanent Identifier (IMSI max 15 digits or NAI; NEVER sent cleartext over 5G NR radio!).", "4G IMSI equivalent", ["SUPI", "identifier"]),
    ("D4", "Acronyms & Identifiers", "ACRONYM", "SUCI", "Subscription Concealed Identifier (Encrypted SUPI using Home Network Public Key Profile A Curve25519 or Profile B secp256r1).", "Prevents IMSI catchers", ["SUCI", "identifier"]),
    ("D4", "Acronyms & Identifiers", "ACRONYM", "PEI", "Permanent Equipment Identifier (15-digit IMEI or 16-digit IMEISV identifying the UE device hardware).", "Checked by 5G-EIR", ["PEI", "identifier"]),
    ("D4", "Acronyms & Identifiers", "ACRONYM", "GPSI", "Generic Public Subscription Identifier (External-facing MSISDN or External ID `user@domain` mapped to SUPI in UDM).", "4G MSISDN equivalent", ["GPSI", "identifier"]),
    ("D4", "Acronyms & Identifiers", "ACRONYM", "GUAMI", "Globally Unique AMF Identifier = PLMN (MCC+MNC) + AMF Region ID (8b) + AMF Set ID (10b) + AMF Pointer (6b).", "8-10-6 = 24-bit AMF ID", ["GUAMI", "identifier"]),
    ("D4", "Acronyms & Identifiers", "ACRONYM", "5G-GUTI", "5G Globally Unique Temporary Identifier = GUAMI + 32-bit 5G-TMSI (allocated by AMF to protect subscriber privacy).", "Refreshed on mobility/reg", ["5G-GUTI", "identifier"]),
    ("D4", "Acronyms & Identifiers", "ACRONYM", "5G-S-TMSI", "5G Shortened TMSI = 48 bits (10b AMF Set ID + 6b AMF Pointer + 32b 5G-TMSI), used in RRC Paging & Service Request.", "Compact radio paging ID", ["5G-S-TMSI", "identifier"]),
    ("D4", "Acronyms & Identifiers", "ACRONYM", "TAI", "Tracking Area Identity = PLMN ID (MCC+MNC) + 24-bit TAC (6 hex characters in 5G NR vs 16-bit in 4G LTE).", "Registration Area unit", ["TAI", "TAC", "identifier"]),
    ("D4", "Acronyms & Identifiers", "ACRONYM", "S-NSSAI", "Single Network Slice Selection Assistance Information = mandatory 8-bit SST + optional 24-bit SD.", "Max 8 in Allowed NSSAI", ["S-NSSAI", "slicing"]),
    ("D4", "Acronyms & Identifiers", "ACRONYM", "SST", "Slice/Service Type (8-bit mandatory part of S-NSSAI: 1=eMBB, 2=URLLC, 3=MIoT, 4=V2X, 5=HMTC, 6=HDLLC).", "Standardized slice type", ["SST", "slicing"]),
    ("D4", "Acronyms & Identifiers", "ACRONYM", "SD", "Slice Differentiator (24-bit / 6-hex optional part of S-NSSAI differentiating multiple slices with the same SST).", "Tenant/tier differentiator", ["SD", "slicing"]),
    ("D4", "Acronyms & Identifiers", "ACRONYM", "DNN", "Data Network Name (5G equivalent of 4G APN, e.g., `internet`, `ims`, `mec.factory`).", "Configured via ADD PNFDNN", ["DNN", "identifier"]),
    ("D4", "Acronyms & Identifiers", "ACRONYM", "DNAI", "Data Network Access Identifier (Identifies a specific UPF/MEC access point to a Data Network for AF traffic steering).", "Used in MEC & UL CL", ["DNAI", "MEC"]),
    ("D4", "Acronyms & Identifiers", "ACRONYM", "LADN", "Local Area Data Network (A DNN accessible ONLY within a specific list of TAIs, such as a factory campus).", "Session released on exit", ["LADN", "MEC"]),
    ("D4", "Acronyms & Identifiers", "ACRONYM", "UL CL", "Uplink Classifier (UPF function splitting IPv4/IPv6 uplink traffic transparently to Local PSA-UPF vs Central PSA-UPF).", "UE-transparent MEC", ["UL CL", "MEC"]),
    ("D4", "Acronyms & Identifiers", "ACRONYM", "BP", "Branching Point (UPF function splitting **IPv6 Multi-Homing** traffic across multiple PSA-UPFs by source IPv6 prefix).", "IPv6-only MEC", ["BP", "MEC"]),
    ("D4", "Acronyms & Identifiers", "ACRONYM", "PSA-UPF", "PDU Session Anchor UPF (Terminates N6 toward external DN and anchors the UE's IP address).", "Anchor UPF", ["PSA-UPF", "UPF"]),
    ("D4", "Acronyms & Identifiers", "ACRONYM", "I-UPF", "Intermediate UPF (Sits between gNodeB N3 and PSA-UPF N9 when target gNodeB lies outside PSA-UPF's UPAREA).", "Inserted on wide mobility", ["I-UPF", "UPF"]),
    ("D4", "Acronyms & Identifiers", "ACRONYM", "SSC", "Session and Service Continuity (SSC Mode 1 = permanent anchor; SSC2 = break-before-make; SSC3 = make-before-break).", "TS 23.501 §5.6.9", ["SSC", "MEC"]),
    ("D4", "Acronyms & Identifiers", "ACRONYM", "URSP", "UE Route Selection Policy (PCF rules sent via N15->N1 steering specific UE apps onto target S-NSSAI, DNN, and SSC mode).", "App-to-slice binding", ["URSP", "PCF"]),
    ("D4", "Acronyms & Identifiers", "ACRONYM", "PRINS", "Protocol for N32 Interconnect Security (JOSE JWE/JWS protection on N32-f allowing authorized IPX modifications).", "TS 29.573", ["PRINS", "SEPP"]),
    ("D4", "Acronyms & Identifiers", "ACRONYM", "VoNR", "Voice over New Radio (Native 5G SA IMS voice using 5QI=5 SIP signaling and 5QI=1 GBR media directly on 5G NR).", "No fallback to 4G", ["VoNR", "Vo5G"]),
    ("D4", "Acronyms & Identifiers", "ACRONYM", "EPS FB", "EPS Fallback (Voice fallback from 5G SA to 4G LTE VoLTE triggered at gNodeB upon 5QI=1 setup, via N26 HO or RRC redirect).", "Early-SA voice bridge", ["EPS Fallback", "Vo5G"]),
    ("D4", "Acronyms & Identifiers", "ACRONYM", "EN-DC", "E-UTRA–NR Dual Connectivity (NSA Option 3x: 4G EPC + eNodeB CP anchor + gNodeB UP anchor splitting over X2-U).", "NSA architecture", ["EN-DC", "Option 3x"]),
    ("D4", "Acronyms & Identifiers", "ACRONYM", "NNSF", "NAS Node Selection Function (gNodeB algorithm selecting an AMF from an AMF Set weighted by Relative AMF Capacity 0–255).", "RAN load balancing", ["NNSF", "AMF"]),
    ("D4", "Acronyms & Identifiers", "ACRONYM", "MICO", "Mobile Initiated Connection Only (5G IoT power-saving mode where UE is unreachable for downlink paging in CM-IDLE).", "Battery saver for MIoT", ["MICO", "IoT"]),
    ("D4", "Acronyms & Identifiers", "ACRONYM", "RNA", "RAN-based Notification Area (Area of cells where gNodeB pages an `RRC_INACTIVE` UE without involving AMF).", "Core sees CM-CONNECTED", ["RNA", "RRC_INACTIVE"]),
    ("D4", "Acronyms & Identifiers", "ACRONYM", "F-TEID", "Fully Qualified Tunnel Endpoint Identifier (UPF/gNB IPv4/IPv6 address + 32-bit TEID identifying a GTP-U tunnel endpoint).", "Used on N3/N9 & N4 PDR/FAR", ["F-TEID", "GTP-U"]),
    ("D4", "Acronyms & Identifiers", "ACRONYM", "F-SEID", "Fully Qualified Session Endpoint Identifier (SMF/UPF IP + 64-bit SEID uniquely identifying an N4 PFCP session).", "Used on N4 PFCP", ["F-SEID", "PFCP"]),
    ("D4", "Acronyms & Identifiers", "ACRONYM", "EBI", "EPS Bearer ID (4-bit ID 5..15 pre-allocated by combo SMF+PGW-C via AMF to enable seamless N26 5GS->EPS handover).", "4G/5G interworking ID", ["EBI", "N26"]),
    ("D4", "Acronyms & Identifiers", "ACRONYM", "PCO / ePCO", "Protocol Configuration Options / Extended PCO (Carries DNS server IPs, P-CSCF IPs, and MTU inside NAS PDU Session Accept).", "Required for IMS P-CSCF!", ["ePCO", "IMS", "DNS"]),
    ("D4", "Acronyms & Identifiers", "ACRONYM", "AUTN & AUTS", "AUTN = Authentication Token sent by network to UE (contains SQN XOR AK, AMF, MAC); AUTS = Resync Token sent by UE on Cause #21.", "5G-AKA cryptographic fields", ["AUTN", "AUTS", "5G-AKA"]),
    ("D4", "Acronyms & Identifiers", "ACRONYM", "UNC / UDG / UDM / UPCF / SPS", "Huawei 5GC CloudCore NEs: Unified Network Controller, Unified Data Gateway, Unified Data Management, Unified Policy Control Function, Signaling Proxy System.", "Know all 5 Huawei NEs!", ["Huawei", "CloudCore"]),
    ("D4", "Acronyms & Identifiers", "ACRONYM", "MAE", "MBB Automation Engine (Huawei's unified Element Management System / EMS replacing U2020 for 5GC FCAPS & traces).", "Huawei 5GC EMS", ["MAE", "EMS"]),
    ("D4", "Acronyms & Identifiers", "DEFINITION", "SUCI Scheme IDs: 0, 1, 2", "`0` = Null-scheme (cleartext MSIN, lab/emergency only); `1` = ECIES Profile A (**Curve25519**); `2` = ECIES Profile B (**secp256r1**).", "TS 33.501 Annex C", ["SUCI", "Profile A", "Profile B"]),
    ("D4", "Acronyms & Identifiers", "DEFINITION", "SUCI Routing Indicator length & purpose", "1 to 4 decimal digits sent in cleartext inside SUCI so AMF/NRF routes auth requests to the exact UDM/AUSF partition holding the private key.", "Pre-decryption routing", ["SUCI", "Routing Indicator"]),
    ("D4", "Acronyms & Identifiers", "DEFINITION", "5G-GUTI vs 4G GUTI bit mapping over N26", "4G MMEGI (16b) + MMEC (8b) = 24 bits maps bidirectionally to 5G AMF Region (8b) + AMF Set (10b) + AMF Pointer (6b) = 24 bits; M-TMSI (32b) <-> 5G-TMSI (32b).", "Exact 24+32 bit symmetry", ["5G-GUTI", "N26"]),
    ("D4", "Acronyms & Identifiers", "DEFINITION", "5G NR Global gNodeB ID bit length", "PLMN ID + gNB ID (**22 to 32 bits** configurable per operator), uniquely identifying each gNodeB on N2.", "Duplicate gNB ID flaps N2!", ["gNB ID", "NGAP"]),
    ("D4", "Acronyms & Identifiers", "DEFINITION", "PDU Session ID valid range per UE (TS 24.501)", "Integer **1 to 15** (up to 15 simultaneous active PDU sessions per UE).", "Compare with Max 8 Allowed S-NSSAIs", ["PDU Session ID", "limits"]),
    ("D4", "Acronyms & Identifiers", "DEFINITION", "5G NAS Security Algorithms: NEA vs NIA", "`NEA0/1/2/3` = Null / SNOW 3G / AES-128 / ZUC ciphering; `NIA0/1/2/3` = Null (emergency only) / SNOW 3G / AES-128 / ZUC integrity.", "Integrity mandatory for NAS!", ["NEA", "NIA", "security"]),
    ("D4", "Acronyms & Identifiers", "DEFINITION", "Serving Network Name (SNN) format in 5G-AKA", "`5G:mnc<MNC>.mcc<MCC>.3gppnetwork.org` — cryptographically bound into `K_SEAF` and `RES*` to prevent visited-network spoofing.", "TS 33.501 §6.1.1.4", ["SNN", "5G-AKA"]),
    ("D4", "Acronyms & Identifiers", "DEFINITION", "RFSP Index (RAT/Frequency Selection Priority)", "Integer `1..256` retrieved by AMF from UDM/PCF and sent to gNodeB so RAN applies subscriber-specific idle reselection & handover frequency priorities.", "Subscriber RAN steering", ["RFSP", "AMF", "PCF"]),
    ("D4", "Acronyms & Identifiers", "CLOZE", "Inside a 5G GUAMI, the 24-bit AMF ID breaks down into `{{c1::8}}`-bit AMF Region ID, `{{c2::10}}`-bit AMF Set ID, and `{{c3::6}}`-bit AMF Pointer.", "8-10-6 = 24 bits", "TS 23.003 §2.10.1", ["GUAMI", "bits"]),
    ("D4", "Acronyms & Identifiers", "CLOZE", "An IMSI-based SUPI has a maximum of `{{c1::15}}` decimal digits, whereas a PEI (IMEISV) has `{{c2::16}}` decimal digits.", "15 vs 16 digits", "TS 23.003", ["SUPI", "PEI"]),

    # ==================== DECK 6: NFV & Routine O&M (65 cards) ====================
    ("D6", "NFV & Routine O&M", "DEFINITION", "ETSI NFV 3 Major Architectural Domains (ETSI GS NFV-MAN 001)", "1) **NFVI** (Compute/Storage/Network hardware + Virtualization Layer), 2) **VNFs/CNFs & EMS**, and 3) **NFV-MANO** (NFVO, VNFM, VIM).", "Foundation of cloud 5GC", ["NFV", "ETSI"]),
    ("D6", "NFV & Routine O&M", "DEFINITION", "NFVO (NFV Orchestrator) responsibilities", "End-to-end Network Service (NS) lifecycle management, NS catalog onboarding (NSD/VNFD), and global resource orchestration across multiple VIMs.", "NS-level orchestration", ["NFVO", "MANO"]),
    ("D6", "NFV & Routine O&M", "DEFINITION", "VNFM (VNF Manager) responsibilities", "Individual VNF lifecycle management: **Instantiation, Scaling (in/out), Healing (auto-recovery), Upgrading, and Termination**.", "VNF-level LCM", ["VNFM", "MANO"]),
    ("D6", "NFV & Routine O&M", "DEFINITION", "VIM (Virtualized Infrastructure Manager) responsibilities", "Controls and manages NFVI physical and virtualized compute, storage, and network resources (e.g., Huawei FusionSphere OpenStack).", "Infrastructure layer manager", ["VIM", "OpenStack"]),
    ("D6", "NFV & Routine O&M", "DEFINITION", "ETSI Reference Point: `Os-Ma-nfvo`", "Connects OSS/BSS to **NFVO** for end-to-end Network Service ordering and catalog management.", "OSS <-> NFVO", ["Os-Ma-nfvo", "MANO"]),
    ("D6", "NFV & Routine O&M", "DEFINITION", "ETSI Reference Point: `Or-Vnfm`", "Connects **NFVO** to **VNFM** for resource authorization and VNF lifecycle coordination.", "NFVO <-> VNFM", ["Or-Vnfm", "MANO"]),
    ("D6", "NFV & Routine O&M", "DEFINITION", "ETSI Reference Point: `Or-Vi`", "Connects **NFVO** to **VIM** for direct NFVI resource reservation and quota management.", "NFVO <-> VIM", ["Or-Vi", "MANO"]),
    ("D6", "NFV & Routine O&M", "DEFINITION", "ETSI Reference Point: `Vi-Vnfm`", "Connects **VIM** to **VNFM** for allocating/releasing VM/container compute, network, and storage resources during scale/heal.", "VIM <-> VNFM", ["Vi-Vnfm", "MANO"]),
    ("D6", "NFV & Routine O&M", "DEFINITION", "ETSI Reference Point: `Ve-Vnfm`", "Connects **VNF / EMS (MAE)** to **VNFM** for fault/KPI-triggered auto-healing and auto-scaling.", "VNF/EMS <-> VNFM", ["Ve-Vnfm", "MANO"]),
    ("D6", "NFV & Routine O&M", "DEFINITION", "ETSI Reference Point: `Nf-Vi`", "Connects **NFVI** (hypervisors/SDN/storage) to **VIM** for hardware telemetry and virtual resource allocation.", "NFVI <-> VIM", ["Nf-Vi", "MANO"]),
    ("D6", "NFV & Routine O&M", "DEFINITION", "OpenStack Service: Keystone", "Identity service providing authentication, RBAC authorization, token issuance, and service catalog endpoints.", "OpenStack Auth", ["Keystone", "OpenStack"]),
    ("D6", "NFV & Routine O&M", "DEFINITION", "OpenStack Service: Nova", "Compute service scheduling and managing KVM virtual machines, CPU pinning, NUMA placement, and Anti-Affinity server groups.", "OpenStack Compute", ["Nova", "OpenStack"]),
    ("D6", "NFV & Routine O&M", "DEFINITION", "OpenStack Service: Neutron", "Networking-as-a-Service managing virtual networks, subnets, OVS/VXLAN/VLAN, SR-IOV ports, floating IPs, and Security Groups.", "OpenStack Network", ["Neutron", "OpenStack"]),
    ("D6", "NFV & Routine O&M", "DEFINITION", "OpenStack Service: Cinder", "Persistent **Block Storage** volumes attached to VMs (used for OMU, UDR/DB persistent disks).", "Cinder = Block!", ["Cinder", "OpenStack"]),
    ("D6", "NFV & Routine O&M", "DEFINITION", "OpenStack Service: Swift", "Distributed **Object Storage** accessed via HTTP REST APIs (backups, logs, unstructured blobs).", "Swift = Object!", ["Swift", "OpenStack"]),
    ("D6", "NFV & Routine O&M", "DEFINITION", "OpenStack Service: Glance", "Virtual machine image registry (stores QCOW2/RAW VNF OS images used by Nova during instantiation).", "OpenStack Images", ["Glance", "OpenStack"]),
    ("D6", "NFV & Routine O&M", "DEFINITION", "OpenStack Service: Heat", "Declarative orchestration engine deploying multi-VM VNF topologies from HOT (Heat Orchestration Templates).", "OpenStack Templates", ["Heat", "OpenStack"]),
    ("D6", "NFV & Routine O&M", "DEFINITION", "DPDK (Data Plane Development Kit)", "User-space poll-mode driver library bypassing the Linux kernel TCP/IP stack and interrupts for line-rate UPF packet forwarding.", "CloudUDG acceleration", ["DPDK", "NFVI"]),
    ("D6", "NFV & Routine O&M", "DEFINITION", "SR-IOV (Single Root I/O Virtualization)", "Hardware NIC feature splitting 1 Physical Function (PF) into many PCIe Virtual Functions (VFs) passed directly to UPF VMs/Pods.", "Near-bare-metal NIC speed", ["SR-IOV", "NFVI"]),
    ("D6", "NFV & Routine O&M", "DEFINITION", "NUMA Affinity (Non-Uniform Memory Access)", "Pinning a UPF VM/Pod's vCPUs, allocated RAM, and SR-IOV PCIe NIC onto the SAME physical CPU socket to avoid slow cross-socket UPI/QPI hops.", "Critical for UPF latency", ["NUMA", "NFVI"]),
    ("D6", "NFV & Routine O&M", "DEFINITION", "Linux HugePages (2 MB / 1 GB)", "Replaces standard 4 KB memory pages with 2 MB/1 GB pinned pages to drastically cut TLB cache misses in DPDK forwarding engines.", "Required by DPDK/UDG", ["HugePages", "DPDK"]),
    ("D6", "NFV & Routine O&M", "DEFINITION", "CPU Pinning (Dedicated vCPU-to-pCPU binding)", "Exclusively maps virtual CPUs of high-throughput telecom VNFs/CNFs to dedicated physical CPU cores with zero oversubscription.", "Eliminates noisy-neighbor jitter", ["CPU Pinning", "NFVI"]),
    ("D6", "NFV & Routine O&M", "DEFINITION", "Affinity vs Anti-Affinity scheduling rules", "**Affinity** places co-dependent instances on the SAME host for minimal latency; **Anti-Affinity** forces redundant active/standby instances onto DIFFERENT physical hosts for HA.", "Anti-Affinity prevents SPOF", ["Anti-Affinity", "HA"]),
    ("D6", "NFV & Routine O&M", "DEFINITION", "Linux Container Isolation Primitives: Namespaces vs cgroups", "**Namespaces** isolate visibility (PID, network, mount, UTS, IPC, user); **cgroups** enforce hard resource quotas (CPU, RAM, I/O).", "Core Linux container tech", ["containers", "namespaces", "cgroups"]),
    ("D6", "NFV & Routine O&M", "DEFINITION", "VM (VNF) vs Container (CNF) key architectural difference", "VMs run a full guest OS kernel atop a hypervisor (minutes to boot, heavier RAM); Containers share the host Linux kernel (seconds to boot, higher density, K8s HPA).", "Cloud-native 5GC shift", ["VNF", "CNF", "Kubernetes"]),
    ("D6", "NFV & Routine O&M", "DEFINITION", "Kubernetes `Pod`", "Smallest deployable unit in Kubernetes—one or more tightly coupled containers sharing a network namespace (IP) and shared volumes.", "K8s basic building block", ["Kubernetes", "Pod"]),
    ("D6", "NFV & Routine O&M", "DEFINITION", "Kubernetes `Deployment` vs `StatefulSet` in 5GC CNFs", "`Deployment` manages interchangeable stateless pods (e.g., AMF/SMF signaling workers); `StatefulSet` provides stable pod identities and persistent volumes (e.g., UDSF/DB).", "Stateless vs Stateful CNFs", ["Deployment", "StatefulSet"]),
    ("D6", "NFV & Routine O&M", "DEFINITION", "Kubernetes `HPA` (Horizontal Pod Autoscaler)", "Automatically scales CNF pod replica counts up or down based on CPU, memory, or custom 5GC TPS/session metrics.", "Elastic busy-hour scaling", ["HPA", "Kubernetes"]),
    ("D6", "NFV & Routine O&M", "DEFINITION", "Kubernetes `Multus CNI` meta-plugin", "Attaches multiple isolated network interfaces (`eth0` O&M, `net1` N2 SCTP, `net2` N4 PFCP, `net3` SR-IOV N3/N6) to a single telecom 5GC Pod.", "Mandatory for 5GC CNFs", ["Multus", "CNI", "Kubernetes"]),
    ("D6", "NFV & Routine O&M", "DEFINITION", "Kubernetes `Liveness Probe` vs `Readiness Probe`", "**Liveness Probe** restarts a deadlocked container; **Readiness Probe** removes a busy/initializing pod from Service load-balancing without killing it.", "Self-healing + zero-drop rollouts", ["Kubernetes", "probes"]),
    ("D6", "NFV & Routine O&M", "DEFINITION", "Helm Chart in 5GC CNF Deployment", "Declarative Kubernetes package manager bundling CNF YAML templates, container image versions, ConfigMaps, and values for reproducible upgrades/rollbacks.", "CNF descriptor equivalent", ["Helm", "CNF"]),
    ("D6", "NFV & Routine O&M", "DEFINITION", "VNFD vs NSD (ETSI NFV Descriptors)", "**VNFD** (VNF Descriptor) defines a single VNF's compute/network/scaling flavors (e.g., CloudUNC); **NSD** (Network Service Descriptor) chains multiple VNFs together into an end-to-end 5GC slice.", "MANO catalog templates", ["VNFD", "NSD", "MANO"]),
    ("D6", "NFV & Routine O&M", "DEFINITION", "N+K Active-Active vs 1+1 Active-Standby Redundancy", "**N+K** runs N active worker instances + K spares sharing live load (used for stateless AMF/SMF/UPF workers); **1+1** pairs one active + one hot-standby (used for OMU/stateful DBs).", "Carrier 99.999% HA", ["N+K", "HA"]),
    ("D6", "NFV & Routine O&M", "DEFINITION", "Geo-Redundancy (Active-Active / Active-Standby Dual DC) in 5GC", "Deploys AMF Set members, UDM/UDR clusters, and NRF/SCP pairs across two geographically separate data centers so an entire DC outage does not drop nationwide 5G service.", "Disaster recovery", ["Geo-Redundancy", "DR"]),
    ("D6", "NFV & Routine O&M", "DEFINITION", "Rolling Upgrade vs Canary Upgrade in Cloud-Native 5GC", "**Rolling** replaces pods batch-by-batch with zero outage; **Canary** steers a small test fraction (e.g., 1% test IMSIs via SCP) to the new CNF version before full rollout.", "Hitless 5GC upgrades", ["Canary", "upgrade", "CNF"]),
    ("D5", "NFV & Routine O&M", "DEFINITION", "Daily Routine O&M Checklist on CloudCore NEs", "Check `LST ALM`, `DSP NGAP`, `DSP PFCPNODE`, `DSP NRFREG`, `DSP HTTP2LNK`, `DSP DMLNK`, `DSP CPU`, `DSP MEM`, and MAE KPI dashboards.", "Read-only daily health sweep", ["Routine O&M", "daily"]),
    ("D5", "NFV & Routine O&M", "DEFINITION", "Weekly Routine O&M Checklist on CloudCore NEs", "Audit 7-day KPI trends, `DSP LICENSE`, `DSP IPPOOL`, `DSP USRNUM`, `DSP SESSION`, `DSP NTP`, OMU disk space, and Billing CDR transfer queues.", "Catch creeping growth early", ["Routine O&M", "weekly"]),
    ("D5", "NFV & Routine O&M", "DEFINITION", "Monthly Routine O&M Checklist on CloudCore NEs", "Verify off-NE `BKP DB` backup integrity, audit `LST CERT` TLS/OAuth2 expiry (>60d margin), verify standby HA readiness, and check `LST VER` patch compliance.", "Prevents silent P1 outages", ["Routine O&M", "monthly"]),
    ("D5", "NFV & Routine O&M", "DEFINITION", "Three Mandatory Pre-Change Safeguards in Huawei 5GC O&M", "1) Verified off-NE `BKP DB` backup; 2) Zero unresolved Critical/Major alarms (`LST ALM`); 3) Tested rollback script and maintenance window approval.", "Change-control golden rule", ["BKP DB", "change-control"]),
    ("D5", "NFV & Routine O&M", "DEFINITION", "Why OMU Disk Space & CDR Transfer Monitoring Is Critical", "If CDR push to the Billing Gateway stalls, OMU local disks fill up—causing logging failure, overwrite of unbilled CDRs (revenue leakage), and NE management hangs.", "Protect disk & revenue", ["CDR", "OMU", "disk"]),
    ("D5", "NFV & Routine O&M", "DEFINITION", "80% Preventive Capacity Rule in Telecom 5GC O&M", "Trigger capacity expansion whenever busy-hour license usage (`DSP LICENSE`), UE IP pool utilization (`DSP IPPOOL`), or disk/memory crosses **80%**—never wait for 100%!", "Avoids 5GSM #26 & drops", ["capacity", "threshold"]),
    ("D5", "NFV & Routine O&M", "DEFINITION", "CPU Utilization Warning vs Critical Thresholds", "Warning at sustained **>= 70%** (investigate traffic spikes / plan scale-out); Critical at **>= 85%** (activate OCI overload protection / immediate scale-out).", "DSP CPU baseline", ["CPU", "threshold"]),
    ("D5", "NFV & Routine O&M", "DEFINITION", "TLS / OAuth 2.0 Certificate Expiry Risk in 5GC SBA", "Expired X.509 certificates on NRF, UNC, UDM, UPCF, or SPS cause immediate mutual TLS handshake failure and HTTP 401 across ALL SBI interfaces (total control-plane outage).", "Audit monthly via LST CERT", ["TLS", "certificate", "O&M"]),
    ("D5", "NFV & Routine O&M", "DEFINITION", "NTP Stratum & Clock Offset Requirement in 5GC", "All 5GC NEs must sync to redundant Stratum-1/2 NTP servers with offset **< 50 ms**; >5s drift risks OAuth 2.0 JWT `nbf`/`exp` validation failure and broken CDR/trace alignment.", "Verify via DSP NTP", ["NTP", "O&M"]),
    ("D5", "NFV & Routine O&M", "DEFINITION", "FCAPS Management Framework in MAE / EMS", "**F**ault (alarms), **C**onfiguration (MML/templates), **A**ccounting (CDRs), **P**erformance (KPI counters), **S**ecurity (RBAC/audit/certs).", "Telecom EMS pillar model", ["FCAPS", "MAE"]),
    ("D5", "NFV & Routine O&M", "DEFINITION", "RBAC & Operation Audit (`LST OPTLOG`) Security Hygiene", "Grant least-privilege MML roles (Read-Only `LST/DSP` vs Admin `ADD/MOD/RMV`), use personal accounts (never shared root), and audit `LST OPTLOG` for unauthorized or failed changes.", "Zero-trust O&M hygiene", ["RBAC", "OPTLOG"]),
    ("D5", "NFV & Routine O&M", "DEFINITION", "KPI Target: Initial Registration Success Rate", "Typical commercial SLA **>= 99.0%** (excluding user-caused errors like invalid SIM/barring when filtered as network-side KPI).", "Core accessibility KPI", ["KPI", "Registration"]),
    ("D5", "NFV & Routine O&M", "DEFINITION", "KPI Target: PDU Session Establishment Success Rate", "Typical commercial SLA **>= 99.0%** across consumer eMBB and IMS DNNs.", "Core session KPI", ["KPI", "PDU Session"]),
    ("D5", "NFV & Routine O&M", "DEFINITION", "KPI Target: N2 / Xn Handover Success Rate", "Typical commercial SLA **>= 98.5%** (tracks intra-AMF Xn Path Switch, inter-AMF N2 HO, and I-UPF insertion).", "Core mobility KPI", ["KPI", "Handover"]),
    ("D5", "NFV & Routine O&M", "DEFINITION", "KPI Target: Paging Success Rate", "Typical commercial SLA **>= 95.0%** (sensitive to `T3512` vs Implicit Deregistration alignment and multi-step paging policy).", "Core reachability KPI", ["KPI", "Paging"]),
    ("D5", "NFV & Routine O&M", "DEFINITION", "Post-Upgrade Acceptance Verification (ATP Smoke Test)", "After any patch/upgrade: verify `LST VER`, `LST ALM` (zero new alarms), `DSP` all links UP, execute live test UE Registration + PDU Session + ping + VoNR/EPS FB, and monitor KPIs for 24h.", "Never close change without ATP", ["ATP", "upgrade", "O&M"]),
    ("D5", "NFV & Routine O&M", "DEFINITION", "Graceful Maintenance Drain (`NFDeregister` / `SUSPENDED`)", "Before rebooting or upgrading an NF instance, gracefully deregister/drain it via NRF (`DELETE` or set load/status) and transfer active AMF/SMF traffic so live subscribers experience zero drops.", "Hitless maintenance", ["NRF", "drain", "O&M"]),
    ("D6", "NFV & Routine O&M", "CLOZE", "In OpenStack VIM, `{{c1::Cinder}}` provides persistent Block Storage while `{{c2::Swift}}` provides Object Storage and `{{c3::Glance}}` stores VM Images.", "Cinder=Block, Swift=Object, Glance=Image", "OpenStack storage trio", ["OpenStack", "Cinder", "Swift"]),
    ("D6", "NFV & Routine O&M", "CLOZE", "In ETSI NFV-MANO, `{{c1::VNFM}}` executes VNF scaling and healing, communicating with NFVO over `{{c2::Or-Vnfm}}` and with VIM over `{{c3::Vi-Vnfm}}`.", "VNFM owns VNF lifecycle", "ETSI GS NFV-MAN 001", ["VNFM", "Or-Vnfm", "Vi-Vnfm"]),
    ("D6", "NFV & Routine O&M", "CLOZE", "To avoid a single physical server failure wiping out active+standby CloudUNC pods simultaneously, configure `{{c1::Anti-Affinity}}` placement rules.", "Keep redundant nodes on different hosts", "OpenStack Nova / K8s", ["Anti-Affinity", "HA"]),
    ("D6", "NFV & Routine O&M", "CLOZE", "Huawei CloudUDG achieves 100G+ line-rate user-plane forwarding using `{{c1::DPDK}}`, `{{c2::SR-IOV}}`, NUMA affinity, and `{{c3::HugePages}}`.", "4 pillars of UPF NFVI speed", "Kernel bypass + PCIe VF", ["DPDK", "SR-IOV", "HugePages"]),
    ("D6", "NFV & Routine O&M", "CLOZE", "In Kubernetes 5GC deployments, `{{c1::Multus CNI}}` allows a single CNF Pod to attach multiple isolated network interfaces (O&M, SBI, N2, N4, SR-IOV N3/N6).", "Standard K8s only gives 1 eth0", "Telecom CNF networking", ["Multus", "Kubernetes"]),
    ("D5", "NFV & Routine O&M", "CLOZE", "Always execute `{{c1::BKP DB}}` and export the backup off-NE BEFORE applying any Huawei CloudCore software patch or bulk MML cutover.", "Mandatory rollback safety net", "Huawei Change SOP", ["BKP DB", "backup"]),
    ("D5", "NFV & Routine O&M", "CLOZE", "When UE IP pool utilization (`DSP IPPOOL`) or NE license utilization (`DSP LICENSE`) crosses `{{c1::80%}}`, initiate proactive expansion before reaching 100%.", "80% preventive red line", "Avoids 5GSM #26 outages", ["IPPOOL", "LICENSE", "80%"]),
    ("D6", "NFV & Routine O&M", "TRIGGER_WORD", "Trigger: 'VNF automatically detects a failed VM/Pod and re-instantiates it without human intervention'", "Auto-Healing executed by **VNFM** (via `Ve-Vnfm` & `Vi-Vnfm`) or Kubernetes ReplicaSet/Liveness Probe.", "Self-healing LCM", ["VNFM", "healing", "trigger"]),
    ("D6", "NFV & Routine O&M", "TRIGGER_WORD", "Trigger: 'Busy-hour signaling spikes automatically spin up 4 extra stateless AMF worker instances'", "Auto-Scaling Out executed by **VNFM** (VNF) or Kubernetes **HPA** (CNF).", "Elastic scaling", ["HPA", "VNFM", "scaling"]),
    ("D6", "NFV & Routine O&M", "TRIGGER_WORD", "Trigger: 'CloudUDG packet throughput drops 60% after moving a VM across CPU sockets'", "Broken **NUMA Affinity**—vCPUs and SR-IOV PCIe NIC landed on opposite CPU sockets causing cross-socket memory latency!", "Verify NUMA + CPU pinning", ["NUMA", "UDG", "trigger"]),
    ("D5", "NFV & Routine O&M", "TRIGGER_WORD", "Trigger: 'Monthly audit shows SBI TLS certificate expires in 20 days'", "Schedule immediate pre-expiry renewal window across all 5GC NFs (policy: renew 30–60 days before expiry) to prevent total SBI blackout.", "Never wait for expiry!", ["CERT", "TLS", "trigger"]),
    ("D5", "NFV & Routine O&M", "TRIGGER_WORD", "Trigger: 'First MML commands to run when an unexpected P1 KPI drop happens'", "`LST ALM:;` (active root alarms) + `LST OPTLOG:;` (recent MML/config changes) + `DSP` link states before touching any config!", "Discipline over guesswork", ["ALM", "OPTLOG", "trigger"]),
    ("D5", "NFV & Routine O&M", "DEFINITION", "Difference between Software Patch (Hotfix) vs Major Version Upgrade on 5GC", "A **Patch** fixes targeted bugs/CVEs rapidly (often hitless in-service on CNFs/VNFs); a **Major Upgrade** updates full 3GPP release schemas/binaries requiring staged backup, dual-plane/canary cutover, and full ATP.", "Change management scope", ["patch", "upgrade", "O&M"]),
])


def _build_flashcards() -> list[dict]:
    cards: list[dict] = []
    for idx, (domain_id, deck_name, card_type, front, back, hint, tags) in enumerate(_RAW_FLASHCARDS, start=1):
        cards.append(
            {
                "id": f"FC{idx:03d}",
                "domain_id": domain_id,
                "deck_name": deck_name,
                "card_type": card_type,
                "front": front,
                "back": back,
                "hint": hint,
                "tags": list(tags),
            }
        )
    return cards


def _enrich_cheatsheets() -> list[dict]:
    enriched: list[dict] = []
    for cs in CHEATSHEETS:
        item = dict(cs)
        cols = item["columns"]
        header = "| " + " | ".join(cols) + " |"
        sep = "| " + " | ".join(":---" for _ in cols) + " |"
        body_rows = ["| " + " | ".join(str(c) for c in row) + " |" for row in item["rows"]]
        item["markdown_table"] = "\n".join([header, sep, *body_rows])
        enriched.append(item)
    return enriched


# Additional verified community dump trap warnings for high-miss H35-651 items
_EXTRA_COMMUNITY_TRAPS: dict[str, str] = {
    "Q004": "Public dumps frequently confuse 5GMM Cause #20 (wrong Ki/OPc provisioned via ADD KI) with Cause #21 (SQN drift). Always tie Ki/OPc mismatches directly to Cause #20 MAC failure.",
    "Q009": "Public dumps often mix up N4 PFCP (UDP 8805) with N3 GTP-U (UDP 2152) or N26 GTPv2-C (UDP 2123). Memorize 8805 strictly for N4 PFCP!",
    "Q012": "Outdated exam dumps mistakenly place BSF inside CloudUPCF (PCF). In Huawei CloudCore, BSF is integrated into CloudSPS alongside SCP, SEPP, and DRA.",
    "Q015": "Candidates often confuse Relative AMF Capacity (0–255, weight used by gNodeB NNSF) with AMF Pointer (6-bit ID inside GUAMI). Only Relative AMF Capacity drives weighted load sharing.",
    "Q020": "Dumps sometimes claim PFCP Heartbeat establishes the N4 association. Wrong: `PFCP Association Setup` MUST establish the association first; Heartbeat only monitors an already-established association.",
    "Q022": "Common dump mix-up: `heartBeatTimer` is the NRF SBI liveness timer (TS 29.510), whereas `T3512` is the UE NAS Periodic Registration timer (TS 24.501).",
    "Q030": "Many 5G-only study guides mistakenly assume N26 uses HTTP/2 SBI. Per 3GPP TS 23.501 & TS 29.274, N26 between AMF and 4G MME strictly uses GTPv2-C over UDP 2123!",
    "Q034": "Candidates regularly swap PDR and FAR on PFCP questions. Remember P = Pick/Detect (`PDR` matches PDI); F = Forward/Buffer/Drop (`FAR` executes the action).",
    "Q035": "Public dumps occasionally pick `DROP` or `FORW` for idle-mode DL FAR. Per TS 29.244, idle UE DL FAR MUST be `BUFF + NOCP` so UPF buffers packets and triggers Downlink Data Notification (paging).",
    "Q045": "A recurring dump misconception attributes 5G-GUTI allocation to UDM. UDM stores permanent SUPI/GPSI; ONLY the serving AMF allocates temporary 5G-GUTI.",
    "Q051": "Dumps often confuse `Nudm_SDM` (retrieves subscription data) with `Nudm_UECM` (registers serving AMF/SMF context) and `Nudm_UEAU` (retrieves 5G-AKA vectors).",
    "Q054": "Candidates confuse QER (QoS/MBR/QFI enforcement) with URR (Usage Reporting Rule for volume/time N40 charging). Charging always requires URR!",
    "Q065": "Common dump trap: N9 between UPFs (I-UPF <-> PSA-UPF or V-UPF <-> H-UPF) uses user-plane GTPv1-U (UDP 2152), NOT N4 PFCP (UDP 8805)!",
    "Q071": "Many dumps confuse PFCP `Recovery Time Stamp` with NTP latency probing. Its actual TS 29.244 role is detecting peer node restarts to purge orphaned PFCP sessions.",
    "Q080": "Exam dumps often mix up HTTP 404 (`USER_NOT_FOUND` in UDM) with HTTP 401 (`UNAUTHORIZED` OAuth2 JWT failure). 404 = missing subscriber/context; 401 = auth/token/clock failure.",
    "Q081": "Candidates often guess 5GSM #26 (Insufficient resources) when a new DNN is missing. Missing DNN on SMF `PNFDNN` or UDM `SMDATA` specifically triggers **5GSM #27 (Missing or unknown DNN)**.",
    "Q085": "Field and exam traps blame AMBR policing when TCP stalls while UDP hits 950 Mbps. AMBR caps BOTH TCP and UDP; fast UDP + stalled large TCP is uniquely an N3 GTP-U MTU/MSS blackhole!",
    "Q110": "4G engineers frequently pick 'one N3 GTP-U tunnel per QoS flow'. Wrong! That was 4G S1-U EPS bearers. 5G uses ONE N3 GTP-U tunnel per PDU Session with 6-bit QFI in the Extension Header!",
    "Q112": "Dump trap: `K_ASME` and `K_eNB` are 4G LTE EPS-AKA keys (TS 33.401). 5G-AKA (TS 33.501) derives `K_AUSF -> K_SEAF -> K_AMF -> K_gNB`!",
}


def _build_questions() -> list[dict]:
    out: list[dict] = []
    for q in QUESTIONS:
        item = dict(q)
        if item["id"] in _EXTRA_COMMUNITY_TRAPS and not item.get("community_trap_warning"):
            item["community_trap_warning"] = _EXTRA_COMMUNITY_TRAPS[item["id"]]
            item["community_key_corrected"] = True
        out.append(item)
    return out


FLASHCARDS: list[dict] = _build_flashcards()


def get_bundle() -> dict:
    """Return the complete verified Core5GForge (H35-651 V1.0) content bundle."""
    return {
        "meta": dict(META),
        "domains": [dict(d) for d in DOMAINS],
        "lessons": [dict(l) for l in LESSONS],
        "questions": _build_questions(),
        "labs": [dict(lab) for lab in LABS],
        "cheatsheets": _enrich_cheatsheets(),
        "flashcards": [dict(fc) for fc in FLASHCARDS],
        "cram_vault": [dict(cv) for cv in CRAM_VAULT],
    }
