#!/usr/bin/env python3
"""
App 4: CcnpNexus (com.certforge.ccnpnexus)
Cisco CCNP Complete All-Active-Papers Suite — 2026 Unified 8 Active Tracks.

Strictly verified against Cisco 2026 Active Certification Syllabi (including
Feb 3, 2026 Automation / Collaboration v2.0 / Cybersecurity / DCAI 300-640 updates
and Mar 19, 2026 ENCOR v1.2 & Relaunched CCNP Wireless WLCOR 350-101 v1.0),
Cisco IOS-XE, NX-OS, IOS-XR, ASA/FTD, Catalyst 9800 WLC Command References,
and Official IETF RFCs / IEEE 802.11 Standards.

Zero retired Feb 2, 2026 EOL papers are included as active tracks; a dedicated
migration chapter, cheatsheet, and cram entries document the EOL transitions.
"""
from __future__ import annotations

from typing import Any

META: dict[str, Any] = {
    "app_id": "CcnpNexus",
    "package_name": "com.certforge.ccnpnexus",
    "exam_code": "CCNP-2026-8TRACK",
    "exam_title": "Cisco CCNP Unified 2026 Suite (8 Tracks)",
    "duration_min": 120,
    "passing_score": 825,
    "max_score": 1000,
    "min_score": 300,
    "question_count_exam": 100,
    "vendor": "Cisco Systems",
    "blueprint_effective": "2026-03-19",
    "active_tracks_count": 8,
}

DOMAINS: list[dict[str, Any]] = [
    {
        "id": "T1",
        "code": "T1-ENT",
        "name": "Enterprise (ENCOR v1.2 + 6 Concentrations)",
        "weight_pct": 20,
        "track": "Enterprise",
        "summary": (
            "Core: 350-401 ENCOR v1.2 (wireless removed Mar 19, 2026 into CCNP Wireless). "
            "Concentrations: 300-410 ENARSI, 300-415 ENSDWI, 300-420 ENSLD, 300-435 ENAUTO, "
            "300-440 ENCC, 300-445 ENNA. Covers dual-stack routing, OSPF/EIGRP/BGP, LISP/VXLAN "
            "SD-Access, SD-WAN OMP/TLOC, QoS, multicast, and ThousandEyes/Catalyst Center assurance."
        ),
        "sub_papers": [
            {"code": "350-401", "abbrev": "ENCOR", "version": "v1.2", "role": "CORE", "title": "Implementing and Operating Cisco Enterprise Network Core Technologies (wireless removed Mar 2026)"},
            {"code": "300-410", "abbrev": "ENARSI", "version": "v1.1", "role": "CONCENTRATION", "title": "Implementing Cisco Enterprise Advanced Routing and Services"},
            {"code": "300-415", "abbrev": "ENSDWI", "version": "v1.1", "role": "CONCENTRATION", "title": "Implementing Cisco SD-WAN Solutions"},
            {"code": "300-420", "abbrev": "ENSLD", "version": "v1.1", "role": "CONCENTRATION", "title": "Designing Cisco Enterprise Networks"},
            {"code": "300-435", "abbrev": "ENAUTO", "version": "v1.1", "role": "CONCENTRATION", "title": "Automating Cisco Enterprise Solutions"},
            {"code": "300-440", "abbrev": "ENCC", "version": "v1.0", "role": "CONCENTRATION", "title": "Designing and Implementing Cloud Connectivity"},
            {"code": "300-445", "abbrev": "ENNA", "version": "v1.0", "role": "CONCENTRATION", "title": "Designing and Implementing Enterprise Network Assurance"},
        ],
    },
    {
        "id": "T2",
        "code": "T2-WL",
        "name": "Wireless (Relaunched Mar 19, 2026 — WLCOR v1.0)",
        "weight_pct": 12,
        "track": "Wireless",
        "summary": (
            "Core: 350-101 WLCOR v1.0 (RF 15%, 802.11 10%, Implementation 10%, Operations 20%, "
            "Client Connectivity 20%, Monitoring 15%, Automation & AI 10%). "
            "Concentrations: 300-110 WLSD, 300-120 WLSI. Covers Wi-Fi 6E/7 (802.11ax/be), 6 GHz AFC/PSC, "
            "Catalyst 9800 IOS-XE tag architecture, FlexConnect, 802.11r/k/v roaming, WPA3-SAE/OWE, and AI RRM."
        ),
        "sub_papers": [
            {"code": "350-101", "abbrev": "WLCOR", "version": "v1.0", "role": "CORE", "title": "Implementing and Operating Cisco Wireless Core Technologies (Relaunched Mar 19, 2026)"},
            {"code": "300-110", "abbrev": "WLSD", "version": "v1.0", "role": "CONCENTRATION", "title": "Designing Cisco Wireless Networks"},
            {"code": "300-120", "abbrev": "WLSI", "version": "v1.0", "role": "CONCENTRATION", "title": "Implementing Cisco Wireless Networks"},
        ],
    },
    {
        "id": "T3",
        "code": "T3-AUTO",
        "name": "Automation (Feb 3, 2026, ex-DevNet — AUTOCOR v2.0)",
        "weight_pct": 12,
        "track": "Automation",
        "summary": (
            "Core: 350-901 AUTOCOR v2.0 (rebranded from DevNet DEVCOR on Feb 3, 2026; IaC Ansible/Terraform, "
            "RESTCONF/NETCONF/YANG/gNMI, Python/CI-CD, and 20% AI in Network Automation). "
            "Concentrations: 300-435 ENAUTO, 300-635 DCNAUTO."
        ),
        "sub_papers": [
            {"code": "350-901", "abbrev": "AUTOCOR", "version": "v2.0", "role": "CORE", "title": "Implementing Automation for Cisco Solutions (ex-DEVCOR, Feb 3, 2026, 20% AI in Automation)"},
            {"code": "300-435", "abbrev": "ENAUTO", "version": "v1.1", "role": "CONCENTRATION", "title": "Automating Cisco Enterprise Solutions"},
            {"code": "300-635", "abbrev": "DCNAUTO", "version": "v1.1", "role": "CONCENTRATION", "title": "Automating Cisco Data Center Solutions"},
        ],
    },
    {
        "id": "T4",
        "code": "T4-SEC",
        "name": "Security (SCOR + 7 Concentrations)",
        "weight_pct": 14,
        "track": "Security",
        "summary": (
            "Core: 350-701 SCOR. Concentrations: 300-710 SNCF (Secure Firewall/FTD), 300-715 SISE (ISE), "
            "300-720 SESA (Email), 300-725 SWSA (Web), 300-730 SVPN (VPNs), 300-740 SCAZT (Zero Trust Cloud), "
            "300-745 SDSI (Security Infrastructure Design)."
        ),
        "sub_papers": [
            {"code": "350-701", "abbrev": "SCOR", "version": "v1.1", "role": "CORE", "title": "Implementing and Operating Cisco Security Core Technologies"},
            {"code": "300-710", "abbrev": "SNCF", "version": "v1.1", "role": "CONCENTRATION", "title": "Securing Networks with Cisco Secure Firewall"},
            {"code": "300-715", "abbrev": "SISE", "version": "v1.1", "role": "CONCENTRATION", "title": "Implementing and Configuring Cisco Identity Services Engine"},
            {"code": "300-720", "abbrev": "SESA", "version": "v1.1", "role": "CONCENTRATION", "title": "Securing Email with Cisco Email Security Appliance"},
            {"code": "300-725", "abbrev": "SWSA", "version": "v1.1", "role": "CONCENTRATION", "title": "Securing the Web with Cisco Web Security Appliance"},
            {"code": "300-730", "abbrev": "SVPN", "version": "v1.1", "role": "CONCENTRATION", "title": "Implementing Secure Solutions with Virtual Private Networks"},
            {"code": "300-740", "abbrev": "SCAZT", "version": "v1.0", "role": "CONCENTRATION", "title": "Designing and Implementing Secure Cloud Access for Users and Endpoints"},
            {"code": "300-745", "abbrev": "SDSI", "version": "v1.0", "role": "CONCENTRATION", "title": "Designing Cisco Security Infrastructure"},
        ],
    },
    {
        "id": "T5",
        "code": "T5-DC",
        "name": "Data Center (DCCOR + 6 Concentrations incl. DCAI)",
        "weight_pct": 14,
        "track": "Data Center",
        "summary": (
            "Core: 350-601 DCCOR. Concentrations: 300-610 DCID, 300-615 DCIT, 300-620 DCACI, "
            "300-630 DCACIA, 300-635 DCNAUTO, and 300-640 DCAI (AI Solutions on Cisco Data Center "
            "Infrastructure, GA Feb 2026: RoCEv2, PFC, ECN/DCQCN, GPU AI fabrics, UCS X-Series)."
        ),
        "sub_papers": [
            {"code": "350-601", "abbrev": "DCCOR", "version": "v1.1", "role": "CORE", "title": "Implementing and Operating Cisco Data Center Core Technologies"},
            {"code": "300-610", "abbrev": "DCID", "version": "v1.1", "role": "CONCENTRATION", "title": "Designing Cisco Data Center Infrastructure"},
            {"code": "300-615", "abbrev": "DCIT", "version": "v1.1", "role": "CONCENTRATION", "title": "Troubleshooting Cisco Data Center Infrastructure"},
            {"code": "300-620", "abbrev": "DCACI", "version": "v1.1", "role": "CONCENTRATION", "title": "Implementing Cisco Application Centric Infrastructure"},
            {"code": "300-630", "abbrev": "DCACIA", "version": "v1.1", "role": "CONCENTRATION", "title": "Implementing Cisco Application Centric Infrastructure - Advanced"},
            {"code": "300-635", "abbrev": "DCNAUTO", "version": "v1.1", "role": "CONCENTRATION", "title": "Automating Cisco Data Center Solutions"},
            {"code": "300-640", "abbrev": "DCAI", "version": "v1.0", "role": "CONCENTRATION", "title": "Implementing AI Solutions on Cisco Data Center Infrastructure (GA Feb 2026)"},
        ],
    },
    {
        "id": "T6",
        "code": "T6-SP",
        "name": "Service Provider (SPCOR + 3 Concentrations)",
        "weight_pct": 10,
        "track": "Service Provider",
        "summary": (
            "Core: 350-501 SPCOR (IOS-XR, IS-IS, Segment Routing SR-MPLS/SRv6, TI-LFA, MPLS L3VPN, "
            "EVPN-VPWS, QoS). Concentrations: 300-510 SPRI, 300-515 SPVI, 300-540 SPCNI."
        ),
        "sub_papers": [
            {"code": "350-501", "abbrev": "SPCOR", "version": "v1.1", "role": "CORE", "title": "Implementing and Operating Cisco Service Provider Network Core Technologies"},
            {"code": "300-510", "abbrev": "SPRI", "version": "v1.1", "role": "CONCENTRATION", "title": "Implementing Cisco Service Provider Advanced Routing Solutions"},
            {"code": "300-515", "abbrev": "SPVI", "version": "v1.1", "role": "CONCENTRATION", "title": "Implementing Cisco Service Provider VPN Services"},
            {"code": "300-540", "abbrev": "SPCNI", "version": "v1.0", "role": "CONCENTRATION", "title": "Designing and Implementing Cisco Service Provider Cloud Network Infrastructure"},
        ],
    },
    {
        "id": "T7",
        "code": "T7-COLLAB",
        "name": "Collaboration v2.0 (Feb 3, 2026 — CLCOR v2.0)",
        "weight_pct": 9,
        "track": "Collaboration",
        "summary": (
            "Core: 350-801 CLCOR v2.0 (refreshed Feb 3, 2026 for hybrid Webex Calling, SIP/SRTP/CUBE, "
            "CUCM, Expressway MRA, QoS). Concentrations: 300-815 CLACC, 300-820 CLHCT, and Cloud Customer Experience."
        ),
        "sub_papers": [
            {"code": "350-801", "abbrev": "CLCOR", "version": "v2.0", "role": "CORE", "title": "Implementing and Operating Cisco Collaboration Core Technologies (v2.0 Feb 3, 2026)"},
            {"code": "300-815", "abbrev": "CLACC", "version": "v2.0", "role": "CONCENTRATION", "title": "Implementing Cisco Advanced Call Control and Mobility Services"},
            {"code": "300-820", "abbrev": "CLHCT", "version": "v2.0", "role": "CONCENTRATION", "title": "Implementing Cisco Collaboration Hybrid Cloud Technologies"},
            {"code": "CL-CCE", "abbrev": "CCE", "version": "v2.0", "role": "CONCENTRATION", "title": "Cisco Collaboration Cloud Customer Experience (Webex Contact Center)"},
        ],
    },
    {
        "id": "T8",
        "code": "T8-CYBER",
        "name": "Cybersecurity (Feb 3, 2026, ex-CyberOps — CBRCOR)",
        "weight_pct": 9,
        "track": "Cybersecurity",
        "summary": (
            "Core: 350-201 CBRCOR (rebranded from CyberOps Professional on Feb 3, 2026; SOC automation, "
            "SOAR, MITRE ATT&CK, SIEM/XDR, threat intel STIX/TAXII). Concentrations: 300-215 CBRFIR, 300-220 CBTHD."
        ),
        "sub_papers": [
            {"code": "350-201", "abbrev": "CBRCOR", "version": "v1.1", "role": "CORE", "title": "Performing CyberOps Using Cisco Security Technologies (CCNP Cybersecurity Feb 3, 2026)"},
            {"code": "300-215", "abbrev": "CBRFIR", "version": "v1.0", "role": "CONCENTRATION", "title": "Conducting Forensic Analysis and Incident Response Using Cisco Technologies"},
            {"code": "300-220", "abbrev": "CBTHD", "version": "v1.0", "role": "CONCENTRATION", "title": "Conducting Threat Hunting and Defending Using Cisco Technologies"},
        ],
    },
]

LESSONS: list[dict[str, Any]] = [
    {
        "id": "L01",
        "domain_id": "T1",
        "track": "Enterprise",
        "chapter_num": 1,
        "title": "ENCOR v1.2 Campus Switching: RSTP, MSTP, LACP & StackWise Virtual",
        "reading_min": 22,
        "diagram_type": "STP_RSTP_MST",
        "content_md": (
            "## 1. ENCOR v1.2 Scope Change (March 19, 2026)\n"
            "Effective **March 19, 2026**, `350-401 ENCOR v1.2` removed all dedicated enterprise wireless topics "
            "(CAPWAP, RF, WLC roaming) and transferred them to the relaunched **CCNP Wireless (`350-101 WLCOR`)**. "
            "ENCOR v1.2 deepens its emphasis on wired L2/L3 campus resilience, SD-Access fabric, BGP/OSPF, QoS, "
            "security, and programmability.\n\n"
            "## 2. Rapid PVST+ (802.1w) & MSTP (802.1s) Mechanics\n"
            "- **Port Roles**: Root, Designated, Alternate (backup path to Root), Backup (shared segment redundancy).\n"
            "- **Port States**: Discarding (combines Disabled/Blocking/Listening), Learning, Forwarding.\n"
            "- **Proposal/Agreement Sync**: Point-to-point full-duplex links converge in sub-second time without waiting "
            "for 2×15 s Forward Delay timers. Only transitions to **Forwarding** on non-edge ports generate a Topology Change (TC).\n"
            "- **MSTP Region Matching**: Three attributes MUST match identically for two switches to share an MST region: "
            "**Region Name**, **Revision Number**, and the **VLAN-to-Instance mapping hash (MD5)**.\n\n"
            "## 3. STP Stability Toolkits & EtherChannel\n"
            "- **BPDU Guard**: Err-disables a PortFast port upon receiving any BPDU (`spanning-tree portfast edge bpduguard default`).\n"
            "- **Root Guard**: Places a port into `root-inconsistent` state if a superior BPDU arrives; auto-recovers when superior BPDUs stop.\n"
            "- **Loop Guard vs UDLD**: Loop Guard detects missing BPDUs on Root/Alternate ports (moves to `loop-inconsistent`); "
            "UDLD detects unidirectional fiber links at L1/L2 via echoed neighbor device/port IDs.\n"
            "- **EtherChannel Matching**: Speed, duplex, trunk mode, native VLAN, and allowed VLAN list must match. "
            "LACP (`active`/`passive`, IEEE 802.3ad) is preferred over proprietary PAgP (`desirable`/`auto`)."
        ),
        "code_example": (
            "! IOS-XE Catalyst 9300/9500 — MSTP + Protection + LACP\n"
            "spanning-tree mode mst\n"
            "spanning-tree mst configuration\n"
            " name CORP-CORE\n"
            " revision 4\n"
            " instance 1 vlan 10,20,30\n"
            " instance 2 vlan 40,50,60\n"
            "exit\n"
            "spanning-tree mst 1 root primary\n"
            "spanning-tree mst 2 root secondary\n"
            "spanning-tree portfast edge bpduguard default\n"
            "spanning-tree loopguard default\n"
            "interface range TwoGigabitEthernet1/0/1 - 2\n"
            " channel-group 10 mode active\n"
            "interface Port-channel10\n"
            " switchport mode trunk\n"
            " switchport trunk allowed vlan 10,20,30,40,50,60"
        ),
        "exam_callout": (
            "ENCOR v1.2 Trap: Enabling Root Guard and Loop Guard on the SAME interface is mutually exclusive "
            "and invalid on IOS-XE—Root Guard protects Designated ports facing downstream switches, while Loop Guard "
            "protects Root/Alternate ports facing upstream switches."
        ),
        "checkpoint_q": "Which three MST configuration parameters must match across switches to belong to the same MST region?",
        "checkpoint_a": "The MST Region Name (case-sensitive), Revision Number, and exact VLAN-to-Instance mapping table (exchanged as an MD5 digest in BPDUs).",
    },
    {
        "id": "L02",
        "domain_id": "T1",
        "track": "Enterprise",
        "chapter_num": 2,
        "title": "OSPFv2 & OSPFv3 Internals: Neighbor FSM, LSA Types 1–7 & Stub Areas",
        "reading_min": 25,
        "diagram_type": "OSPF_FSM_LSA",
        "content_md": (
            "## 1. OSPF Neighbor Adjacency Requirements & FSM\n"
            "Before two OSPF routers reach `FULL` adjacency (RFC 2328), they must match on: **Area ID**, "
            "**Hello/Dead timers**, **Authentication**, **Subnet mask** (on broadcast/NBMA segments), "
            "**Stub/NSSA area flags**, and **IP MTU** (checked during `ExStart`/`Exchange` DBD negotiation). "
            "Router IDs must be unique.\n"
            "- **FSM States**: `Down` → `Attempt` (NBMA only) → `Init` → `2-Way` (DR/BDR elected on broadcast/NBMA) "
            "→ `ExStart` (Master/Slave + initial DD sequence number; MTU mismatch hangs here!) → `Exchange` (DBD swap) "
            "→ `Loading` (LSR/LSU/LSAck) → `Full`.\n\n"
            "## 2. LSA Types & Area Filtering Rules\n"
            "- **Type 1 (Router)** & **Type 2 (Network, DR)**: Flooded strictly within a single area.\n"
            "- **Type 3 (Summary)**: Generated by ABRs to advertise inter-area prefixes (`area X range` summarizes here).\n"
            "- **Type 4 (ASBR Summary)**: Generated by ABRs to advertise reachability to an ASBR.\n"
            "- **Type 5 (AS External)**: Generated by ASBRs (`summary-address` summarizes here); flooded everywhere except Stub/Totally Stubby/NSSA.\n"
            "- **Type 7 (NSSA External)**: Originated by an ASBR inside an NSSA; translated from Type 7 → Type 5 by the **ABR with the highest Router ID**.\n\n"
            "## 3. OSPFv3 Address-Family Configuration (RFC 5340 / RFC 5838)\n"
            "OSPFv3 natively supports both IPv4 and IPv6 address families using link-local next hops (`FE80::/10`), "
            "IPsec AH/ESP authentication, and new LSA types: **Type 8 (Link LSA)** and **Type 9 (Intra-Area Prefix LSA)**."
        ),
        "code_example": (
            "! IOS-XE OSPFv2 NSSA + Summarization + BFD\n"
            "router ospf 10\n"
            " router-id 10.255.0.1\n"
            " auto-cost reference-bandwidth 100000\n"
            " area 10 range 10.10.0.0 255.255.252.0\n"
            " area 20 nssa no-summary\n"
            " bfd all-interfaces\n"
            "interface GigabitEthernet0/0/1\n"
            " ip ospf network point-to-point\n"
            " ip ospf authentication message-digest\n"
            " ip ospf message-digest-key 1 md5 C1sco#2026\n"
            "! OSPFv3 Dual-Stack Address Family\n"
            "router ospfv3 1\n"
            " address-family ipv6 unicast\n"
            "  router-id 10.255.0.1\n"
            " exit-address-family"
        ),
        "exam_callout": (
            "Classic ENARSI/ENCOR Bug: A router stuck in EXSTART/EXCHANGE almost always indicates an IP MTU mismatch "
            "(or broken unicast fragmentation). While `ip ospf mtu-ignore` masks the DBD check, the real fix is matching "
            "L3 MTU across both sides to prevent data-plane silent drops."
        ),
        "checkpoint_q": "In an OSPF NSSA with two ABRs, which ABR performs the Type-7 to Type-5 LSA translation?",
        "checkpoint_a": "By default (RFC 3101), only the NSSA ABR with the highest OSPF Router ID translates Type-7 LSAs into Type-5 LSAs for the backbone, unless `area X nssa translate type7 always` is configured.",
    },
    {
        "id": "L03",
        "domain_id": "T1",
        "track": "Enterprise",
        "chapter_num": 3,
        "title": "BGP-4 Best-Path Selection, Route Reflectors & Advanced Filtering (ENCOR & ENARSI)",
        "reading_min": 28,
        "diagram_type": "BGP_BEST_PATH",
        "content_md": (
            "## 1. eBGP vs iBGP Loop Prevention & Next-Hop Behavior\n"
            "- **eBGP (AD 20)**: Prepends local AS to `AS_PATH` and updates `NEXT_HOP` to its own update-source IP. "
            "Default TTL is **1** (`ebgp-multihop` required for loopback peering).\n"
            "- **iBGP (AD 200)**: Does NOT modify `AS_PATH` and does NOT change `NEXT_HOP` (use `next-hop-self`). "
            "iBGP split-horizon prevents advertising an iBGP-learned route to another iBGP peer, requiring a full mesh, "
            "**Route Reflectors (RFC 4456)**, or **Confederations**.\n\n"
            "## 2. Cisco BGP 13-Step Best-Path Selection Order (N-WLLA-OMNI)\n"
            "Before comparing attributes, the `NEXT_HOP` must be reachable in the RIB and the path must not contain the local AS.\n"
            "1. Highest **Weight** (Cisco-proprietary, local to router only, default 0 for learned / 32768 for locally originated)\n"
            "2. Highest **LOCAL_PREF** (well-known discretionary, AS-wide, default 100)\n"
            "3. **Locally originated** (`network` / `aggregate-address` > `redistribute` > learned)\n"
            "4. Shortest **AS_PATH** (AS_SET counts as 1; confederation segments ignored)\n"
            "5. Lowest **Origin** (`IGP (i) < EGP (e) < Incomplete (?)`)\n"
            "6. Lowest **MED** (compared only across paths from the **same neighbor AS** unless `bgp always-compare-med` is enabled)\n"
            "7. **eBGP over iBGP**\n"
            "8. Lowest **IGP metric to BGP NEXT_HOP**\n"
            "9. *(Multipath insertion point if `maximum-paths` configured)*\n"
            "10. Oldest eBGP path → 11. Lowest neighbor Router ID → 12. Shortest `CLUSTER_LIST` → 13. Lowest neighbor IP.\n\n"
            "## 3. Route Reflector Rules & Loop Prevention\n"
            "- Routes from **Client** → reflected to Clients, Non-Clients, and eBGP.\n"
            "- Routes from **Non-Client** → reflected to Clients and eBGP only (**NEVER** Non-Client to Non-Client).\n"
            "- Loop prevention uses `ORIGINATOR_ID` (4-byte RID) and `CLUSTER_LIST` (list of Cluster IDs)."
        ),
        "code_example": (
            "! IOS-XE MP-BGP Route Reflector with Prefix-List & Route-Map\n"
            "router bgp 65100\n"
            " bgp router-id 10.255.0.10\n"
            " bgp log-neighbor-changes\n"
            " neighbor RR-CLIENTS peer-group\n"
            " neighbor RR-CLIENTS remote-as 65100\n"
            " neighbor RR-CLIENTS update-source Loopback0\n"
            " neighbor 10.255.0.11 peer-group RR-CLIENTS\n"
            " neighbor 203.0.113.2 remote-as 65200\n"
            " !\n"
            " address-family ipv4 unicast\n"
            "  neighbor RR-CLIENTS route-reflector-client\n"
            "  neighbor RR-CLIENTS next-hop-self\n"
            "  neighbor 203.0.113.2 route-map SET-LP-IN in\n"
            "  maximum-paths 4\n"
            " exit-address-family"
        ),
        "exam_callout": (
            "Community-Key Trap: Many practice dumps claim MED influences outbound traffic across two different ISPs by default. "
            "False! Per RFC 4271 and Cisco IOS-XE, MED is ONLY compared between routes received from the SAME neighbor AS "
            "unless `bgp always-compare-med` is explicitly configured—and MED influences INBOUND traffic from a peer AS."
        ),
        "checkpoint_q": "Why does an iBGP router sometimes ignore a valid prefix received from an iBGP peer even when the session is Established?",
        "checkpoint_a": "Because iBGP preserves the external eBGP NEXT_HOP address by default; if the receiving iBGP router lacks an IGP route to that external next hop, the path fails the step-0 reachability check unless `next-hop-self` is set.",
    },
    {
        "id": "L04",
        "domain_id": "T1",
        "track": "Enterprise",
        "chapter_num": 4,
        "title": "ENARSI Advanced Routing: EIGRP Named Mode, Redistribution, PBR & DMVPN",
        "reading_min": 24,
        "diagram_type": "OSPF_FSM_LSA",
        "content_md": (
            "## 1. EIGRP Classic vs Named Mode & Feasibility Condition\n"
            "- **Feasibility Condition (RFC 7868)**: A neighbor's **Advertised/Reported Distance (AD/RD)** MUST be "
            "**strictly less than (`AD < FD`)** the local router's current **Feasible Distance (FD)** to qualify as a "
            "loop-free **Feasible Successor (FS)**.\n"
            "- **Named Mode (`router eigrp NAME`)**: Uses 64-bit Wide Metrics (scale factor `65536`) to differentiate "
            "10G/40G/100G interfaces accurately, unifying IPv4/IPv6 AFIs and `af-interface` settings.\n"
            "- **Stuck-In-Active (SIA)**: Occurs if a Query goes unanswered for 3 minutes (Active timer). Mitigate via "
            "**EIGRP Stub** (`eigrp stub connected summary`) and route summarization to limit Query scope.\n\n"
            "## 2. Mutual Redistribution & Route Tagging\n"
            "Redistributing between OSPF (AD 110) and EIGRP (Internal AD 90, External AD 170) at two boundary routers "
            "causes suboptimal routing and domain loops unless you apply **route tags** in route-maps and adjust "
            "external ADs (`distance ospf external 175`). Remember: EIGRP requires a **seed metric** (`default-metric`) "
            "when redistributing from other protocols, whereas OSPF defaults to cost 20 (Type E2) and requires the "
            "`subnets` keyword to redistribute classless prefixes.\n\n"
            "## 3. DMVPN Phase 3 & VRF-Lite\n"
            "DMVPN combines **mGRE**, **NHRP**, and **IPsec**. In **Phase 3**, the hub sends **NHRP Redirect** messages "
            "(`ip nhrp redirect`) and spokes process **NHRP Shortcuts** (`ip nhrp shortcut`), allowing hub summarization "
            "while dynamically building direct spoke-to-spoke IPsec tunnels."
        ),
        "code_example": (
            "! IOS-XE EIGRP Named Mode + DMVPN Phase 3 Hub\n"
            "router eigrp CORP_NET\n"
            " address-family ipv4 unicast autonomous-system 100\n"
            "  af-interface Tunnel0\n"
            "   no split-horizon\n"
            "   summary-address 10.0.0.0 255.0.0.0\n"
            "  exit-af-interface\n"
            "  topology base\n"
            "   variance 2\n"
            "  exit-af-topology\n"
            "  network 10.0.0.0\n"
            " exit-address-family\n"
            "interface Tunnel0\n"
            " ip nhrp redirect\n"
            " tunnel mode gre multipoint\n"
            " tunnel protection ipsec profile DMVPN-PROF"
        ),
        "exam_callout": (
            "Strict Inequality Alert: If FD = 28160 and a backup neighbor reports AD = 28160, that neighbor is NOT "
            "a Feasible Successor because `AD < FD` (strictly less than) is required, never `AD <= FD`."
        ),
        "checkpoint_q": "What two NHRP commands convert a DMVPN Phase 2 topology into Phase 3?",
        "checkpoint_a": "Configure `ip nhrp redirect` on the Hub's Tunnel interface and `ip nhrp shortcut` on every Spoke's Tunnel interface.",
    },
    {
        "id": "L05",
        "domain_id": "T1",
        "track": "Enterprise",
        "chapter_num": 5,
        "title": "SD-Access Fabric (LISP/VXLAN/SGT) & Cisco Catalyst SD-WAN (ENSDWI 300-415)",
        "reading_min": 26,
        "diagram_type": "SD_ACCESS",
        "content_md": (
            "## 1. Cisco SD-Access Three-Plane Architecture\n"
            "- **Control Plane (LISP)**: Separates Endpoint Identity (**EID**) from Routing Locator (**RLOC**, the Edge node loopback). "
            "Control Plane Nodes run the Host Tracking Database (HTDB).\n"
            "- **Data Plane (VXLAN-GPO)**: Encapsulates L2/L3 frames with **VNI** (macro-segmentation = Virtual Network / VRF) "
            "and **16-bit SGT** (micro-segmentation = Scalable Group Tag) over an IP underlay (IS-IS automated by Catalyst Center).\n"
            "- **Policy Plane (Cisco TrustSec / ISE)**: Enforces SGT-to-SGT SGACL contracts independently of IP addressing.\n\n"
            "## 2. Cisco Catalyst SD-WAN (300-415 ENSDWI)\n"
            "- **Orchestration Plane (Catalyst SD-WAN Validator / vBond)**: Authenticates controllers/edges via X.509 certificates, "
            "performs NAT traversal (STUN), and distributes Manager/Controller lists.\n"
            "- **Management Plane (Catalyst SD-WAN Manager / vManage)**: Centralized GUI, REST API, Feature/Device Templates, Config Groups.\n"
            "- **Control Plane (Catalyst SD-WAN Controller / vSmart)**: Runs **OMP (Overlay Management Protocol)** over persistent "
            "DTLS/TLS tunnels to distribute OMP routes, **TLOCs** `(System IP, Color, Encapsulation)`, and **Service** routes, plus centralized policies.\n"
            "- **Data Plane (Catalyst 8000v / cEdge)**: Builds full-mesh IPsec/GRE tunnels using symmetric keys exchanged via OMP "
            "(no IKEv2 negotiation between WAN edges!), monitors loss/latency/jitter with **BFD** (App-Aware Routing)."
        ),
        "code_example": (
            "! IOS-XE Catalyst SD-WAN (cEdge) — Control & OMP Verification\n"
            "show sdwan control connections\n"
            "show sdwan omp peers\n"
            "show sdwan omp routes\n"
            "show sdwan omp tlocs\n"
            "show sdwan bfd sessions\n"
            "show sdwan policy from-vsmart\n"
            "! SD-Access Border/Edge LISP Verification\n"
            "show lisp instance-id 4099 ipv4 map-cache\n"
            "show cts role-based permissions"
        ),
        "exam_callout": (
            "SD-WAN Core Concept: WAN Edges do NOT run IKE/IKEv2 with each other to build data-plane IPsec tunnels! "
            "Instead, each edge advertises its IPsec SA symmetric encryption keys inside OMP TLOC updates to the Controller (vSmart)."
        ),
        "checkpoint_q": "What three components uniquely identify a Cisco SD-WAN TLOC?",
        "checkpoint_a": "System IP (loopback-like persistent router ID), Color (transport type such as `mpls` or `biz-internet`), and Encapsulation (`ipsec` or `gre`).",
    },
    {
        "id": "L06",
        "domain_id": "T1",
        "track": "Enterprise",
        "chapter_num": 6,
        "title": "Enterprise Cloud Connectivity (ENCC 300-440) & Network Assurance (ENNA 300-445)",
        "reading_min": 20,
        "diagram_type": "BGP_BEST_PATH",
        "content_md": (
            "## 1. Cloud Connectivity Architecture (300-440 ENCC)\n"
            "Modern enterprise networks extend SD-WAN and IPsec/BGP directly into AWS, Azure, and Google Cloud:\n"
            "- **Private Direct Circuits**: AWS Direct Connect (VIFs: Private, Transit, Public), Azure ExpressRoute (Private vs Microsoft peering), "
            "Google Cloud Interconnect (Dedicated vs Partner).\n"
            "- **Cloud OnRamp for MultiCloud**: Automates deployment of Catalyst 8000v Virtual Edges inside AWS Transit Gateway (TGW Connect), "
            "Azure Virtual WAN (vWAN Hub), and Google Cloud Network Connectivity Center (NCC).\n"
            "- **IPsec MTU & MSS Clamping**: Cloud VPN gateways typically enforce `1400`-byte outer MTU; configure `ip tcp adjust-mss 1360` "
            "and `ip mtu 1400` on Tunnel interfaces to eliminate Path MTU Discovery black holes.\n\n"
            "## 2. Enterprise Network Assurance (300-445 ENNA)\n"
            "- **Cisco ThousandEyes**: Uses **Cloud Agents** (global ISP visibility), **Enterprise Agents** (on-prem / Catalyst 9300 App Hosting), "
            "and **Endpoint Agents** (user laptops) to run synthetic BGP Route Visualization, Path Visualization (hop-by-hop loss/latency/DSCP), "
            "HTTP Server, Page Load, and Transaction tests.\n"
            "- **Catalyst Center Assurance & Model-Driven Telemetry (MDT)**: Streams YANG-modeled telemetry via gRPC/gNMI (`dial-out` or `dial-in`) "
            "replacing polling-heavy SNMP, correlated with NetFlow/IPFIX and Syslog for AI-driven baselining."
        ),
        "code_example": (
            "! IOS-XE Model-Driven Telemetry (MDT) Dial-Out Subscription\n"
            "telemetry ietf subscription 101\n"
            " encoding encode-kvgpb\n"
            " filter xpath /interfaces-ios-xe-oper:interfaces/interface/statistics\n"
            " source-vrf Mgmt-vrf\n"
            " stream yang-push\n"
            " update-policy periodic 1000\n"
            " receiver ip address 10.100.50.20 57500 protocol grpc-tcp"
        ),
        "exam_callout": (
            "ENNA 300-445 Distinction: ThousandEyes Enterprise Agents monitor internal-to-SaaS and branch-to-DC paths, "
            "Cloud Agents monitor external-to-public targets from global ISPs, and Endpoint Agents capture Wi-Fi/local-LAN "
            "browser experience directly from remote worker workstations."
        ),
        "checkpoint_q": "In IOS-XE `telemetry ietf subscription`, what unit does `update-policy periodic 1000` represent?",
        "checkpoint_a": "Centiseconds (hundredths of a second), so `1000` equals a 10-second periodic telemetry push interval.",
    },
    {
        "id": "L07",
        "domain_id": "T2",
        "track": "Wireless",
        "chapter_num": 7,
        "title": "WLCOR v1.0 RF Fundamentals & IEEE 802.11ax/be (Wi-Fi 6E & Wi-Fi 7)",
        "reading_min": 25,
        "diagram_type": "WIFI_6E_7_ROAMING",
        "content_md": (
            "## 1. Relaunched CCNP Wireless (`350-101 WLCOR`, March 19, 2026)\n"
            "WLCOR v1.0 restores Wireless as a full standalone CCNP track with 7 weighted domains: "
            "**RF Fundamentals (15%)**, **802.11 Standards (10%)**, **Implementation (10%)**, **Operations (20%)**, "
            "**Client Connectivity (20%)**, **Monitoring (15%)**, and **Automation & AI (10%)**.\n\n"
            "## 2. RF Mathematics: Rule of 3s and 10s, EIRP & Fresnel Zone\n"
            "- **dBm & Rule of 3s/10s**: `0 dBm = 1 mW`. `+3 dB` doubles power (`×2`), `-3 dB` halves (`÷2`), "
            "`+10 dB` multiplies by `10`, `-10 dB` divides by `10`.\n"
            "- **EIRP**: `EIRP (dBm) = Tx Power (dBm) - Cable/Connector Loss (dB) + Antenna Gain (dBi)`.\n"
            "- **SNR & RSSI**: Voice/real-time Wi-Fi requires `RSSI >= -67 dBm`, `SNR >= 25 dB`, and `15–20%` cell overlap.\n"
            "- **Fresnel Zone**: Keep at least **60% of the first Fresnel zone** clear of obstructions on outdoor PtP bridges.\n\n"
            "## 3. Wi-Fi 6E (6 GHz) & Wi-Fi 7 (IEEE 802.11be) Breakthroughs\n"
            "- **6 GHz Spectrum (5925–7125 MHz)**: Up to 1200 MHz (59 × 20 MHz channels in US). Uses **15 Preferred Scanning Channels (PSCs)** "
            "starting at Ch 5, then every 4th channel (`5, 21, 37, 53, 69, ...`) + Reduced Neighbor Reports (RNR) on 2.4/5 GHz.\n"
            "- **Power Classes**: **LPI** (Low Power Indoor, no AFC), **SP** (Standard Power, requires **AFC** Automated Frequency Coordination "
            "database for outdoor/high-EIRP protection of 6 GHz incumbents), **VLP** (Very Low Power).\n"
            "- **Wi-Fi 7 (802.11be)**: Introduces **320 MHz channels**, **4096-QAM (4K-QAM)**, **Multi-Link Operation (MLO)** "
            "(simultaneous 5 GHz + 6 GHz aggregation/failover), and **Multi-RU Preamble Puncturing**."
        ),
        "code_example": (
            "! Catalyst 9800 IOS-XE WLC — 6 GHz RF Profile & Wi-Fi 6E/7 Verification\n"
            "ap dot11 6ghz rf-profile CORP-6GHZ-HIGH\n"
            " tx-power-min 8\n"
            " tx-power-max 17\n"
            " channel width 80\n"
            " channel psc-only\n"
            " no shutdown\n"
            "! Verification Commands\n"
            "show ap dot11 6ghz summary\n"
            "show ap dot11 6ghz channel\n"
            "show wireless stats ap dot11 6ghz"
        ),
        "exam_callout": (
            "WLCOR 2026 Mandatory Security Rule: On the 6 GHz band, Open (unencrypted) and WPA2-PSK/Enterprise are "
            "strictly FORBIDDEN by the Wi-Fi Alliance / IEEE 802.11ax spec. Every 6 GHz WLAN MUST use **WPA3 (SAE/Enterprise)** "
            "or **OWE (Enhanced Open)** with **PMF (802.11w) Required**."
        ),
        "checkpoint_q": "If an AP transmits at 17 dBm (50 mW) through a cable with 2 dB loss into a 5 dBi antenna, what is the EIRP in dBm and mW?",
        "checkpoint_a": "EIRP = 17 dBm - 2 dB + 5 dBi = 20 dBm, which equals 100 mW (0 dBm = 1 mW; +10 dB = 10 mW; +20 dB = 100 mW).",
    },
    {
        "id": "L08",
        "domain_id": "T2",
        "track": "Wireless",
        "chapter_num": 8,
        "title": "Catalyst 9800 WLC Tag Architecture, FlexConnect, Roaming (802.11r/k/v) & AI RRM",
        "reading_min": 24,
        "diagram_type": "WIFI_6E_7_ROAMING",
        "content_md": (
            "## 1. Catalyst 9800 IOS-XE Configuration Model (Three-Tag Architecture)\n"
            "Unlike legacy AireOS AP Groups, Catalyst 9800 decouples wireless configuration into **3 Tags** assigned per AP:\n"
            "1. **Policy Tag**: Maps `WLAN Profile` (SSID/L2 security) ↔ `Policy Profile` (VLAN, QoS, Central vs Local Switching, AAA override).\n"
            "2. **Site Tag**: Maps `AP Join Profile` (CAPWAP timers, SSH/NTP, UDP 5246/5247) + `Flex Profile` (for remote FlexConnect sites; "
            "disable `local-site` to turn an AP into FlexConnect mode!).\n"
            "3. **RF Tag**: Maps 2.4 GHz, 5 GHz, and 6 GHz `RF Profiles` (DCA, TPC, RxSOP, coverage hole detection).\n\n"
            "## 2. CAPWAP Tunneling & Fast Roaming\n"
            "- **CAPWAP Control**: **UDP 5246** (always DTLS-encrypted).\n"
            "- **CAPWAP Data**: **UDP 5247** (cleartext by default unless Data DTLS license/config is enabled).\n"
            "- **Fast Roaming Standards**: **802.11r (FT)** cuts 802.1X re-auth from ~150 ms to <50 ms via PMK-R0/R1 hierarchy; "
            "**802.11k** provides Neighbor Reports; **802.11v (BSS Transition Management)** lets the WLC steer clients to better APs.\n"
            "- **Mobility**: Layer 2 intra-controller vs **Layer 3 inter-controller (Anchor/Foreign)** tunneling via CAPWAP/EoIP.\n\n"
            "## 3. WLCOR Automation & AI-Enhanced RRM (10% Domain)\n"
            "Catalyst Center **AI-Enhanced RRM** streams telemetry from 9800 WLCs to cloud analytics, optimizing channel widths, "
            "busy-hour power levels, and automated **RRM Zero Wait DFS** without disrupting active voice/video calls."
        ),
        "code_example": (
            "! Catalyst 9800 — Policy Tag + Site Tag (FlexConnect) + 802.11r\n"
            "wlan CORP-WIFI 10 CORP-WIFI\n"
            " security dot1x authentication-list ISE-DOT1X\n"
            " security ft\n"
            " security ft over-the-ds\n"
            " no shutdown\n"
            "wireless profile policy CORP-FLEX-POL\n"
            " no central switching\n"
            " no central dhcp\n"
            " vlan 120\n"
            " no shutdown\n"
            "wireless tag policy HQ-POL-TAG\n"
            " wlan CORP-WIFI policy CORP-FLEX-POL\n"
            "wireless tag site BRANCH-SITE-TAG\n"
            " ap-profile BRANCH-JOIN\n"
            " flex-profile BRANCH-FLEX\n"
            " no local-site"
        ),
        "exam_callout": (
            "Catalyst 9800 Gotcha: Removing `local-site` (`no local-site`) inside a **Site Tag** is what places APs "
            "into FlexConnect mode. If you leave `local-site` enabled, APs stay in Local Mode even if you attach a Flex Profile!"
        ),
        "checkpoint_q": "Which CAPWAP UDP ports are used for Control vs Data, and which one is DTLS-encrypted by default?",
        "checkpoint_a": "CAPWAP Control uses UDP 5246 (DTLS-encrypted by default), and CAPWAP Data uses UDP 5247 (unencrypted by default unless Data DTLS is explicitly configured).",
    },
    {
        "id": "L09",
        "domain_id": "T3",
        "track": "Automation",
        "chapter_num": 9,
        "title": "AUTOCOR v2.0 Model-Driven Programmability: YANG, NETCONF, RESTCONF & gNMI",
        "reading_min": 24,
        "diagram_type": "SD_ACCESS",
        "content_md": (
            "## 1. CCNP Automation (`350-901 AUTOCOR v2.0`, Feb 3, 2026)\n"
            "On **February 3, 2026**, Cisco retired the *DevNet Professional* brand and launched **CCNP Automation** "
            "anchored by `350-901 AUTOCOR v2.0` (replacing `350-901 DEVCOR v1.1`). Key changes: deeper Infrastructure as Code "
            "(Ansible/Terraform), multi-vendor YANG/gNMI streaming, and a brand-new **20% AI in Automation** domain.\n\n"
            "## 2. YANG Data Modeling (RFC 7950)\n"
            "YANG models define configuration (`config true`) and operational state (`config false`) trees across three flavors: "
            "**Native** (`Cisco-IOS-XE-native`), **IETF** (`ietf-interfaces`), and **OpenConfig** (`openconfig-interfaces`).\n\n"
            "## 3. NETCONF vs RESTCONF vs gNMI Protocol Comparison\n"
            "- **NETCONF (RFC 6241)**: Runs over **SSH TCP/830**, XML-only encoding, supports multiple datastores "
            "(`candidate`, `running`, `startup`), atomic transactions (`<lock>`, `<edit-config>`, `<commit>`, `<discard-changes>`).\n"
            "- **RESTCONF (RFC 8040)**: Runs over **HTTPS TCP/443**, supports **BOTH JSON AND XML** "
            "(`application/yang-data+json` or `application/yang-data+xml`), stateless HTTP verbs: `GET`, `POST` (create), "
            "`PUT` (replace/create), `PATCH` (merge/partial update), `DELETE`. No candidate datastore lock!\n"
            "- **gNMI (gRPC Network Management Interface)**: Runs over **HTTP/2 + TLS (gRPC)** with **Protocol Buffers (Protobuf)** "
            "binary encoding for high-frequency `Subscribe` streaming telemetry plus `Get`/`Set` config."
        ),
        "code_example": (
            "# RESTCONF PATCH (RFC 8040) — Update IOS-XE Interface Description in JSON\n"
            "import requests\n"
            "url = 'https://10.10.1.1/restconf/data/ietf-interfaces:interfaces/interface=Loopback99'\n"
            "headers = {\n"
            "    'Accept': 'application/yang-data+json',\n"
            "    'Content-Type': 'application/yang-data+json',\n"
            "}\n"
            "payload = {\n"
            "    'ietf-interfaces:interface': {\n"
            "        'name': 'Loopback99',\n"
            "        'description': 'Managed by AUTOCOR v2.0',\n"
            "        'type': 'iana-if-type:softwareLoopback',\n"
            "        'enabled': True,\n"
            "    }\n"
            "}\n"
            "resp = requests.put(url, headers=headers, json=payload, auth=('admin', 'Secret!'), verify=True)\n"
            "print(resp.status_code)  # 201 Created or 204 No Content"
        ),
        "exam_callout": (
            "Classic Trap: Many unofficial study guides wrongly state 'RESTCONF uses JSON only'. "
            "Per RFC 8040 Section 5.2, RESTCONF supports BOTH `application/yang-data+json` AND `application/yang-data+xml`! "
            "Only NETCONF is XML-only."
        ),
        "checkpoint_q": "What is the key behavioral difference between HTTP PUT and HTTP PATCH in RESTCONF?",
        "checkpoint_a": "PUT completely replaces (or creates) the target YANG resource—omitted child leaves are removed—whereas PATCH merges only the specified fields without overwriting unspecified attributes.",
    },
    {
        "id": "L10",
        "domain_id": "T3",
        "track": "Automation",
        "chapter_num": 10,
        "title": "AUTOCOR v2.0 IaC (Ansible, Terraform, pyATS) & AI in Network Automation (20%)",
        "reading_min": 25,
        "diagram_type": "SD_ACCESS",
        "content_md": (
            "## 1. Ansible vs Terraform for Cisco Infrastructure as Code\n"
            "- **Ansible (Agentless Procedural/Desired-State Playbooks)**: Uses `cisco.ios`, `cisco.nxos`, `cisco.aci`, and "
            "`cisco.meraki` collections over `ansible.netcommon.network_cli` or `httpapi`. Enforces **idempotency** via "
            "`state: merged | replaced | overridden | deleted` resource modules.\n"
            "- **Terraform (Declarative Stateful IaC)**: Maintains `terraform.tfstate` (store remotely with state locking in S3/GCS/Consul) "
            "and drives Cisco ACI (`CiscoDevNet/aci`), Nexus Dashboard (`CiscoDevNet/ndfc`), Catalyst Center, and Meraki providers "
            "via `init` → `plan` → `apply` → `destroy`.\n"
            "- **Cisco pyATS / Genie**: Automated network test & validation framework—`genie learn ospf` captures structured JSON snapshots "
            "before/after a change and `genie diff` verifies zero regressions in CI/CD pipelines.\n\n"
            "## 2. AI in Network Automation (New 20% Domain in AUTOCOR v2.0)\n"
            "- **AIOps & Anomaly Detection**: Streaming gNMI telemetry feeds unsupervised ML baselines to detect micro-bursts, "
            "BGP route leaks, and optical DOM degradation before threshold alarms fire.\n"
            "- **LLM-Assisted NetOps with Guardrails**: Using Retrieval-Augmented Generation (RAG) grounded on internal golden configs "
            "and Cisco YANG schemas to draft Ansible/Terraform/CLI changes—NEVER pushing unvalidated LLM output directly to production! "
            "Always enforce **human-in-the-loop (HITL)** approval, **batfish / pyATS pre-flight validation**, **GitOps PR reviews**, "
            "and automated rollback on post-change test failure.\n"
            "- **MCP & Agentic Tooling**: Exposing read-only telemetry tools (`get_bgp_summary`, `get_interface_errors`) with least-privilege "
            "RBAC so AI agents diagnose incidents safely without uncontrolled write access."
        ),
        "code_example": (
            "# Ansible Playbook — Idempotent IOS-XE VLAN & OSPF Resource Modules\n"
            "- name: Enforce Golden Campus Config\n"
            "  hosts: ios_switches\n"
            "  gather_facts: false\n"
            "  tasks:\n"
            "    - name: Replace VLAN configuration idempotently\n"
            "      cisco.ios.ios_vlans:\n"
            "        config:\n"
            "          - vlan_id: 100\n"
            "            name: PROD_APP\n"
            "        state: merged\n"
            "    - name: Verify zero OSPF neighbor regression via pyATS\n"
            "      ansible.builtin.command: pyats run job verify_ospf_job.py\n"
            "      delegate_to: localhost"
        ),
        "exam_callout": (
            "AUTOCOR v2.0 AI Governance Rule: When an exam scenario asks how to safely deploy AI-generated network configs, "
            "always choose a CI/CD pipeline with **dry-run/plan verification (`terraform plan`, `--check`, pyATS/Batfish)** "
            "and **human approval / canary rollout**, never direct autonomous writes to core routers."
        ),
        "checkpoint_q": "In Ansible `cisco.ios` resource modules, what is the difference between `state: replaced` and `state: overridden`?",
        "checkpoint_a": "`replaced` replaces configuration ONLY for the specific resources listed in the task, whereas `overridden` replaces listed resources AND deletes all unlisted instances of that resource type on the device.",
    },
    {
        "id": "L11",
        "domain_id": "T4",
        "track": "Security",
        "chapter_num": 11,
        "title": "SCOR & SISE (300-715): 802.1X, MAB, EAP-TLS, Cisco ISE Personas & TrustSec",
        "reading_min": 25,
        "diagram_type": "EAP_8021X",
        "content_md": (
            "## 1. IEEE 802.1X Architecture & EAP Methods\n"
            "- **Three Roles**: **Supplicant** (endpoint client), **Authenticator** (Catalyst switch / WLC 9800 speaking EAPoL to client "
            "and RADIUS UDP 1812/1813 to server), and **Authentication Server** (Cisco ISE).\n"
            "- **EAP Methods**: **EAP-TLS** (strongest—mutual X.509 certificates, no password), **PEAP-MSCHAPv2** (server cert + inner password), "
            "**EAP-FAST** (PAC tunnel), **EAP-TEAP** (RFC 7170—modern successor to EAP-FAST supporting machine + user chaining in one tunnel).\n"
            "- **Host Modes**: `single-host`, `multi-host` (insecure—1 auth opens port for all), `multi-domain` (1 voice + 1 data MAC), "
            "`multi-auth` (multiple data + 1 voice MACs, each authenticated individually).\n"
            "- **Deployment Modes**: **Monitor Mode** (`authentication open`), **Low-Impact Mode** (pre-auth ACL allows DHCP/DNS/AD), "
            "**Closed Mode** (strictly EAPoL only until authenticated).\n\n"
            "## 2. Cisco ISE Distributed Personas & CoA\n"
            "- **PAN** (Policy Administration Node, active/standby), **MnT** (Monitoring & Troubleshooting), **PSN** (Policy Services Node — "
            "handles RADIUS/TACACS+/Guest/Posture), and **pxGrid** (shares context/SGTs with FTD/Stealthwatch/Third-party SIEM).\n"
            "- **RADIUS CoA (RFC 5176, UDP 1700 or 3799)**: Allows ISE PSN to dynamically bounce a port, re-authenticate, or push a new "
            "dACL/SGT after posture compliance or threat containment."
        ),
        "code_example": (
            "! IOS-XE IBNS 2.0 (C3PL) 802.1X + MAB + RADIUS CoA\n"
            "aaa new-model\n"
            "aaa server radius dynamic-author\n"
            " client 10.50.1.10 server-key C1scoCoA#26\n"
            "radius server ISE-PSN1\n"
            " address ipv4 10.50.1.10 auth-port 1812 acct-port 1813\n"
            " key C1scoRad#26\n"
            "interface GigabitEthernet1/0/10\n"
            " switchport mode access\n"
            " authentication host-mode multi-domain\n"
            " access-session port-control auto\n"
            " dot1x pae authenticator\n"
            " mab\n"
            " service-policy type control subscriber DOT1X_MAB_POLICY"
        ),
        "exam_callout": (
            "SISE / SCOR Trap: TACACS+ (TCP 49) encrypts the ENTIRE packet payload (after the 12-byte header) and separates "
            "Authentication, Authorization, and Accounting—ideal for **Device Administration**. RADIUS (UDP 1812/1813) encrypts "
            "ONLY the user password attribute and combines Auth+Authz—ideal for **Network Access (802.1X/MAB/VPN)**."
        ),
        "checkpoint_q": "Which Cisco ISE persona processes live RADIUS authentication requests and sends CoA packets to switches?",
        "checkpoint_a": "The Policy Services Node (PSN). The PAN handles configuration/policy administration, and MnT handles logging/reporting.",
    },
    {
        "id": "L12",
        "domain_id": "T4",
        "track": "Security",
        "chapter_num": 12,
        "title": "SNCF (300-710) Secure Firewall FTD, SVPN (300-730) & Zero Trust (SCAZT 300-740)",
        "reading_min": 24,
        "diagram_type": "EAP_8021X",
        "content_md": (
            "## 1. Cisco Secure Firewall (FTD) Packet Processing Pipeline (Lina → Snort 3)\n"
            "FTD merges ASA's stateful **Lina** engine with **Snort 3** NGIPS:\n"
            "1. **Lina Ingress**: Security Intelligence (IP/URL/DNS blocklists), Pre-filter Policy (`Fastpath` bypasses Snort; `Analyze` continues), "
            "NAT, Routing, L3/L4 Access Control.\n"
            "2. **Snort 3 Inspection**: TLS Decryption, AppID, File & Malware (AMP), Intrusion Policy (IPS), URL Filtering.\n"
            "3. **Lina Egress**: QoS, VPN Encryption, Egress Interface.\n\n"
            "## 2. Secure VPNs (300-730 SVPN): IKEv2, FlexVPN & GETVPN\n"
            "- **IKEv2 (RFC 7296)**: Replaces IKEv1 Main/Aggressive + Quick Mode with just **4 messages** (`IKE_SA_INIT` ×2 + `IKE_AUTH` ×2), "
            "supports asymmetric auth (e.g., RSA cert on hub, EAP/PSK on client), native NAT-T (UDP 4500), and MOBIKE.\n"
            "- **FlexVPN**: Cisco's unified IKEv2 framework using Virtual Template/Tunnel interfaces (SVTI/DVTI) supporting site-to-site, hub-and-spoke, "
            "and AnyConnect/Secure Client IKEv2.\n"
            "- **GETVPN**: Tunnel-less IPsec for private MPLS WANs using GDOI (UDP 848) Key Servers to distribute shared KEK/TEK keys—preserves original IP header for native multicast.\n\n"
            "## 3. Zero Trust & SSE (300-740 SCAZT)\n"
            "Cisco Secure Access (SSE) unifies **ZTNA** (clientless & client-based least-privilege app access), **SWG**, **CASB**, "
            "**FWaaS**, and **Duo** continuous MFA + device posture verification."
        ),
        "code_example": (
            "! IOS-XE FlexVPN / IKEv2 Site-to-Site with AES-GCM-256\n"
            "crypto ikev2 proposal IKE2-PROP\n"
            " encryption aes-gcm-256\n"
            " prf sha512\n"
            " group 20\n"
            "crypto ikev2 policy IKE2-POL\n"
            " proposal IKE2-PROP\n"
            "crypto ipsec transform-set TS-GCM esp-gcm 256\n"
            " mode tunnel\n"
            "crypto ipsec profile FLEX-PROF\n"
            " set transform-set TS-GCM\n"
            " set ikev2-profile IKE2-PEER\n"
            "interface Tunnel10\n"
            " tunnel mode ipsec ipv4\n"
            " tunnel protection ipsec profile FLEX-PROF"
        ),
        "exam_callout": (
            "SNCF / FTD Trap: In an FTD Prefilter Policy, an action of **Fastpath** completely bypasses Snort 3 inspection "
            "(no IPS, no Malware, no URL filtering), whereas **Trust** in an Access Control Policy still passes initial packets "
            "through Snort for AppID/TLS classification before trusting the flow."
        ),
        "checkpoint_q": "Why does AES-GCM in an `ikev2 proposal` NOT require configuring a separate `integrity` hash algorithm?",
        "checkpoint_a": "AES-GCM is an Authenticated Encryption with Associated Data (AEAD) cipher that provides both confidentiality and integrity natively; only a PRF (`prf sha256|sha512`) and DH group are needed alongside it.",
    },
    {
        "id": "L13",
        "domain_id": "T5",
        "track": "Data Center",
        "chapter_num": 13,
        "title": "DCCOR (350-601): Nexus NX-OS vPC, VXLAN BGP EVPN & Distributed Anycast Gateway",
        "reading_min": 28,
        "diagram_type": "VXLAN_EVPN",
        "content_md": (
            "## 1. Nexus Virtual PortChannel (vPC) Internals\n"
            "vPC pairs two Nexus switches to appear as a single L2 logical switch to downstream devices:\n"
            "- **vPC Peer-Keepalive Link**: Out-of-band L3 heartbeat (**UDP 3200**) detecting dual-active (split-brain) failures—carries NO data traffic.\n"
            "- **vPC Peer-Link**: High-speed 10G/40G/100G port-channel synchronizing MAC/ARP/IGMP tables via CFS (Cisco Fabric Services) and carrying orphan-port traffic.\n"
            "- **vPC Loop Avoidance Rule**: Frames arriving across the Peer-Link CANNOT be forwarded out any vPC member port (unless the member port is an orphan port or local link failed).\n"
            "- **Type-1 vs Type-2 Consistency Checks**: Type-1 mismatches (e.g., STP mode, native VLAN) suspend vPC ports; Type-2 mismatches log warnings only.\n\n"
            "## 2. VXLAN BGP EVPN (RFC 7348 / RFC 8365)\n"
            "- **Data Plane**: Encapsulates L2 Ethernet frames inside **UDP 4789** with a **24-bit VNI** (up to 16M segments). "
            "Requires `mtu 9216` across spine-leaf underlay links (+50 bytes overhead).\n"
            "- **Control Plane (MP-BGP EVPN)**: Eliminates flood-and-learn via 5 EVPN Route Types:\n"
            "  - **Type 1**: Ethernet Auto-Discovery (vPC/ESI fast convergence)\n"
            "  - **Type 2**: MAC / MAC+IP Advertisement (host reachability + ARP suppression)\n"
            "  - **Type 3**: Inclusive Multicast Ethernet Tag (IMET — Ingress Replication BUM list)\n"
            "  - **Type 4**: Ethernet Segment (DF election for multihoming)\n"
            "  - **Type 5**: IP Prefix Route (inter-VXLAN/external L3 routing)\n"
            "- **Symmetric IRB**: Every leaf hosts an identical **Anycast Gateway MAC** (`fabric forwarding anycast-gateway-mac`) and "
            "routes L3 traffic across a dedicated **L3 VNI** per tenant VRF."
        ),
        "code_example": (
            "! Cisco Nexus 9000 NX-OS — VXLAN BGP EVPN Symmetric IRB Leaf\n"
            "feature nv overlay\n"
            "feature vn-segment-vlan-based\n"
            "feature bgp\n"
            "nv overlay evpn\n"
            "fabric forwarding anycast-gateway-mac 0000.2222.3333\n"
            "vlan 10\n"
            " vn-segment 10010\n"
            "vlan 999\n"
            " vn-segment 50999\n"
            "vrf context TENANT-A\n"
            " vni 50999\n"
            " rd auto\n"
            " address-family ipv4 unicast\n"
            "  route-target both auto\n"
            "  route-target both auto evpn\n"
            "interface nve1\n"
            " no shutdown\n"
            " host-reachability protocol bgp\n"
            " source-interface loopback1\n"
            " member vni 10010\n"
            "  suppress-arp\n"
            "  mcast-group 239.1.1.10\n"
            " member vni 50999 associate-vrf"
        ),
        "exam_callout": (
            "DCCOR/DCIT Trap: On Nexus vPC with VXLAN EVPN, you MUST configure a **secondary IP address** on the NVE "
            "source loopback (`loopback1`) that is **identical on both vPC peers** to serve as the shared Anycast VTEP IP!"
        ),
        "checkpoint_q": "Which EVPN Route Type advertises external IP subnets (e.g., `/24` prefixes) across a VXLAN fabric?",
        "checkpoint_a": "EVPN Route Type 5 (IP Prefix Route). Route Type 2 advertises host MAC and MAC+IP (`/32` or `/128`) bindings.",
    },
    {
        "id": "L14",
        "domain_id": "T5",
        "track": "Data Center",
        "chapter_num": 14,
        "title": "DCACI (300-620) Cisco ACI Policy Model & Storage Networking (FC/FCoE/UCS)",
        "reading_min": 24,
        "diagram_type": "VXLAN_EVPN",
        "content_md": (
            "## 1. Cisco ACI Logical vs Physical Policy Model\n"
            "- **Hardware**: Spine-Leaf Clos fabric managed by a cluster of **APIC** controllers (control plane uses IS-IS underlay, "
            "**COOP** database on spines for endpoint-to-VTEP mapping, and MP-BGP for external routes).\n"
            "- **Logical Hierarchy**: `Tenant` → `VRF` (L3 isolation) → `Bridge Domain (BD)` (L2 flood domain & pervasive SVI gateway) "
            "→ `Application Profile` → `Endpoint Group (EPG)`.\n"
            "- **Zero-Trust Contracts**: Communication between two EPGs is **denied by default** (unless VRF is `unenforced`). "
            "A **Provider EPG** exposes a **Contract** (Subject → Filter) consumed by a **Consumer EPG**. "
            "Intra-EPG traffic is permitted unless **EPG Isolation** is enabled.\n"
            "- **Access Policies**: `VLAN Pool` → `Physical/VMM Domain` → `AAEP` (Attachable Access Entity Profile) → `Interface Policy Group` "
            "→ `Interface Profile` → `Switch Profile`.\n\n"
            "## 2. SAN Fabrics (Fibre Channel, NPV/NPIV & FCoE) & Cisco UCS\n"
            "- **FC Login Sequence**: `FLOGI` (F_Port login, assigns 24-bit FCID) → `PLOGI` (Port login to Name Server `0xFFFFFC` / target) "
            "→ `PRLI` (Process login for SCSI/NVMe-oF).\n"
            "- **NPV vs NPIV**: Edge switch runs **NPV** (no local Domain ID consumed; uplinks are NP_Ports); upstream core switch enables "
            "**NPIV** to issue multiple FCIDs on a single F_Port.\n"
            "- **Cisco UCS Intersight**: Stateless compute via **Server Profiles** (UUID, MAC/WWN pools, BIOS/firmware policies) on UCS X-Series."
        ),
        "code_example": (
            "! NX-OS MDS / Nexus SAN — Enable NPIV, VSAN & Enhanced Zoning\n"
            "feature fcoe\n"
            "feature npiv\n"
            "vsan database\n"
            " vsan 100 name SAN-A\n"
            " vsan 100 interface fc1/1\n"
            "zone mode enhanced vsan 100\n"
            "device-alias database\n"
            " device-alias name ESXI01_HBA1 pwwn 20:00:00:25:b5:00:00:01\n"
            "device-alias commit\n"
            "! ACI Leaf CLI Verification\n"
            "show endpoint\n"
            "show zoning-rule scope 2621440"
        ),
        "exam_callout": (
            "DCACI 300-620 Trap: In Cisco ACI, a **Bridge Domain (BD)** is NOT a VLAN! A BD is a container for subnets/flooding "
            "that maps to a Fabric VXLAN VNI, while an **EPG** encapsulates external 802.1Q VLANs (which only have local significance per leaf/port)."
        ),
        "checkpoint_q": "What protocol updates Cisco ACI Spine nodes with all endpoint MAC/IP-to-Leaf VTEP mappings?",
        "checkpoint_a": "COOP (Council of Oracle Protocol) runs between ACI Leaf switches and Spine proxy databases.",
    },
    {
        "id": "L15",
        "domain_id": "T5",
        "track": "Data Center",
        "chapter_num": 15,
        "title": "DCAI (300-640, GA Feb 2026): Lossless AI Fabrics — RoCEv2, PFC, ECN & DCQCN",
        "reading_min": 26,
        "diagram_type": "VXLAN_EVPN",
        "content_md": (
            "## 1. Cisco 300-640 DCAI (GA February 2026) Architecture\n"
            "AI training clusters (NVIDIA H100/H200/B200 GPUs on UCS X-Series / Cisco AI PODs) generate massive **all-reduce / all-to-all** "
            "collective communication bursts over **RDMA over Converged Ethernet v2 (RoCEv2, UDP 4791)**. Even a `0.1%` packet drop causes "
            "catastrophic RoCEv2 go-back-N retransmissions and stalls GPU job completion time (JCT).\n\n"
            "## 2. Lossless Ethernet Stack: PFC + ECN + DCQCN\n"
            "- **Priority Flow Control (PFC, IEEE 802.1Qbb)**: Pauses a single CoS queue (typically **CoS 3 / DSCP 26 AF31** for RoCEv2) "
            "hop-by-hop when switch ingress buffer reaches `XOFF`, resuming at `XON`—eliminating buffer tail drops without pausing control traffic.\n"
            "- **Explicit Congestion Notification (ECN, RFC 3168)**: Before PFC triggers, Nexus switches mark the IP header ECN bits "
            "`11` (**CE — Congestion Experienced**) on ECT-capable packets (`10`/`01`) via WRED thresholds.\n"
            "- **DCQCN (Data Center QCN)**: Closed-loop congestion control for RoCEv2—when the destination NIC receives an ECN CE-marked packet, "
            "it sends a **CNP (Congestion Notification Packet)** back to the sender NIC to smoothly throttle transmission rate.\n"
            "- **PFC Watchdog**: Protects against **PFC deadlock / pause storms** caused by a wedged NIC by auto-dropping stalled queues after a timer.\n\n"
            "## 3. Rail-Optimized Clos Topology & Dynamic Load Balancing\n"
            "Multi-GPU nodes connect GPU `k` of every server to **Rail `k` leaf** for single-hop collective traffic. Because AI flows are "
            "long-lived high-entropy **elephant flows**, traditional 5-tuple ECMP hash polarization causes congestion; Nexus 9000 AI switches "
            "(Silicon One / Cloud Scale) deploy **Dynamic Load Balancing (DLB)**, flowlet switching, and **Nexus Dashboard Insights (NDI)** "
            "micro-burst/PFC/ECN telemetry."
        ),
        "code_example": (
            "! Cisco Nexus 9000 NX-OS (DCAI 300-640) — Lossless RoCEv2 PFC + ECN + PFC Watchdog\n"
            "class-map type qos match-all ROCE-CLASS\n"
            " match dscp 26\n"
            "policy-map type qos ROCE-QOS\n"
            " class ROCE-CLASS\n"
            "  set qos-group 3\n"
            "class-map type network-qos ROCE-NQ\n"
            " match qos-group 3\n"
            "policy-map type network-qos ROCE-NQ-POL\n"
            " class type network-qos ROCE-NQ\n"
            "  pause pfc-cos 3\n"
            "  mtu 9216\n"
            "policy-map type queuing ROCE-ECN-OUT\n"
            " class type queuing c-out-8q-q3\n"
            "  random-detect minimum-threshold 150 kbytes maximum-threshold 1500 kbytes drop-probability 7 weight 0 ecn\n"
            "priority-flow-control watch-dog interval on\n"
            "priority-flow-control watch-dog-interval 100"
        ),
        "exam_callout": (
            "DCAI 300-640 Golden Rule: **ECN MUST trigger BEFORE PFC**! ECN proactively slows the sender via DCQCN CNP packets; "
            "PFC is only the last-resort safety net against micro-burst drops. Setting ECN thresholds higher than PFC XOFF breaks DCQCN."
        ),
        "checkpoint_q": "In a RoCEv2 DCQCN AI fabric, which device generates the Congestion Notification Packet (CNP) and what triggers it?",
        "checkpoint_a": "The destination (receiver) RoCEv2 NIC generates the CNP and sends it back to the sender NIC when it receives a packet whose IP ECN field was marked CE (`11`) by a congested switch.",
    },
    {
        "id": "L16",
        "domain_id": "T6",
        "track": "Service Provider",
        "chapter_num": 16,
        "title": "SPCOR (350-501) & SPRI: IOS-XR IS-IS, Segment Routing (SR-MPLS / SRv6) & TI-LFA",
        "reading_min": 26,
        "diagram_type": "MPLS_SR_TE",
        "content_md": (
            "## 1. Cisco IOS-XR Two-Stage Commit & IS-IS Underlay\n"
            "IOS-XR never applies CLI edits immediately—changes stay in a target buffer until `commit` (or `commit confirmed 60` for safe auto-rollback). "
            "Service providers favor **IS-IS** over OSPF for large cores because IS-IS runs natively over L2 (CLNS), scales cleanly with TLV extensibility, "
            "and uses **NET** addresses (e.g., `49.0001.1921.6800.1001.00`).\n\n"
            "## 2. Segment Routing: SR-MPLS (RFC 8660) & SRv6 (RFC 8986)\n"
            "Segment Routing eliminates LDP and RSVP-TE state from core routers via **Source Routing**:\n"
            "- **Prefix-SID (Global)**: Index added to the **SRGB** (Segment Routing Global Block, Cisco default `16000–23999`). "
            "Example: Prefix-SID index `10` → MPLS label `16010` across every router.\n"
            "- **Adjacency-SID (Local)**: Dynamically allocated from the **SRLB** to steer traffic out a specific local interface.\n"
            "- **TI-LFA (Topology-Independent Loop-Free Alternate)**: Computes a guaranteed **<50 ms** post-convergence backup path "
            "for ANY topology (even where classic LFA/RLFA fail) by pushing 1–2 repair SIDs onto the packet.\n"
            "- **SRv6**: Encodes 128-bit SIDs directly in IPv6 destination addresses (Locator:Function:Arguments) using **uSID (Micro-SID)** compression—no MPLS header needed."
        ),
        "code_example": (
            "! Cisco IOS-XR — IS-IS Segment Routing (SR-MPLS) + TI-LFA\n"
            "router isis SP-CORE\n"
            " is-type level-2-only\n"
            " net 49.0001.0100.0000.0001.00\n"
            " address-family ipv4 unicast\n"
            "  metric-style wide\n"
            "  segment-routing mpls\n"
            " !\n"
            " interface Loopback0\n"
            "  passive\n"
            "  address-family ipv4 unicast\n"
            "   prefix-sid index 1\n"
            " !\n"
            " interface GigabitEthernet0/0/0/0\n"
            "  point-to-point\n"
            "  address-family ipv4 unicast\n"
            "   fast-reroute per-prefix\n"
            "   fast-reroute per-prefix ti-lfa\n"
            "commit"
        ),
        "exam_callout": (
            "SPCOR / IOS-XR Exam Requirement: In IOS-XR IS-IS, `metric-style wide` is MANDATORY to carry Segment Routing "
            "Prefix-SID / Adjacency-SID TLVs and MPLS-TE extensions; narrow metrics silently fail to advertise SR TLVs."
        ),
        "checkpoint_q": "Using Cisco's default SRGB (`16000–23999`), what MPLS label corresponds to a Prefix-SID with `index 42`?",
        "checkpoint_a": "Label `16042` (`SRGB base 16000 + index 42 = 16042`).",
    },
    {
        "id": "L17",
        "domain_id": "T6",
        "track": "Service Provider",
        "chapter_num": 17,
        "title": "SPVI (300-515) & SPCNI (300-540): MPLS L3VPN, Inter-AS Options A/B/C & EVPN-VPWS",
        "reading_min": 24,
        "diagram_type": "MPLS_SR_TE",
        "content_md": (
            "## 1. MPLS L3VPN Control & Data Plane (RFC 4364)\n"
            "- **Route Distinguisher (RD, 64-bit)**: Prepended to a customer IPv4 prefix to create a globally unique **96-bit VPNv4 prefix** "
            "so overlapping `10.0.0.0/8` customer spaces never collide in MP-BGP.\n"
            "- **Route Target (RT, 64-bit Extended Community)**: Controls which VRFs **export** and **import** VPNv4 routes (enables full-mesh, hub-and-spoke, and extranets).\n"
            "- **Label Stack**: Outer **Transport Label** (LDP or SR-MPLS Prefix-SID, swapped by P routers, popped by penultimate P router via **PHP**) "
            "+ Inner **VPN Service Label** (allocated by egress PE via MP-BGP, identifies the egress VRF/CE).\n\n"
            "## 2. Inter-AS MPLS L3VPN Options A, B, and C\n"
            "- **Option A (Back-to-Back VRF)**: ASBRs connect via per-customer subinterfaces; highest isolation, lowest scalability.\n"
            "- **Option B (eBGP VPNv4 between ASBRs)**: ASBRs exchange VPNv4 labeled routes (`next-hop-self`); no customer VRFs on ASBRs.\n"
            "- **Option C (Multihop eBGP VPNv4 between RRs)**: ASBRs exchange PE loopbacks via BGP-LU (RFC 8277); highest scalability, lowest ASBR state.\n\n"
            "## 3. IOS-XR RPL & EVPN-VPWS\n"
            "IOS-XR enforces **mandatory explicit Route Policy Language (RPL)** on all eBGP neighbors—without `route-policy ... in/out`, "
            "an IOS-XR eBGP session establishes (`Established`) but advertises and accepts **ZERO prefixes** (RFC 8212 default-deny)."
        ),
        "code_example": (
            "! Cisco IOS-XR — MPLS L3VPN VRF + Mandatory eBGP RPL\n"
            "vrf CUST_ALPHA\n"
            " address-family ipv4 unicast\n"
            "  import route-target\n"
            "   65000:100\n"
            "  export route-target\n"
            "   65000:100\n"
            "route-policy PASS-ALL\n"
            " pass\n"
            "end-policy\n"
            "router bgp 65000\n"
            " address-family vpnv4 unicast\n"
            " neighbor 10.255.0.2\n"
            "  remote-as 65000\n"
            "  update-source Loopback0\n"
            "  address-family vpnv4 unicast\n"
            " vrf CUST_ALPHA\n"
            "  rd 65000:100\n"
            "  address-family ipv4 unicast\n"
            "  neighbor 192.0.2.2\n"
            "   remote-as 65101\n"
            "   address-family ipv4 unicast\n"
            "    route-policy PASS-ALL in\n"
            "    route-policy PASS-ALL out\n"
            "commit"
        ),
        "exam_callout": (
            "IOS-XR eBGP Classic Trap: On IOS-XE, an eBGP peer without a route-map exchanges all routes. On **IOS-XR**, "
            "an eBGP neighbor without inbound and outbound `route-policy` blocks 100% of prefixes by default!"
        ),
        "checkpoint_q": "What is the exact difference between an MPLS L3VPN Route Distinguisher (RD) and a Route Target (RT)?",
        "checkpoint_a": "The RD makes overlapping IPv4 prefixes unique as 96-bit VPNv4 routes; the RT is an extended BGP community that governs policy—which VRFs import and export those routes.",
    },
    {
        "id": "L18",
        "domain_id": "T7",
        "track": "Collaboration",
        "chapter_num": 18,
        "title": "CLCOR v2.0 (Feb 3, 2026): SIP, SDP, CUBE, CUCM, Webex Calling & Hybrid Cloud (CLHCT)",
        "reading_min": 24,
        "diagram_type": "EAP_8021X",
        "content_md": (
            "## 1. CCNP Collaboration v2.0 Refresh (February 3, 2026)\n"
            "`350-801 CLCOR v2.0` shifts decisively toward **Webex Calling (Dedicated & Multi-Tenant)**, **Local Gateway (CUBE)** "
            "SIP trunking, **Expressway MRA**, and **Cloud Customer Experience (Webex Contact Center)**, while streamlining legacy "
            "MGCP/H.323/SCCP content.\n\n"
            "## 2. SIP Signaling (RFC 3261), Early vs Delayed Offer & CUBE\n"
            "- **SIP Ports**: `TCP/UDP 5060` (cleartext) and `TCP 5061` (**SIP over TLS / SIPS**); media runs over **RTP/SRTP** (dynamic UDP).\n"
            "- **Early Offer (EO)**: Initial `INVITE` carries an **SDP** body listing codecs/IP/port; `200 OK` returns the answer SDP.\n"
            "- **Delayed Offer (DO)**: Initial `INVITE` has NO SDP; `200 OK` supplies the offer SDP and `ACK` carries the answer SDP.\n"
            "- **Cisco UBE (CUBE)**: IOS-XE Session Border Controller acting as a B2BUA between enterprise CUCM/Webex Calling and ITSP SIP trunks. "
            "Handles SIP header normalization (`voice class sip-profiles`), codec transcoding, SRTP-RTP interworking, and **Outbound Proxy / TLS mutual auth** for Webex Calling Local Gateway.\n\n"
            "## 3. Collaboration QoS Markings (RFC 4594 / Cisco SRND)\n"
            "- **Voice Bearer (RTP)**: **DSCP EF (46)** — Priority Queue (LLQ), strict latency `<150 ms` one-way, jitter `<30 ms`, loss `<1%`.\n"
            "- **Interactive Video**: **DSCP AF41 (34)**.\n"
            "- **Call Signaling (SIP/SCCP)**: **DSCP CS3 (24)**."
        ),
        "code_example": (
            "! IOS-XE CUBE — Webex Calling Local Gateway TLS SIP Dial-Peer\n"
            "voice service voip\n"
            " ip address trusted list\n"
            "  ipv4 170.72.0.0 255.255.0.0\n"
            " mode border-element\n"
            " allow-connections sip to sip\n"
            " sip\n"
            "  early-offer forced\n"
            "  srtp-fallback\n"
            "dial-peer voice 200 voip\n"
            " description To Webex Calling Cloud\n"
            " destination-pattern +1[2-9]..[2-9]......\n"
            " session protocol sipv2\n"
            " session transport tcp tls\n"
            " voice-class sip srtp-crypto 1\n"
            " dtmf-relay rtp-nte\n"
            " codec g711ulaw"
        ),
        "exam_callout": (
            "CLCOR v2.0 QoS Trap: Voice RTP uses **DSCP EF (46)**, Interactive Video uses **AF41 (34)**, and SIP Call Signaling "
            "uses **CS3 (24)**. Never mark SIP signaling as EF—signaling bursts belong in a guaranteed CBWFQ class, not LLQ!"
        ),
        "checkpoint_q": "In SIP signaling, which message carries the SDP offer in a Delayed Offer call flow?",
        "checkpoint_a": "The `200 OK` response from the UAS (called party) carries the SDP offer, and the caller returns the SDP answer inside the `ACK`.",
    },
    {
        "id": "L19",
        "domain_id": "T8",
        "track": "Cybersecurity",
        "chapter_num": 19,
        "title": "CBRCOR (Feb 3, 2026, ex-CyberOps): SOC Automation, MITRE ATT&CK, DFIR (CBRFIR) & Threat Hunting (CBTHD)",
        "reading_min": 24,
        "diagram_type": "EAP_8021X",
        "content_md": (
            "## 1. CCNP Cybersecurity (Rebranded Feb 3, 2026)\n"
            "Cisco rebranded *Cisco Certified CyberOps Professional* to **CCNP Cybersecurity** (`350-201 CBRCOR` + "
            "`300-215 CBRFIR` Forensic Analysis & IR + `300-220 CBTHD` Threat Hunting & Defending) to align with the 8-track CCNP portfolio.\n\n"
            "## 2. NIST SP 800-61r3 Incident Response & Evidence Order of Volatility (RFC 3227)\n"
            "- **IR Lifecycle**: Preparation → Detection & Analysis → Containment, Eradication & Recovery → Post-Incident Activity.\n"
            "- **Order of Volatility (Collect Most Volatile First!)**:\n"
            "  1. CPU registers & cache\n"
            "  2. Routing tables, ARP cache, process table, kernel statistics, **RAM (live memory)**\n"
            "  3. Temporary file systems (`/tmp`)\n"
            "  4. Disk (non-volatile storage)\n"
            "  5. Remote logging / monitoring data → Physical configuration / archival media.\n"
            "- **Chain of Custody**: Cryptographic hashing (`SHA-256`) at acquisition time + signed log of every handler, timestamp, and storage location.\n\n"
            "## 3. Threat Hunting (CBTHD), Sigma/YARA & Cisco XDR SOAR\n"
            "- **Pyramid of Pain**: Hash Values (Trivial) → IP Addresses → Domain Names → Network/Host Artifacts → Tools → **TTPs (Tough!)**.\n"
            "- **Structured Threat Intel**: **STIX 2.1** (JSON threat data format) transported over **TAXII 2.1** (HTTPS RESTful API).\n"
            "- **Detection Engineering**: **YARA** matches malware binary/memory byte patterns; **Sigma** defines vendor-agnostic SIEM log rules; "
            "**Snort 3 / Suricata** matches live network packets; **Cisco XDR Automation** executes SOAR playbooks via REST APIs."
        ),
        "code_example": (
            "# Cisco XDR / Threat Hunting — YARA Rule + STIX 2.1 Indicator Query Pattern\n"
            "rule Suspicious_CobaltStrike_Beacon_Config {\n"
            "  meta:\n"
            "    author = \"CCNP-Cybersecurity-SOC\"\n"
            "    mitre_attack = \"T1071.001\"\n"
            "  strings:\n"
            "    $mz = { 4D 5A }\n"
            "    $pipe = \"\\\\.\\pipe\\msagent_\" ascii wide\n"
            "    $ua = \"Mozilla/5.0 (compatible; MSIE 9.0\" ascii\n"
            "  condition:\n"
            "    $mz at 0 and ($pipe or $ua)\n"
            "}"
        ),
        "exam_callout": (
            "CBRCOR / CBRFIR Critical Rule: NEVER power off a compromised server before acquiring volatile memory (RAM) "
            "unless immediate physical/ransomware destruction forces isolation—unplugging destroys fileless malware, decrypted keys, "
            "and active C2 socket tables. Network isolation (ISE CoA / XDR Host Isolation) preserves RAM!"
        ),
        "checkpoint_q": "In the Diamond Model of Intrusion Analysis, what are the four core vertices?",
        "checkpoint_a": "Adversary, Capability, Infrastructure, and Victim (connected by meta-features such as Timestamp, Phase, Result, Direction, Methodology, and Resources).",
    },
    {
        "id": "L20",
        "domain_id": "T1",
        "track": "Enterprise",
        "chapter_num": 20,
        "title": "2026 CCNP Portfolio Architecture & Feb 2 / Mar 19, 2026 EOL Migration Reference",
        "reading_min": 18,
        "diagram_type": "SD_ACCESS",
        "content_md": (
            "## 1. Clear Migration Reference Note (Zero Retired Papers in Active Tracks)\n"
            "Cisco executed its largest CCNP modernization since 2020 across two milestone dates in Q1 2026: "
            "**February 2–3, 2026** and **March 19, 2026**. CcnpNexus tracks **ONLY the 8 active 2026 CCNP tracks**; "
            "this reference chapter maps retired papers so migrating engineers never study deprecated blueprints.\n\n"
            "## 2. February 2, 2026 Retired Papers → 2026 Active Successors\n"
            "- **`350-901 DEVCOR v1.1`** (DevNet Core) → Replaced Feb 3, 2026 by **`350-901 AUTOCOR v2.0`** under **CCNP Automation** (adds 20% AI in Automation).\n"
            "- **Retired DevNet/Automation Concentrations** (`300-835 CLAUTO`, `300-535 SPAUTO`, `300-735 SAUTO`, `300-910 DEVOPS`, `300-915 DEVIOT`, `300-920 DEVWBX`): "
            "Retired Feb 2, 2026. Active CCNP Automation concentrations are **`300-435 ENAUTO`** and **`300-635 DCNAUTO`**.\n"
            "- **Collaboration v1.x Retired Concentrations** (`300-810 CLICA`, `300-825 CLCNF`, `300-835 CLAUTO`): Retired Feb 2, 2026. "
            "Active Collaboration v2.0 (Feb 3, 2026): **`350-801 CLCOR v2.0`**, **`300-815 CLACC`**, **`300-820 CLHCT`**, and **Cloud Customer Experience**.\n"
            "- **CyberOps Professional** → Rebranded Feb 3, 2026 to **CCNP Cybersecurity** (`350-201 CBRCOR` + `300-215 CBRFIR`, `300-220 CBTHD`).\n"
            "- **Data Center Addition (Feb 2026 GA)**: **`300-640 DCAI`** (Implementing AI Solutions on Cisco Data Center Infrastructure) joins CCNP Data Center.\n\n"
            "## 3. March 19, 2026 Enterprise & Wireless Split\n"
            "- **`350-401 ENCOR v1.1`** → Upgraded to **`350-401 ENCOR v1.2`** with wireless topics removed.\n"
            "- **`300-425 ENWLSD` & `300-430 ENWLSI`** → Retired from Enterprise and relaunched under standalone **CCNP Wireless**: "
            "**`350-101 WLCOR v1.0`**, **`300-110 WLSD`**, and **`300-120 WLSI`**.\n"
            "- **Recertification Rule**: Active CCNP tracks require **80 Continuing Education (CE) credits** every 3 years "
            "(or passing 1 Core exam, or 2 Concentration exams, or 1 Concentration + 40 CE credits)."
        ),
        "code_example": (
            "# 2026 CCNP Active Core Exam Quick Map (8 Tracks)\n"
            "T1 Enterprise:       350-401 ENCOR v1.2   (No Wireless — Mar 19, 2026)\n"
            "T2 Wireless:         350-101 WLCOR v1.0   (Relaunched Mar 19, 2026)\n"
            "T3 Automation:       350-901 AUTOCOR v2.0 (ex-DevNet — Feb 3, 2026, 20% AI)\n"
            "T4 Security:         350-701 SCOR         (+ SNCF/SISE/SESA/SWSA/SVPN/SCAZT/SDSI)\n"
            "T5 Data Center:      350-601 DCCOR        (+ DCID/DCIT/DCACI/DCACIA/DCNAUTO/DCAI 300-640)\n"
            "T6 Service Provider: 350-501 SPCOR        (+ SPRI/SPVI/SPCNI)\n"
            "T7 Collaboration:    350-801 CLCOR v2.0   (Feb 3, 2026 + CLACC/CLHCT/CCE)\n"
            "T8 Cybersecurity:    350-201 CBRCOR       (ex-CyberOps — Feb 3, 2026 + CBRFIR/CBTHD)"
        ),
        "exam_callout": (
            "2026 Certification Credit Protection: Candidates who passed `300-425 ENWLSD` or `300-430 ENWLSI` before retirement "
            "automatically receive migration credit toward the equivalent `300-110 WLSD` / `300-120 WLSI` specialist badges, "
            "and existing DevNet Professional holders automatically transition to CCNP Automation."
        ),
        "checkpoint_q": "How many Continuing Education (CE) credits are required to recertify a CCNP credential every 3 years without taking an exam?",
        "checkpoint_a": "80 CE credits (or 1 Concentration exam + 40 CE credits, or 2 Concentration exams, or 1 Core exam).",
    },
]


CHEATSHEETS: list[dict[str, Any]] = [
    {
        "id": "CS_01",
        "domain_id": "T1",
        "category": "ROUTING_CORE",
        "title": "Administrative Distance (AD) & IP Protocol Numbers Matrix",
        "headers": ["Protocol / Source", "IOS-XE AD", "NX-OS / IOS-XR AD", "IP Proto / Port", "Exam Key Notes"],
        "rows": [
            ["Connected Interface", "0", "0 / 0", "N/A", "Always preferred; cannot be modified"],
            ["Static Route", "1", "1 / 1", "N/A", "Floating static uses AD > dynamic protocol (e.g., 210)"],
            ["EIGRP Summary Route", "5", "5 / 5", "IP Proto 88", "Null0 discard route prevents routing loops"],
            ["External BGP (eBGP)", "20", "20 / 20", "TCP 179", "Preferred over IGP; AD 20 < EIGRP 90 < OSPF 110"],
            ["Internal EIGRP", "90", "90 / 90", "IP Proto 88", "Multicast 224.0.0.10 / FF02::A"],
            ["OSPF (v2 / v3)", "110", "110 / 110", "IP Proto 89", "Multicast 224.0.0.5 (AllSPF) & 224.0.0.6 (DR/BDR)"],
            ["IS-IS", "115", "115 / 115", "L2 CLNS (0xFEFE)", "No IP header; preferred SP core IGP for SR-MPLS"],
            ["RIP (v1/v2/ng)", "120", "120 / 120", "UDP 520 / 521", "Max hop count 15 (16 = unreachable)"],
            ["External EIGRP", "170", "170 / 170", "IP Proto 88", "Redistributed routes; higher than OSPF 110!"],
            ["Internal BGP (iBGP)", "200", "200 / 200", "TCP 179", "Prevents iBGP overriding IGP next-hop reachability"],
            ["OMP (Cisco SD-WAN)", "251", "N/A", "DTLS/TLS 12346+", "Higher than iBGP (200) & OSPF (110); beware loops!"],
            ["Unknown / Unreachable", "255", "255 / 255", "N/A", "Never installed in RIB (used to filter routes via distance 255)"],
            ["GRE / ESP / AH / VRRP", "N/A", "N/A", "Proto 47 / 50 / 51 / 112", "GRE=47, ESP=50, AH=51, VRRP=112, PIM=103, L2TP=115"],
        ],
        "notes_md": (
            "**Critical Redistribution Trap:** External EIGRP has AD **170** while OSPF External (E1/E2) keeps AD **110**. "
            "On dual-point mutual redistribution, OSPF will re-learn EIGRP-originated external prefixes with lower AD (110 < 170) "
            "unless you tag routes or adjust `distance ospf external 175`."
        ),
    },
    {
        "id": "CS_02",
        "domain_id": "T1",
        "category": "OSPF",
        "title": "OSPF LSA Types (1–11), Neighbor FSM States & Area Timers",
        "headers": ["LSA Type / FSM State", "Originator / Scope", "Key Behavior & Flooding Rules", "Area Types Allowed"],
        "rows": [
            ["Type 1 — Router LSA", "Every OSPF router (Intra-Area)", "Lists router links, costs, flags (V/E/B); never crosses ABR", "All areas"],
            ["Type 2 — Network LSA", "DR on Broadcast/NBMA (Intra-Area)", "Lists attached routers & subnet mask; suppressed on P2P links", "All areas"],
            ["Type 3 — Summary LSA", "ABR (Inter-Area)", "Advertises prefixes between Area 0 and non-backbone areas", "All except Totally Stub/NSSA (default 0/0 only)"],
            ["Type 4 — ASBR Summary", "ABR (Inter-Area)", "Advertises Router ID reachability to an ASBR", "Normal areas only"],
            ["Type 5 — AS External", "ASBR (Domain-Wide)", "Redistributed routes (E2 default cost 20, E1 adds internal cost)", "Normal & Backbone only (blocked in Stub/NSSA)"],
            ["Type 7 — NSSA External", "NSSA ASBR (Inside NSSA only)", "Translated to Type 5 at highest-RID NSSA ABR (P-bit set)", "NSSA / Totally NSSA only"],
            ["Type 8/9 (OSPFv3)", "Local Router (Link / Intra-Area)", "Type 8 = Link-Local addr; Type 9 = IPv6 Intra-Area prefixes", "OSPFv3 (RFC 5340)"],
            ["Type 9/10/11 (Opaque)", "TE / SR Router", "Type 9=Link, Type 10=Area (MPLS-TE/SR-MPLS!), Type 11=AS", "Opaque-capable routers"],
            ["FSM: 2-Way → ExStart", "Neighbor Negotiation", "DR/BDR elected in 2-Way; Master/Slave & MTU checked in ExStart", "Stuck in ExStart = MTU mismatch!"],
            ["FSM: Exchange → Loading → Full", "LSDB Synchronization", "DBD packets exchanged, LSR/LSU/LSAck sync missing LSAs", "Full = SPF ready"],
            ["Timers: Broadcast / P2P", "Hello 10s / Dead 40s", "Broadcast elects DR/BDR; Point-to-Point skips DR/BDR", "Wait timer = Dead timer"],
            ["Timers: NBMA / P2MP", "Hello 30s / Dead 120s", "NBMA needs static `neighbor` + DR; P2MP uses multicast, no DR", "P2MP Non-Broadcast = static neighbor"],
        ],
        "notes_md": (
            "**OSPF Path Selection Order (Strictly Preferred Regardless of Metric!):** `O` (Intra-Area) > `O IA` (Inter-Area) > "
            "`O E1` (External Type 1) > `O E2` (External Type 2) > `O N1` (NSSA Type 1) > `O N2` (NSSA Type 2)."
        ),
    },
    {
        "id": "CS_03",
        "domain_id": "T1",
        "category": "BGP",
        "title": "BGP-4 13-Step Best-Path Selection & Well-Known Communities",
        "headers": ["Step", "Attribute", "Preference", "Category & Scope", "Exam Gotcha"],
        "rows": [
            ["0", "NEXT_HOP Reachability", "Must be in RIB", "Prerequisite", "iBGP fails if external NEXT_HOP missing from IGP (`next-hop-self`)"],
            ["1", "Weight", "Highest wins", "Cisco Proprietary / Local Router", "Default 0 (learned), 32768 (local); NEVER advertised to peers"],
            ["2", "LOCAL_PREF", "Highest wins", "Well-Known Discretionary / AS-wide", "Default 100; primary tool for outbound traffic engineering"],
            ["3", "Locally Originated", "Local > Learned", "Local Router", "`network` / `aggregate-address` beats `redistribute`"],
            ["4", "AS_PATH Length", "Shortest wins", "Well-Known Mandatory", "AS_SET counts as 1; `bgp bestpath as-path ignore` skips step"],
            ["5", "ORIGIN Code", "i < e < ?", "Well-Known Mandatory", "IGP (`i`) < EGP (`e`) < Incomplete (`?` from redistribute)"],
            ["6", "MED (Metric)", "Lowest wins", "Optional Non-Transitive", "Compared ONLY within same neighbor AS unless `always-compare-med`"],
            ["7", "Path Type", "eBGP > iBGP", "Protocol Rule", "Confederation eBGP is treated like iBGP here"],
            ["8", "IGP Metric to NEXT_HOP", "Lowest wins", "Local IGP (Hot Potato)", "Selects closest exit router inside the AS"],
            ["9", "Multipath Check", "ECMP install", "Optional (`maximum-paths`)", "Requires Steps 1–8 identical (and same AS_PATH unless `multipath-relax`)"],
            ["10", "Oldest eBGP Path", "Oldest wins", "eBGP stability", "Prevents route flapping; skipped if `bgp bestpath compare-routerid`"],
            ["11–13", "Tie-Breakers", "Lowest RID → Cluster → IP", "Deterministic final tie", "Uses ORIGINATOR_ID in place of RID for reflected routes"],
            ["Comm", "NO_EXPORT / NO_ADVERTISE / LOCAL_AS", "Policy tags", "Well-Known Communities", "`NO_EXPORT`: stay in AS; `NO_ADVERTISE`: send to nobody; `send-community` required!"],
        ],
        "notes_md": (
            "**Mnemonic — `N WLLA OMNI`:** **N**ext-hop → **W**eight → **L**ocal Pref → **L**ocally originated → **A**S_PATH → "
            "**O**rigin → **M**ED → **N**eighbor (eBGP>iBGP) → **I**GP metric to next-hop. Remember `neighbor X send-community both`!"
        ),
    },
    {
        "id": "CS_04",
        "domain_id": "T1",
        "category": "EIGRP",
        "title": "EIGRP Classic vs Named Metric Formulas & Feasibility Condition",
        "headers": ["Parameter", "Classic EIGRP (32-bit)", "Named EIGRP Wide Metrics (64-bit)", "Key Formula / Rule"],
        "rows": [
            ["Default K-Values", "K1=1, K2=0, K3=1, K4=0, K5=0", "K1=1, K2=0, K3=1, K4=0, K5=0, K6=0", "K-values MUST match between neighbors or adjacency drops"],
            ["Bandwidth Term", "(10^7 / min_BW_kbps) × 256", "(65536 × 10^7) / min_BW_kbps", "Classic saturates above 10 Gbps; Wide scales to 655 Tbps"],
            ["Delay Term", "(sum_delay_tens_of_us) × 256", "(65536 × sum_delay_picoseconds) / 10^6", "Wide uses picoseconds; RIB divides Composite by `rib-scale 128`"],
            ["Feasibility Condition", "AD < FD (Strictly Less!)", "RD < FD (Strictly Less!)", "AD == FD FAILS! Must be strictly `<` to guarantee loop-freedom"],
            ["Successor / FS", "Best path / Loop-free backup", "Best path / Loop-free backup", "FS activates in milliseconds without sending DUAL Queries"],
            ["Unequal Cost LB", "`variance N` (1–128)", "`variance N` (under `topology base`)", "Only **Feasible Successors** with `Metric <= FD × Variance` qualify"],
            ["Timers (LAN / Slow)", "Hello 5s / Hold 15s", "Hello 60s / Hold 180s (T1/NBMA)", "Hello/Hold timers do NOT need to match to form adjacency!"],
            ["SIA Mitigation", "EIGRP Stub + Summarization", "SIA-Query at 90s, SIA-Reply extends", "Active timer = 3 min (180s); unanswered Query resets neighbor"],
        ],
        "notes_md": (
            "**EIGRP Variance Trap:** `variance 2` does NOT install arbitrary backup paths whose total metric is `< 2 × FD`—a route "
            "MUST FIRST pass the Feasibility Condition (`AD < FD`) to be a Feasible Successor before `variance` considers it!"
        ),
    },
    {
        "id": "CS_05",
        "domain_id": "T1",
        "category": "SWITCHING",
        "title": "STP (802.1D) vs RSTP (802.1w) vs MSTP (802.1s) Port Roles, States & Guards",
        "headers": ["Feature / Element", "802.1D (PVST+)", "802.1w (Rapid PVST+)", "802.1s (MSTP)", "Operational Detail"],
        "rows": [
            ["Port States", "Disabled, Blocking, Listening, Learning, Forwarding", "Discarding, Learning, Forwarding", "Discarding, Learning, Forwarding", "RSTP collapses Disabled/Blocking/Listening into Discarding"],
            ["Port Roles", "Root, Designated, Non-Designated", "Root, Designated, Alternate, Backup", "Root, Designated, Alternate, Backup, Master", "Master port connects MST region to CIST Root (IST 0)"],
            ["Convergence Time", "30–50 sec (MaxAge 20 + 2×15s)", "< 1–2 sec (Proposal/Agreement)", "< 1–2 sec per MST instance", "P2P full-duplex links required for P/A handshake"],
            ["BPDU Generation", "Only Root originates; others relay", "Every switch sends every 2s", "Every switch sends every 2s (IST)", "3 missed Hellos (6s) triggers neighbor loss in RSTP"],
            ["Topology Change", "TCN up to Root → Root sets TC", "Any non-edge → Forwarding sends TC", "Per-instance TC flush", "Edge (PortFast) transitions NEVER trigger TC"],
            ["BPDU Guard", "Err-disables PortFast port on BPDU", "Err-disables Edge port on BPDU", "Err-disables Edge port on BPDU", "Auto-recover with `errdisable recovery cause bpduguard`"],
            ["BPDU Filter", "Interface: drops TX/RX BPDUs!", "Global: reverts Edge to normal on RX", "Same as RSTP", "Interface BPDU Filter effectively disables STP—avoid!"],
            ["Root Guard", "Blocks superior BPDU (`root-inconsistent`)", "Blocks superior BPDU", "Per-port across ALL instances", "Auto-recovers when superior BPDUs cease"],
            ["Loop Guard", "Blocks missing BPDUs (`loop-inconsistent`)", "Protects Root/Alternate ports", "Per-instance", "Mutually exclusive with Root Guard on same interface"],
        ],
        "notes_md": (
            "**MSTP Boundary Rule:** Outside an MST region, the entire MST region appears as a single virtual switch running "
            "IST (Instance 0 / CIST). Always map unused VLANs cleanly and match **Name + Revision + VLAN-to-Instance map**."
        ),
    },
    {
        "id": "CS_06",
        "domain_id": "T5",
        "category": "DATA_CENTER",
        "title": "VXLAN BGP EVPN Route Types 1–5 & Nexus NVE Architecture",
        "headers": ["EVPN Route Type", "Name", "Carried Information", "Primary Use Case in Nexus Fabric"],
        "rows": [
            ["Type 1", "Ethernet Auto-Discovery (A-D)", "ESI, Ethernet Tag, Label", "Mass MAC withdrawal & Aliasing (All-Active multihoming / ESI)"],
            ["Type 2", "MAC / IP Advertisement", "MAC, optional IP (/32 or /128), L2 VNI, L3 VNI", "Host L2/L3 reachability, ARP Suppression (`suppress-arp`), mobility seq#"],
            ["Type 3", "Inclusive Multicast Ethernet Tag", "VTEP IP, L2 VNI, PMSI Tunnel", "Builds Head-End (Ingress) Replication list for BUM traffic when no mcast underlay"],
            ["Type 4", "Ethernet Segment Route", "ESI, Originating VTEP IP", "Designated Forwarder (DF) election for BUM split-horizon on ESIs"],
            ["Type 5", "IP Prefix Route", "IPv4/IPv6 Subnet (/24, /64), L3 VNI, Router MAC", "Advertises inter-subnet, Border Leaf external L3, and silent-host prefixes"],
            ["Encapsulation", "VXLAN (RFC 7348)", "UDP Dst 4789, 24-bit VNI, +50B overhead", "Requires Underlay MTU >= 1550 (best practice: `mtu 9216` jumbo)"],
            ["IRB Modes", "Symmetric vs Asymmetric", "Symmetric uses shared L3 VNI per VRF", "Cisco NX-OS standard is **Symmetric IRB** with `anycast-gateway-mac`"],
            ["vPC VTEP", "Anycast Secondary Loopback", "Primary IP (unique) + Secondary IP (shared)", "Both vPC peers share exact same `/32` secondary IP on `loopback1`"],
        ],
        "notes_md": (
            "**Symmetric IRB Packet Flow:** Ingress Leaf routes from Source L2 VNI → Tenant VRF L3 VNI (rewriting inner DMAC to "
            "Egress Leaf's **Router MAC** from EVPN ext-community) → Egress Leaf routes from L3 VNI → Destination L2 VNI."
        ),
    },
    {
        "id": "CS_07",
        "domain_id": "T2",
        "category": "WIRELESS",
        "title": "IEEE 802.11a/b/g/n/ac/ax/be (Wi-Fi 6E & Wi-Fi 7) & 6 GHz Channel Matrix",
        "headers": ["Standard (Wi-Fi Gen)", "Bands", "Channel Widths", "Max QAM / Spatial", "Signature Capabilities"],
        "rows": [
            ["802.11b / g (Legacy)", "2.4 GHz", "20 MHz (Ch 1, 6, 11)", "DSSS / 64-QAM (54 Mbps)", "Disable 1–11 Mbps rates to cut beacon overhead"],
            ["802.11a", "5 GHz", "20 MHz", "64-QAM (54 Mbps)", "OFDM; 25 non-overlapping 20 MHz channels in US"],
            ["802.11n (Wi-Fi 4)", "2.4 & 5 GHz", "20 / 40 MHz", "64-QAM / 4×4 MIMO", "HT, A-MPDU/A-MSDU aggregation, Block ACK"],
            ["802.11ac (Wi-Fi 5)", "5 GHz ONLY", "20 / 40 / 80 / 160 MHz", "256-QAM / 8×8 MU-MIMO (DL)", "VHT, Beamforming, Wave 2 DL MU-MIMO"],
            ["802.11ax (Wi-Fi 6 / 6E)", "2.4, 5 & **6 GHz**", "20 / 40 / 80 / 160 MHz", "1024-QAM / 8×8 UL+DL", "HE, **OFDMA (RUs)**, BSS Coloring, TWT, **6 GHz WPA3/OWE only**"],
            ["802.11be (Wi-Fi 7)", "2.4, 5 & 6 GHz", "Up to **320 MHz**", "**4096-QAM** / 16×16", "EHT, **MLO (Multi-Link Operation)**, Multi-RU Preamble Puncturing"],
            ["6 GHz PSC Channels", "5925–7125 MHz", "15 PSCs (every 80 MHz)", "Ch 5, 21, 37, 53, 69...", "Formula: `5 + 16×n`; accelerates active 6 GHz discovery + RNR"],
            ["6 GHz Power Classes", "LPI / SP / VLP", "LPI indoor; SP outdoor", "SP requires **AFC** DB", "LPI max 5 dBm/MHz PSD; SP up to 36 dBm EIRP via AFC"],
        ],
        "notes_md": (
            "**WLCOR 350-101 Security & Design Must-Know:** 6 GHz forbids WEP/WPA/WPA2/Open. Use **WPA3-Enterprise/SAE** or **OWE** "
            "with **PMF (802.11w) mandatory**. On 5 GHz DFS channels (UNII-2 / UNII-2e: Ch 52–144), radar detection forces a 60s CAC "
            "(10 min on Weather Radar Ch 120–128) unless Zero Wait DFS is supported."
        ),
    },
    {
        "id": "CS_08",
        "domain_id": "T3",
        "category": "AUTOMATION",
        "title": "NETCONF, RESTCONF, gNMI, Ansible & Terraform Verbs, Ports & Encodings",
        "headers": ["Tool / Protocol", "Transport & Port", "Data Encoding", "Operations / Verbs", "State & Idempotency Model"],
        "rows": [
            ["NETCONF (RFC 6241)", "SSH — **TCP 830**", "**XML only**", "`<get>`, `<get-config>`, `<edit-config>`, `<lock>`, `<commit>`", "Multi-datastore (`candidate`/`running`/`startup`), atomic rollback"],
            ["RESTCONF (RFC 8040)", "HTTPS — **TCP 443**", "**JSON AND XML**", "`GET`, `POST`, `PUT`, `PATCH`, `DELETE`, `OPTIONS`", "Stateless HTTP; `PUT`=replace, `PATCH`=merge, `POST`=create/RPC"],
            ["gNMI (OpenConfig)", "HTTP/2 gRPC/TLS (9339/57400)", "**Protobuf** (binary) / JSON", "`Capabilities`, `Get`, `Set`, `Subscribe`", "High-frequency dial-in/dial-out streaming telemetry"],
            ["Ansible (Cisco Collections)", "SSH (22) / HTTPS (443)", "YAML playbooks / Jinja2", "`state: merged | replaced | overridden | deleted | gathered`", "Agentless; idempotent via resource modules (`cisco.ios`, `cisco.nxos`)"],
            ["Terraform (HCL)", "HTTPS REST APIs", "HCL + JSON state", "`init`, `plan`, `apply`, `destroy`, `import`", "Declarative stateful (`terraform.tfstate`); detects config drift"],
            ["pyATS / Genie", "SSH / REST / NETCONF", "Python / JSON / YAML", "`genie learn`, `genie parse`, `genie diff`", "Pre/post-change automated validation in CI/CD pipelines"],
            ["HTTP Status Codes", "REST / RESTCONF", "2xx / 4xx / 5xx", "`200 OK`, `201 Created`, `204 No Content`, `401/403`, `409 Conflict`, `429 Rate Limit`", "Handle `429` with `Retry-After` + exponential backoff"],
        ],
        "notes_md": (
            "**RESTCONF RFC 8040 Headers:** Always send `Accept: application/yang-data+json` and `Content-Type: application/yang-data+json` "
            "(or `+xml`). Standard `application/json` returns **HTTP 415 Unsupported Media Type** on IOS-XE!"
        ),
    },
    {
        "id": "CS_09",
        "domain_id": "T6",
        "category": "MULTI_OS_CLI",
        "title": "Cisco Multi-OS Command Crosswalk: IOS-XE vs NX-OS vs IOS-XR vs ASA/FTD",
        "headers": ["Task", "IOS-XE (Catalyst/C8k)", "NX-OS (Nexus 9k)", "IOS-XR (NCS/ASR 9k)", "ASA / FTD (Lina)"],
        "rows": [
            ["Apply Config Change", "Immediate on Enter", "Immediate on Enter", "**`commit`** (or `commit confirmed`)", "Immediate (`write mem` to save)"],
            ["Save Startup Config", "`copy run start` / `wr`", "`copy running-config startup-config`", "Auto-persisted on `commit`!", "`write memory`"],
            ["View Active Config", "`show running-config`", "`show running-config`", "`show running-config` / `show config` (uncommitted)", "`show running-config`"],
            ["Create VRF", "`vrf definition CUST`", "`vrf context CUST`", "`vrf CUST`", "Security Contexts / VRF (7.1+)"],
            ["Enable Feature", "Built-in (license)", "`feature bgp` / `feature ospf` / `feature vpc`", "Modular packages + `router ...`", "Feature-based / FMC policy"],
            ["BGP Summary", "`show bgp ipv4 uni sum`", "`show bgp ipv4 unicast summary`", "`show bgp ipv4 unicast summary`", "`show bgp summary`"],
            ["OSPF Neighbors", "`show ip ospf neighbor`", "`show ip ospf neighbors`", "`show ospf neighbor`", "`show ospf neighbor`"],
            ["Interface Brief", "`show ip int brief`", "`show ip interface brief`", "`show ipv4 interface brief`", "`show interface ip brief`"],
            ["eBGP Default Policy", "Permits all by default", "Permits all by default", "**DENIES ALL** without `route-policy`!", "Permits all by default"],
            ["Rollback Config", "`configure replace flash:...`", "`checkpoint` + `rollback running-config`", "`rollback configuration last 1`", "FMC deployment rollback"],
        ],
        "notes_md": (
            "**Multi-OS Exam Tip:** Notice subtle syntax shifts: IOS-XE uses `vrf definition`, NX-OS uses `vrf context` + explicit "
            "`feature <name>`, and IOS-XR uses `vrf <name>`, `show ipv4 interface brief` (not `show ip`), and mandatory `commit`!"
        ),
    },
    {
        "id": "CS_10",
        "domain_id": "T1",
        "category": "QOS",
        "title": "QoS PHB / DSCP Markings, WRED & Token Bucket Formulas",
        "headers": ["Traffic Class", "DSCP Name (Decimal)", "IP Prec / CoS", "Queuing / Drop Policy", "SLA Target"],
        "rows": [
            ["Voice Bearer (RTP)", "**EF (46)**", "IPP 5 / CoS 5", "Strict Priority Queue (LLQ, <=33% BW)", "<150ms delay, <30ms jitter, <1% loss"],
            ["Interactive Video", "**AF41 (34)**", "IPP 4 / CoS 4", "Guaranteed CBWFQ + WRED", "<150ms delay, <30ms jitter, <1% loss"],
            ["Broadcast Video / Real-Time", "CS5 (40) / CS4 (32)", "IPP 5 / 4", "Dedicated CBWFQ", "Low jitter"],
            ["Call Signaling (SIP)", "**CS3 (24)**", "IPP 3 / CoS 3", "Guaranteed CBWFQ (NOT LLQ)", "5% BW minimum"],
            ["Network Control (BGP/OSPF)", "**CS6 (48)**", "IPP 6 / CoS 6", "Guaranteed CBWFQ (never drop)", "Control plane protection"],
            ["Transactional / Critical", "AF21 (18) / AF31 (26)", "IPP 2 / 3", "CBWFQ + DSCP-based WRED", "AFx1 low drop < AFx2 med < AFx3 high"],
            ["Best Effort / Scavenger", "DF (0) / **CS1 (8)**", "IPP 0 / CoS 1", "WFQ / Scavenger (<5% cap)", "Drop CS1 first during congestion"],
            ["DSCP Math Formula", "`AFxy = 8x + 2y`", "`CSx = 8x`", "Example: `AF31 = 8(3)+2(1) = 26`", "`EF = 101110b = 46`"],
            ["Token Bucket Formula", "`Tc = Bc / CIR`", "Default `Tc` = 4ms (voice) / 25ms", "Policing drops/remarks; Shaping buffers", "`srTCM` (RFC 2697) vs `trTCM` (RFC 2698)"],
        ],
        "notes_md": (
            "**Policing vs Shaping:** Policing (`police`) drops or re-marks excess packets immediately (causes TCP sawtooth, usable "
            "ingress & egress). Shaping (`shape average`) buffers excess traffic in a queue to smooth bursts (**egress only**, adds latency)."
        ),
    },
    {
        "id": "CS_11",
        "domain_id": "T5",
        "category": "DCAI_2026",
        "title": "DCAI (300-640, GA Feb 2026) AI Fabric Lossless Ethernet: RoCEv2, PFC, ECN & DCQCN",
        "headers": ["Mechanism", "Standard / Port", "Trigger / Scope", "Nexus 9000 Config / Tuning Rule"],
        "rows": [
            ["RoCEv2", "IBTA Annex A17 / **UDP 4791**", "L3 routable RDMA over IP/UDP", "Typically marked **DSCP 26 (AF31)** → **CoS 3** lossless queue"],
            ["PFC (Priority Flow Control)", "IEEE **802.1Qbb**", "Per-CoS hop-by-hop PAUSE (`XOFF`/`XON`)", "`pause pfc-cos 3` in `network-qos`; prevents tail drops during bursts"],
            ["ECN (Explicit Congestion)", "IETF **RFC 3168**", "IP TOS ECN bits `10/01` → marked `11` (CE)", "Configure WRED `ecn` threshold **LOWER** than PFC `XOFF`!"],
            ["DCQCN", "RoCEv2 Closed-Loop CC", "Receiver sends **CNP** to Sender upon CE", "Smoothly reduces sender injection rate before PFC pauses link"],
            ["PFC Watchdog", "Cisco NX-OS Guard", "Detects stuck PAUSE > watchdog timer", "`priority-flow-control watch-dog` drops stalled queue to stop pause storms"],
            ["Rail-Optimized Clos", "AI Backend Topology", "GPU `k` on all servers → Rail `k` Leaf", "Minimizes spine hops for NCCL All-Reduce collective traffic"],
            ["DLB / Flowlet Switching", "Nexus 9k Silicon One", "Dynamic path load balancing per flowlet", "Solves 5-tuple static ECMP hash polarization on elephant AI flows"],
            ["Nexus Dashboard Insights", "AI Fabric Telemetry", "Real-time PFC/ECN/microburst/queue depth", "Tracks GPU job stall correlation & optical FEC pre-FEC BER"],
        ],
        "notes_md": (
            "**DCAI 300-640 Critical Tuning Hierarchy:** Always verify `ECN min-threshold < ECN max-threshold < PFC XOFF`! "
            "Also ensure end-to-end **MTU 9216** across GPU NICs, leaf, and spine switches so 4 KB RoCEv2 payloads never fragment."
        ),
    },
    {
        "id": "CS_12",
        "domain_id": "T1",
        "category": "DELTA_2026",
        "title": "2026 Cisco CCNP 8-Track Active Portfolio & Feb 2 / Mar 19, 2026 EOL Migration Map",
        "headers": ["2026 Active Track", "Active Core Exam", "Active Concentration Papers", "Retired EOL Paper(s) (NOT Active)"],
        "rows": [
            ["T1 — Enterprise", "`350-401 ENCOR v1.2` (No Wireless, Mar 19, 2026)", "`300-410 ENARSI`, `300-415 ENSDWI`, `300-420 ENSLD`, `300-435 ENAUTO`, `300-440 ENCC`, `300-445 ENNA`", "`300-425 ENWLSD`, `300-430 ENWLSI` (moved to Wireless)"],
            ["T2 — Wireless (Relaunched)", "`350-101 WLCOR v1.0` (Mar 19, 2026)", "`300-110 WLSD`, `300-120 WLSI`", "Replaces legacy Enterprise Wireless concentrations"],
            ["T3 — Automation (ex-DevNet)", "`350-901 AUTOCOR v2.0` (Feb 3, 2026, 20% AI)", "`300-435 ENAUTO`, `300-635 DCNAUTO`", "Retired Feb 2, 2026: `DEVCOR v1.1`, `DEVOPS`, `DEVIOT`, `DEVWBX`, `CLAUTO`, `SPAUTO`, `SAUTO`"],
            ["T4 — Security", "`350-701 SCOR`", "`300-710 SNCF`, `300-715 SISE`, `300-720 SESA`, `300-725 SWSA`, `300-730 SVPN`, `300-740 SCAZT`, `300-745 SDSI`", "`300-735 SAUTO` retired Feb 2, 2026"],
            ["T5 — Data Center", "`350-601 DCCOR`", "`300-610 DCID`, `300-615 DCIT`, `300-620 DCACI`, `300-630 DCACIA`, `300-635 DCNAUTO`, **`300-640 DCAI` (GA Feb 2026)**", "Zero core removals; DCAI added for AI Fabrics"],
            ["T6 — Service Provider", "`350-501 SPCOR`", "`300-510 SPRI`, `300-515 SPVI`, `300-540 SPCNI`", "`300-535 SPAUTO` retired Feb 2, 2026"],
            ["T7 — Collaboration v2.0", "`350-801 CLCOR v2.0` (Feb 3, 2026)", "`300-815 CLACC`, `300-820 CLHCT`, Cloud Customer Experience", "Retired Feb 2, 2026: `300-810 CLICA`, `300-825 CLCNF`, `300-835 CLAUTO`"],
            ["T8 — Cybersecurity (ex-CyberOps)", "`350-201 CBRCOR` (Feb 3, 2026)", "`300-215 CBRFIR`, `300-220 CBTHD`", "Rebranded from CyberOps Professional (Feb 3, 2026)"],
        ],
        "notes_md": (
            "**Important Certification Rule:** Earning ANY active CCNP requires passing **1 Core exam (`350-xxx`) + 1 Concentration exam (`300-xxx`)** "
            "within the same track. Passing a Core exam also qualifies you to book the corresponding CCIE Lab Exam."
        ),
    },
]

CRAM_VAULT: list[dict[str, Any]] = [
    # --- EXAM_TRAP (18 items) ---
    {"id": "CRAM_01", "category": "EXAM_TRAP", "rank_order": 1, "title": "OSPF Stuck in EXSTART = IP MTU Mismatch", "body_md": "Neighbors reach 2-Way (Hello succeeds), then stall in `EXSTART/EXCHANGE` exchanging DBD packets when interface IP MTUs differ. `ip ospf mtu-ignore` suppresses the check, but matching L3 MTU on both ends is the real fix.", "mnemonic": "EXSTART = Exact Size (MTU) Check", "is_2026_delta": False},
    {"id": "CRAM_02", "category": "EXAM_TRAP", "rank_order": 2, "title": "EIGRP Feasibility Condition is STRICTLY Less Than (AD < FD)", "body_md": "A backup path with `AD == FD` is NEVER a Feasible Successor and NEVER eligible for `variance` unequal-cost load balancing. It MUST satisfy `AD < FD` strictly (RFC 7868).", "mnemonic": "Equal = Evil (Potential Loop)", "is_2026_delta": False},
    {"id": "CRAM_03", "category": "EXAM_TRAP", "rank_order": 3, "title": "BGP MED Only Compares Paths from the SAME Neighbor AS", "body_md": "By default (RFC 4271), Cisco BGP skips MED comparison when two paths arrive from different neighboring ASNs unless `bgp always-compare-med` is explicitly configured.", "mnemonic": "MED = Same Neighbor Only", "is_2026_delta": False},
    {"id": "CRAM_04", "category": "EXAM_TRAP", "rank_order": 4, "title": "RESTCONF Supports BOTH JSON and XML (Not JSON-Only!)", "body_md": "RFC 8040 explicitly mandates `application/yang-data+json` AND `application/yang-data+xml`. Only NETCONF (RFC 6241, TCP 830) is XML-only.", "mnemonic": "NETCONF=XML, RESTCONF=JSON+XML", "is_2026_delta": False},
    {"id": "CRAM_05", "category": "EXAM_TRAP", "rank_order": 5, "title": "IOS-XR eBGP Silently Drops 100% of Prefixes Without Route-Policy", "body_md": "Unlike IOS-XE/NX-OS, Cisco IOS-XR enforces RFC 8212 default-deny on eBGP peers. Session reaches `Established` with 0 prefixes received/sent until inbound and outbound `route-policy` statements are attached.", "mnemonic": "XR eBGP = Explicit RPL or Zero", "is_2026_delta": False},
    {"id": "CRAM_06", "category": "EXAM_TRAP", "rank_order": 6, "title": "CAPWAP Data (UDP 5247) is Unencrypted by Default", "body_md": "CAPWAP Control (UDP 5246) is ALWAYS DTLS-encrypted by default, whereas CAPWAP Data (UDP 5247) is cleartext unless Data DTLS is explicitly configured.", "mnemonic": "5246 Control = Crypted; 5247 Data = Default Clear", "is_2026_delta": False},
    {"id": "CRAM_07", "category": "EXAM_TRAP", "rank_order": 7, "title": "Root Guard + Loop Guard Cannot Coexist on One Interface", "body_md": "Root Guard protects Designated ports facing downstream switches; Loop Guard protects Root/Alternate ports facing upstream. Enabling one disables the other on the same IOS-XE interface.", "mnemonic": "Root Faces Down, Loop Faces Up", "is_2026_delta": False},
    {"id": "CRAM_08", "category": "EXAM_TRAP", "rank_order": 8, "title": "6 GHz Wi-Fi (Wi-Fi 6E/7) Forbids Open and WPA2", "body_md": "WPA2-PSK, WPA2-Enterprise, and legacy Open SSIDs are prohibited on 6 GHz. Only WPA3 (SAE/Enterprise) and OWE (Enhanced Open) with PMF (802.11w) Required are legal.", "mnemonic": "6 GHz = WPA3 or OWE + PMF Mandatory", "is_2026_delta": True},
    {"id": "CRAM_09", "category": "EXAM_TRAP", "rank_order": 9, "title": "Catalyst 9800 FlexConnect Requires `no local-site` in Site Tag", "body_md": "Attaching a Flex Profile alone does NOT convert an AP to FlexConnect mode. You must execute `no local-site` inside the `wireless tag site` definition.", "mnemonic": "No Local-Site = FlexConnect Light", "is_2026_delta": False},
    {"id": "CRAM_10", "category": "EXAM_TRAP", "rank_order": 10, "title": "BGP iBGP Does NOT Change NEXT_HOP", "body_md": "An edge router advertising an eBGP prefix into iBGP leaves the external ISP IP as `NEXT_HOP`. Internal routers reject the route unless `neighbor X next-hop-self` is set or the external transit link is in IGP.", "mnemonic": "iBGP Keeps External Next-Hop", "is_2026_delta": False},
    {"id": "CRAM_11", "category": "EXAM_TRAP", "rank_order": 11, "title": "Cisco SD-WAN Edges Do NOT Run IKE Between Each Other", "body_md": "WAN Edges (cEdge/vEdge) exchange symmetric IPsec keys inside OMP TLOC updates via the Controller (vSmart)—not peer-to-peer IKEv2.", "mnemonic": "OMP Distributes IPsec Keys", "is_2026_delta": False},
    {"id": "CRAM_12", "category": "EXAM_TRAP", "rank_order": 12, "title": "DCAI RoCEv2: ECN Threshold MUST Fire Before PFC XOFF", "body_md": "If PFC XOFF triggers at a lower buffer occupancy than WRED ECN marking, links pause blindly without sending DCQCN CNPs to throttle the GPU sender, causing pause storms.", "mnemonic": "ECN First, PFC Safety Net", "is_2026_delta": True},
    {"id": "CRAM_13", "category": "EXAM_TRAP", "rank_order": 13, "title": "OSPF External E1/E2 AD is 110 vs EIGRP External AD 170", "body_md": "In mutual redistribution, OSPF's lower AD (110) steals EIGRP external routes (AD 170) back into OSPF, creating suboptimal paths and domain routing loops unless tagged/adjusted.", "mnemonic": "EIGRP Ext 170 Loses to OSPF 110", "is_2026_delta": False},
    {"id": "CRAM_14", "category": "EXAM_TRAP", "rank_order": 14, "title": "FTD Prefilter `Fastpath` Skips Snort 3 Completely", "body_md": "Traffic matched by a Prefilter `Fastpath` rule bypasses IPS, Malware, URL, and SSL inspection. Use ACP `Trust` if you still need Snort AppID/TLS classification first.", "mnemonic": "Fastpath = Zero Snort", "is_2026_delta": False},
    {"id": "CRAM_15", "category": "EXAM_TRAP", "rank_order": 15, "title": "ACI Bridge Domain Is NOT a VLAN", "body_md": "An ACI Bridge Domain is a VXLAN-backed L2/SVI container inside a VRF. External 802.1Q VLANs bind to EPGs and have purely local leaf-port significance.", "mnemonic": "BD = Fabric L2 Container; VLAN = Local EPG Tag", "is_2026_delta": False},
    {"id": "CRAM_16", "category": "EXAM_TRAP", "rank_order": 16, "title": "BGP Communities Are NOT Sent by Default", "body_md": "Even if you set `set community no-export` in a route-map, IOS-XE strips all communities unless `neighbor X send-community` (or `send-community both`) is configured.", "mnemonic": "No `send-community` = Stripped!", "is_2026_delta": False},
    {"id": "CRAM_17", "category": "EXAM_TRAP", "rank_order": 17, "title": "IOS-XE `redistribute ...` into OSPF Drops Subnets Without `subnets`", "body_md": "Omitting the `subnets` keyword in `redistribute eigrp 100 subnets` causes IOS-XE OSPF to redistribute ONLY classful networks (`/8`, `/16`, `/24`) and silently drop all VLSM subnets!", "mnemonic": "OSPF Redistribute = Always Add `subnets`", "is_2026_delta": False},
    {"id": "CRAM_18", "category": "EXAM_TRAP", "rank_order": 18, "title": "Do NOT Power Off Compromised Host Before Volatile RAM Capture", "body_md": "Per RFC 3227 Order of Volatility (CBRFIR), pulling the power plug destroys decrypted memory payloads, fileless beacons, and active network sockets. Isolate on the network instead.", "mnemonic": "Isolate Network, Preserve RAM", "is_2026_delta": False},

    # --- MUST_MEMORIZE (18 items) ---
    {"id": "CRAM_19", "category": "MUST_MEMORIZE", "rank_order": 19, "title": "Core Administrative Distances", "body_md": "Connected `0`, Static `1`, EIGRP Summary `5`, eBGP `20`, EIGRP Int `90`, OSPF `110`, IS-IS `115`, RIP `120`, EIGRP Ext `170`, iBGP `200`, SD-WAN OMP `251`, Unreachable `255`.", "mnemonic": "0-1-5-20-90-110-115-120-170-200-251", "is_2026_delta": False},
    {"id": "CRAM_20", "category": "MUST_MEMORIZE", "rank_order": 20, "title": "Critical Network & Automation Ports", "body_md": "TACACS+ `TCP 49`, BGP `TCP 179`, HTTPS/RESTCONF `TCP 443`, IKE `UDP 500`, NAT-T `UDP 4500`, NETCONF `TCP 830`, RADIUS `UDP 1812/1813`, RADIUS CoA `UDP 1700/3799`, vPC Keepalive `UDP 3200`, VXLAN `UDP 4789`, RoCEv2 `UDP 4791`, SIP `5060/5061`, CAPWAP `UDP 5246/5247`.", "mnemonic": "830=NETCONF, 4789=VXLAN, 4791=RoCEv2", "is_2026_delta": True},
    {"id": "CRAM_21", "category": "MUST_MEMORIZE", "rank_order": 21, "title": "Key IP Protocol Numbers", "body_md": "ICMP=`1`, IGMP=`2`, TCP=`6`, UDP=`17`, GRE=`47`, ESP=`50`, AH=`51`, EIGRP=`88`, OSPF=`89`, PIM=`103`, VRRP=`112`.", "mnemonic": "47-50-51 (GRE-ESP-AH), 88-89 (EIGRP-OSPF)", "is_2026_delta": False},
    {"id": "CRAM_22", "category": "MUST_MEMORIZE", "rank_order": 22, "title": "Essential Multicast Addresses", "body_md": "All Hosts `224.0.0.1`, All Routers `224.0.0.2`, OSPF AllSPF `224.0.0.5`, OSPF DR/BDR `224.0.0.6`, EIGRP `224.0.0.10`, PIMv2 `224.0.0.13`, VRRP `224.0.0.18`, HSRP v1 `224.0.0.2` / v2 `224.0.0.102`, GLBP `224.0.0.102`, Auto-RP `224.0.1.39/40`.", "mnemonic": ".5/.6 OSPF, .10 EIGRP, .13 PIM, .18 VRRP, .102 HSRPv2", "is_2026_delta": False},
    {"id": "CRAM_23", "category": "MUST_MEMORIZE", "rank_order": 23, "title": "FHRP Virtual MAC Addresses", "body_md": "HSRPv1: `0000.0c07.acXX` (group 0–255). HSRPv2: `0000.0c9f.fXXX` (group 0–4095). VRRP: `0000.5e00.01XX`. GLBP: `0007.b400.XXYY` (XX=group, YY=AVF 01–04).", "mnemonic": "0c07.ac = HSRPv1 | 0c9f.f = HSRPv2 | 5e00.01 = VRRP", "is_2026_delta": False},
    {"id": "CRAM_24", "category": "MUST_MEMORIZE", "rank_order": 24, "title": "WLCOR v1.0 Blueprint Domain Weights (Mar 19, 2026)", "body_md": "RF Fundamentals `15%`, 802.11 Standards `10%`, Wireless Implementation `10%`, Operations `20%`, Client Connectivity `20%`, Monitoring `15%`, Automation & AI `10%`.", "mnemonic": "15-10-10-20-20-15-10 = 100%", "is_2026_delta": True},
    {"id": "CRAM_25", "category": "MUST_MEMORIZE", "rank_order": 25, "title": "RF Rule of 3s and 10s + Voice Wi-Fi Thresholds", "body_md": "`0 dBm = 1 mW`; `+3 dB = ×2`, `-3 dB = ÷2`, `+10 dB = ×10`, `-10 dB = ÷10`. Voice Wi-Fi SLA: `RSSI >= -67 dBm`, `SNR >= 25 dB`, `15–20%` cell overlap, `60%` 1st Fresnel clearance.", "mnemonic": "+3 Double, +10 Tenfold, -67/25 Voice", "is_2026_delta": False},
    {"id": "CRAM_26", "category": "MUST_MEMORIZE", "rank_order": 26, "title": "Default Segment Routing Global Block (SRGB)", "body_md": "Cisco IOS-XR & IOS-XE default SRGB is **`16000–23999`** (8,000 labels). MPLS Label = `16000 + Prefix-SID Index`. Always use identical SRGB across all SR-MPLS core nodes.", "mnemonic": "SRGB = 16000 + Index", "is_2026_delta": False},
    {"id": "CRAM_27", "category": "MUST_MEMORIZE", "rank_order": 27, "title": "Collaboration & Enterprise DSCP Decimal Values", "body_md": "EF (Voice) = `46`, CS6 (Routing) = `48`, AF41 (Video) = `34`, AF31 (RoCEv2/Critical) = `26`, CS3 (SIP Signaling) = `24`, AF21 = `18`, CS1 (Scavenger) = `8`, DF = `0`.", "mnemonic": "EF=46, AF41=34, AF31=26, CS3=24", "is_2026_delta": False},
    {"id": "CRAM_28", "category": "MUST_MEMORIZE", "rank_order": 28, "title": "OSPF Area Types & Allowed LSAs", "body_md": "Backbone/Normal: 1,2,3,4,5. Stub: 1,2,3 (+default T3). Totally Stubby: 1,2 (+default T3 only). NSSA: 1,2,3,7 (no auto default!). Totally NSSA: 1,2,7 (+default T3).", "mnemonic": "NSSA = No Auto Default (needs `default-information-originate`)", "is_2026_delta": False},
    {"id": "CRAM_29", "category": "MUST_MEMORIZE", "rank_order": 29, "title": "VXLAN EVPN 5 Route Types", "body_md": "RT1: Ethernet A-D (ESI). RT2: MAC/IP Host. RT3: IMET (BUM). RT4: Ethernet Segment (DF). RT5: IP Prefix (L3 Subnets).", "mnemonic": "1-AD, 2-MAC/IP, 3-BUM, 4-ES/DF, 5-Subnet", "is_2026_delta": False},
    {"id": "CRAM_30", "category": "MUST_MEMORIZE", "rank_order": 30, "title": "IEEE 802.11 Fast Roaming Standards (r / k / v / w)", "body_md": "`802.11r`: Fast BSS Transition (FT <50ms). `802.11k`: Neighbor Reports (Radio Measurement). `802.11v`: BSS Transition Management (client steering). `802.11w`: Protected Management Frames (PMF).", "mnemonic": "r=Rapid Auth, k=Know Neighbors, v=Vector Steer, w=Watch Mgmt Frames", "is_2026_delta": False},
    {"id": "CRAM_31", "category": "MUST_MEMORIZE", "rank_order": 31, "title": "Fibre Channel Well-Known Addresses & Login Order", "body_md": "Order: `FLOGI` (to `0xFFFFFE` Fabric Login) → `PLOGI` (to `0xFFFFFC` Name Server & target) → `PRLI` (Process Login for SCSI/NVMe). Management Server = `0xFFFFFA`.", "mnemonic": "FLOGI(FE) → PLOGI(FC) → PRLI", "is_2026_delta": False},
    {"id": "CRAM_32", "category": "MUST_MEMORIZE", "rank_order": 32, "title": "SIP Response Code Classes (RFC 3261)", "body_md": "`1xx` Provisional (`100 Trying`, `180 Ringing`, `183 Session Progress`), `2xx` Success (`200 OK`), `3xx` Redirection, `4xx` Client Error (`401/407 Auth`, `404`, `486 Busy`), `5xx` Server Error, `6xx` Global Failure.", "mnemonic": "1=Wait, 2=OK, 3=Move, 4=Caller Err, 5=Server Err, 6=Global Fail", "is_2026_delta": False},
    {"id": "CRAM_33", "category": "MUST_MEMORIZE", "rank_order": 33, "title": "RESTCONF & HTTP Status Codes", "body_md": "`200 OK`, `201 Created` (POST/PUT new), `204 No Content` (PUT/PATCH/DELETE success), `400 Bad Request`, `401 Unauthorized` (unauthenticated), `403 Forbidden` (no RBAC), `409 Conflict`, `415 Unsupported Media Type`, `429 Too Many Requests`.", "mnemonic": "401=Who are you? 403=Not allowed! 415=Wrong Content-Type!", "is_2026_delta": False},
    {"id": "CRAM_34", "category": "MUST_MEMORIZE", "rank_order": 34, "title": "RFC 3227 Digital Forensics Order of Volatility", "body_md": "1. CPU Registers/Cache → 2. Routing/ARP/Process Tables & RAM → 3. Temp FS (`/tmp`) → 4. Disk → 5. Remote Logs → 6. Physical/Archival media.", "mnemonic": "Registers → RAM → Temp → Disk → Remote", "is_2026_delta": False},
    {"id": "CRAM_35", "category": "MUST_MEMORIZE", "rank_order": 35, "title": "Cisco CCNP Recertification Formula", "body_md": "Every **3 years**: `80 CE credits`, OR `1 Core exam`, OR `2 Concentration exams`, OR `1 Concentration exam + 40 CE credits`.", "mnemonic": "80 CE = 1 Core = 2 Conc = 1 Conc + 40 CE", "is_2026_delta": True},
    {"id": "CRAM_36", "category": "MUST_MEMORIZE", "rank_order": 36, "title": "6 GHz Preferred Scanning Channels (PSC)", "body_md": "15 PSC channels in US 6 GHz band spaced every 80 MHz starting at Channel 5: `5, 21, 37, 53, 69, 85, 101, 117, 133, 149, 165, 181, 197, 213, 229` (`5 + 16n`).", "mnemonic": "Start at 5, Add 16", "is_2026_delta": True},

    # --- MNEMONIC (10 items) ---
    {"id": "CRAM_37", "category": "MNEMONIC", "rank_order": 37, "title": "BGP Best-Path Selection: N-WLLA-OMNI", "body_md": "**N**ext-Hop reachable → **W**eight → **L**ocal Pref → **L**ocally originated → **A**S_PATH → **O**rigin → **M**ED → **N**eighbor (eBGP>iBGP) → **I**GP metric.", "mnemonic": "N WLLA OMNI (We Love Oranges As Oranges Mean Pure Refreshment)", "is_2026_delta": False},
    {"id": "CRAM_38", "category": "MNEMONIC", "rank_order": 38, "title": "OSPF Neighbor States: Down-Attempt-Init-2Way-ExStart-Exchange-Loading-Full", "body_md": "Every OSPF neighbor traverses `Down → Attempt (NBMA) → Init → 2-Way → ExStart → Exchange → Loading → Full`.", "mnemonic": "Do All Interesting 2-Way Experts Exchange Loads Fully?", "is_2026_delta": False},
    {"id": "CRAM_39", "category": "MNEMONIC", "rank_order": 39, "title": "OSPF Adjacency Must-Match Checklist: H-A-M-S-A-N", "body_md": "**H**ello/Dead timers, **A**rea ID, **M**TU (ExStart), **S**ubnet mask (broadcast/NBMA), **A**uthentication, **N**SSA/Stub flag (plus unique Router ID!).", "mnemonic": "HAMSAN + Unique RID", "is_2026_delta": False},
    {"id": "CRAM_40", "category": "MNEMONIC", "rank_order": 40, "title": "Catalyst 9800 Three Tags: P-S-R", "body_md": "**P**olicy Tag (WLAN↔Policy Profile), **S**ite Tag (AP Join + Flex Profile + `local-site`), **R**F Tag (2.4/5/6 GHz RF Profiles).", "mnemonic": "PSR = Policy, Site, RF", "is_2026_delta": False},
    {"id": "CRAM_41", "category": "MNEMONIC", "rank_order": 41, "title": "Cisco ACI Logical Hierarchy: T-V-B-A-E", "body_md": "**T**enant → **V**RF → **B**ridge Domain → **A**pplication Profile → **E**PG (connected via Contracts).", "mnemonic": "TV BAE (Tenant-VRF-BD-AppProfile-EPG)", "is_2026_delta": False},
    {"id": "CRAM_42", "category": "MNEMONIC", "rank_order": 42, "title": "Cisco SD-WAN 4 Planes: O-M-C-D", "body_md": "**O**rchestration (Validator/vBond), **M**anagement (Manager/vManage), **C**ontrol (Controller/vSmart — OMP), **D**ata (WAN Edge/cEdge — IPsec/BFD).", "mnemonic": "OMCD = Validator, Manager, Controller, Edge", "is_2026_delta": False},
    {"id": "CRAM_43", "category": "MNEMONIC", "rank_order": 43, "title": "Pyramid of Pain (Bottom to Top): H-I-D-A-T-T", "body_md": "**H**ash values (Trivial) → **I**P addresses → **D**omains → **A**rtifacts (Net/Host) → **T**ools → **T**TPs (Tough!).", "mnemonic": "HIDATT (Target TTPs to hurt adversaries most)", "is_2026_delta": False},
    {"id": "CRAM_44", "category": "MNEMONIC", "rank_order": 44, "title": "EIGRP Packet Types: H-U-Q-R-A", "body_md": "1=**U**pdate, 3=**Q**uery, 4=**R**eply, 5=**H**ello, (ACK = Hello with Ack#). Updates, Queries, and Replies use RTP (Reliable Transport Protocol).", "mnemonic": "HUQRA (Hello/ACK unreliable; UQR reliable)", "is_2026_delta": False},
    {"id": "CRAM_45", "category": "MNEMONIC", "rank_order": 45, "title": "MPLS Inter-AS Options: A=VRF, B=VPNv4, C=MultiHop-RR", "body_md": "Option **A**: Back-to-Back VRFs on ASBRs; Option **B**: eBGP VPNv4 between ASBRs; Option **C**: eBGP Multihop VPNv4 between RRs + BGP-LU on ASBRs.", "mnemonic": "A=All-VRF, B=Border-VPNv4, C=Cloud-RR", "is_2026_delta": False},
    {"id": "CRAM_46", "category": "MNEMONIC", "rank_order": 46, "title": "Cisco ISE 4 Personas: P-M-P-P", "body_md": "**P**AN (Policy Admin), **M**nT (Monitoring/Logs), **P**SN (Policy Services — RADIUS/TACACS+/CoA), **p**xGrid (Context Broker).", "mnemonic": "PAN edits, MnT logs, PSN auths, pxGrid shares", "is_2026_delta": False},

    # --- VENDOR_MINDSET (10 items) ---
    {"id": "CRAM_47", "category": "VENDOR_MINDSET", "rank_order": 47, "title": "Cisco Prefers Standards + Controller Automation Over Manual CLI", "body_md": "When an architecture question compares manual switch-by-switch CLI vs Catalyst Center / ACI / SD-WAN / Ansible / Terraform, pick the scalable controller- or IaC-driven model.", "mnemonic": "Intent-Based & Idempotent Wins", "is_2026_delta": False},
    {"id": "CRAM_48", "category": "VENDOR_MINDSET", "rank_order": 48, "title": "Read the EXACT `show` Output — Never Assume Default State", "body_md": "Cisco CCNP questions embed subtle clues in `show` exhibits: a mismatched mask, `passive-interface`, `MTU 1400`, missing `send-community`, or `shutdown` on a subinterface. Check L1/L2 before L3!", "mnemonic": "Verify Exhibit Line-by-Line", "is_2026_delta": False},
    {"id": "CRAM_49", "category": "VENDOR_MINDSET", "rank_order": 49, "title": "Minimal-Change Surgical Fixes Beat Nuclear Rewrites", "body_md": "In troubleshooting items (ENARSI/DCIT/WLSI), Cisco favors the least disruptive fix that directly solves the root cause (e.g., adding `next-hop-self` or matching area flag) over rebuilding the whole protocol.", "mnemonic": "Surgical Root-Cause Fix First", "is_2026_delta": False},
    {"id": "CRAM_50", "category": "VENDOR_MINDSET", "rank_order": 50, "title": "No Back Button on Cisco Pearson VUE Exams", "body_md": "Cisco CCNP exams lock each question permanently once you click Next. Budget ~1.2 min/MCQ and ~4–6 min per hands-on Lab/Simlet; always save (`copy run start` / `commit`) in CLI lablets!", "mnemonic": "Commit & Save Before Clicking Next", "is_2026_delta": False},
    {"id": "CRAM_51", "category": "VENDOR_MINDSET", "rank_order": 51, "title": "Security: Defense-in-Depth + Zero Trust Over Perimeter-Only", "body_md": "Cisco Security (SCOR/SCAZT) always favors Identity + Device Posture (ISE/Duo) + Micro-segmentation (SGT/ACI Contracts) + Encrypted Visibility (ETA/TLS 1.3) over flat perimeter ACLs.", "mnemonic": "Verify Identity + Posture + SGT", "is_2026_delta": False},
    {"id": "CRAM_52", "category": "VENDOR_MINDSET", "rank_order": 52, "title": "AI Automation Requires Guardrails (HITL + Pre-Flight Validation)", "body_md": "In AUTOCOR v2.0 (20% AI), Cisco never rewards letting an LLM push unverified CLI directly to production. Always pair AI generation with GitOps PR review, pyATS/Batfish testing, and rollback.", "mnemonic": "AI Drafts → CI/CD Tests → Human Approves", "is_2026_delta": True},
    {"id": "CRAM_53", "category": "VENDOR_MINDSET", "rank_order": 53, "title": "Streaming Telemetry (gNMI/MDT) Over SNMP Polling", "body_md": "Across ENCOR, AUTOCOR, DCCOR, and SPCOR, Model-Driven Telemetry (YANG + gRPC/gNMI) is Cisco's answer for sub-second visibility at scale over legacy SNMP MIB polling.", "mnemonic": "Push YANG > Poll SNMP", "is_2026_delta": False},
    {"id": "CRAM_54", "category": "VENDOR_MINDSET", "rank_order": 54, "title": "Prefer LACP (802.3ad) & RSTP/MSTP Over Legacy Proprietary Modes", "body_md": "Unless specifically asked for Cisco-proprietary features, Cisco 2026 blueprints favor standards-based LACP (`active`), IKEv2, Segment Routing, OpenConfig YANG, and WPA3.", "mnemonic": "Open Standards First", "is_2026_delta": False},
    {"id": "CRAM_55", "category": "VENDOR_MINDSET", "rank_order": 55, "title": "Symmetric IRB & Clos Spine-Leaf Over Legacy 3-Tier STP in Data Centers", "body_md": "For modern DC designs (DCCOR/DCID/DCAI), choose ECMP L3 Spine-Leaf with VXLAN BGP EVPN (or ACI) over STP-blocked L2 aggregation loops.", "mnemonic": "L3 Underlay + EVPN Overlay", "is_2026_delta": False},
    {"id": "CRAM_56", "category": "VENDOR_MINDSET", "rank_order": 56, "title": "Voice/Video Troubleshooting Starts at Signaling vs Media Separation", "body_md": "In CLCOR v2.0, if a call connects (`200 OK` + `ACK`) but has one-way or no audio, signaling succeeded—diagnose RTP/SRTP firewalls, NAT/SDP IP rewriting, or CUBE media flow-through.", "mnemonic": "Connects + No Audio = RTP/SDP Issue", "is_2026_delta": False},

    # --- DELTA_2026 (10 items) ---
    {"id": "CRAM_57", "category": "DELTA_2026", "rank_order": 57, "title": "ENCOR v1.2 (Mar 19, 2026): Wireless Completely Removed", "body_md": "`350-401 ENCOR v1.2` removed all Wi-Fi/RF/CAPWAP/WLC objectives on March 19, 2026 and shifted them to `350-101 WLCOR v1.0`. Focus ENCOR study on wired campus, routing, SD-Access, SD-WAN, QoS, and automation.", "mnemonic": "ENCOR v1.2 = Pure Wired/Overlay/Routing", "is_2026_delta": True},
    {"id": "CRAM_58", "category": "DELTA_2026", "rank_order": 58, "title": "Relaunched CCNP Wireless (Mar 19, 2026): WLCOR + WLSD + WLSI", "body_md": "Standalone CCNP Wireless launches with `350-101 WLCOR v1.0` core + `300-110 WLSD` (Design) and `300-120 WLSI` (Implementation), replacing retired Enterprise exams `300-425 ENWLSD` and `300-430 ENWLSI`.", "mnemonic": "WLCOR 350-101 = New Wireless Core", "is_2026_delta": True},
    {"id": "CRAM_59", "category": "DELTA_2026", "rank_order": 59, "title": "CCNP Automation (Feb 3, 2026): AUTOCOR v2.0 Replaces DevNet DEVCOR", "body_md": "`350-901 AUTOCOR v2.0` rebrands DevNet Professional into CCNP Automation and introduces a **20% AI in Network Automation** domain alongside Ansible, Terraform, YANG/RESTCONF, and Python CI/CD.", "mnemonic": "AUTOCOR v2.0 = ex-DEVCOR + 20% AI", "is_2026_delta": True},
    {"id": "CRAM_60", "category": "DELTA_2026", "rank_order": 60, "title": "Retired Feb 2, 2026 DevNet & Automation Concentrations", "body_md": "Retired on Feb 2, 2026: `300-910 DEVOPS`, `300-915 DEVIOT`, `300-920 DEVWBX`, `300-835 CLAUTO`, `300-535 SPAUTO`, and `300-735 SAUTO`. Active CCNP Automation concentrations are `300-435 ENAUTO` and `300-635 DCNAUTO`.", "mnemonic": "Only ENAUTO + DCNAUTO Remain", "is_2026_delta": True},
    {"id": "CRAM_61", "category": "DELTA_2026", "rank_order": 61, "title": "DCAI (300-640, GA Feb 2026): New CCNP Data Center AI Concentration", "body_md": "`300-640 DCAI` tests designing and operating Cisco AI Infrastructure: Lossless Ethernet RoCEv2 (UDP 4791), PFC (802.1Qbb), ECN/DCQCN, PFC Watchdog, Rail-Optimized Clos, UCS X-Series GPU clusters, and Nexus Dashboard Insights.", "mnemonic": "DCAI = RoCEv2 + PFC + ECN + GPU Clos", "is_2026_delta": True},
    {"id": "CRAM_62", "category": "DELTA_2026", "rank_order": 62, "title": "Collaboration v2.0 (Feb 3, 2026): CLCOR v2.0 + CLACC + CLHCT + CCE", "body_md": "Updated Feb 3, 2026: `350-801 CLCOR v2.0` + `300-815 CLACC`, `300-820 CLHCT`, and Cloud Customer Experience replace retired `300-810 CLICA`, `300-825 CLCNF`, and `300-835 CLAUTO`.", "mnemonic": "Collab v2.0 = Webex Hybrid + Cloud CX", "is_2026_delta": True},
    {"id": "CRAM_63", "category": "DELTA_2026", "rank_order": 63, "title": "CCNP Cybersecurity (Feb 3, 2026): Rebranded from CyberOps Professional", "body_md": "CyberOps Professional became **CCNP Cybersecurity** (`350-201 CBRCOR` + `300-215 CBRFIR` + `300-220 CBTHD`), unifying Cisco's 8 professional tracks under the CCNP umbrella.", "mnemonic": "CyberOps Pro → CCNP Cybersecurity", "is_2026_delta": True},
    {"id": "CRAM_64", "category": "DELTA_2026", "rank_order": 64, "title": "Wi-Fi 7 (802.11be) & 6 GHz AFC Join WLCOR v1.0 Core", "body_md": "WLCOR v1.0 adds 802.11be (320 MHz channels, 4096-QAM, Multi-Link Operation MLO, Multi-RU puncturing), 6 GHz LPI vs Standard Power (AFC database), and AI-Enhanced RRM.", "mnemonic": "Wi-Fi 7 = 320MHz + 4K-QAM + MLO", "is_2026_delta": True},
    {"id": "CRAM_65", "category": "DELTA_2026", "rank_order": 65, "title": "ENCC (300-440) & ENNA (300-445) Modernize CCNP Enterprise", "body_md": "Beyond ENARSI/ENSDWI, Enterprise adds `300-440 ENCC` (AWS/Azure/GCP multi-cloud connectivity & Cloud OnRamp) and `300-445 ENNA` (ThousandEyes + Catalyst Center full-stack network assurance).", "mnemonic": "ENCC=MultiCloud, ENNA=ThousandEyes Assurance", "is_2026_delta": True},
    {"id": "CRAM_66", "category": "DELTA_2026", "rank_order": 66, "title": "Security Modern Concentrations: SCAZT (300-740) & SDSI (300-745)", "body_md": "CCNP Security expands beyond on-prem appliances with `300-740 SCAZT` (Cisco Secure Access SSE, ZTNA, Duo, SWG, CASB) and `300-745 SDSI` (holistic security architecture design).", "mnemonic": "SCAZT = Cloud SSE/ZTNA; SDSI = Sec Design", "is_2026_delta": True},
]


def _lab(
    lab_id: str,
    domain_id: str,
    track: str,
    paper_code: str,
    title: str,
    os_type: str,
    mode: str,
    difficulty: int,
    time_limit_min: int,
    device_name: str,
    prompt: str,
    running_config: str,
    scenario_md: str,
    steps: list[dict[str, Any]],
    hint: str,
    solution_md: str,
) -> dict[str, Any]:
    return {
        "id": lab_id,
        "domain_id": domain_id,
        "track": track,
        "title": title,
        "mode": mode,
        "difficulty": difficulty,
        "time_limit_min": time_limit_min,
        "scenario_md": scenario_md,
        "initial_state": {
            "os_type": os_type,
            "device_name": device_name,
            "prompt": prompt,
            "paper_code": paper_code,
            "running_config": running_config,
        },
        "steps": steps,
        "expected_rules": {
            "paper_code": paper_code,
            "os_type": os_type,
            "min_pass_pct": 80,
            "step_count": len(steps),
            "total_points": sum(int(s["points"]) for s in steps),
        },
        "hint": hint,
        "solution_md": solution_md,
    }


LABS: list[dict[str, Any]] = [
    # --- T1 ENTERPRISE (IOS-XE: 10 labs) ---
    _lab(
        "LAB_01", "T1", "Enterprise", "350-401",
        "IOS-XE: MSTP Region Alignment, Root Priority & BPDU Guard",
        "IOS-XE", "CLI_LABLET", 3, 15, "CAT9500-CORE1", "CAT9500-CORE1(config)#",
        "spanning-tree mode rapid-pvst\ninterface Gi1/0/1\n switchport mode access",
        "Migrate `CAT9500-CORE1` from Rapid PVST+ to MSTP region `CORP-MST` (revision `5`), map VLANs `10,20` to Instance 1 and VLANs `30,40` to Instance 2, set Instance 1 as primary root, and enable global PortFast edge BPDU Guard.",
        [
            {"instruction": "Switch spanning-tree mode to MST", "expected_pattern": r"spanning-tree\s+mode\s+mst", "hint": "Use `spanning-tree mode mst`", "points": 20},
            {"instruction": "Set MST region name CORP-MST and revision 5", "expected_pattern": r"name\s+CORP-MST[\s\S]*revision\s+5", "hint": "Enter `spanning-tree mst configuration`, then `name CORP-MST` and `revision 5`", "points": 30},
            {"instruction": "Map VLANs 10,20 to instance 1 and 30,40 to instance 2", "expected_pattern": r"instance\s+1\s+vlan\s+10,20[\s\S]*instance\s+2\s+vlan\s+30,40", "hint": "Use `instance <id> vlan <list>`", "points": 25},
            {"instruction": "Configure MST instance 1 primary root and global edge BPDU Guard", "expected_pattern": r"spanning-tree\s+mst\s+1\s+root\s+primary[\s\S]*bpduguard\s+default", "hint": "Use `spanning-tree mst 1 root primary` and `spanning-tree portfast edge bpduguard default`", "points": 25},
        ],
        "MST requires identical region name, revision number, and VLAN-to-instance mapping on every switch in the region.",
        "```ios\nspanning-tree mode mst\nspanning-tree mst configuration\n name CORP-MST\n revision 5\n instance 1 vlan 10,20\n instance 2 vlan 30,40\nexit\nspanning-tree mst 1 root primary\nspanning-tree portfast edge bpduguard default\n```",
    ),
    _lab(
        "LAB_02", "T1", "Enterprise", "350-401",
        "IOS-XE: OSPFv2 Totally NSSA with ABR Summarization & MD5 Auth",
        "IOS-XE", "CLI_LABLET", 3, 15, "R1-ABR", "R1-ABR(config)#",
        "router ospf 1\n router-id 1.1.1.1\n network 10.20.0.0 0.0.3.255 area 20",
        "Convert Area 20 on ABR `R1-ABR` into a Totally NSSA (`no-summary`), summarize Area 20 prefixes `10.20.0.0/22` toward Area 0, set reference bandwidth to 100 Gbps, and enable MD5 authentication on `Gi0/0/0`.",
        [
            {"instruction": "Configure reference bandwidth to 100 Gbps (100000 Mbps)", "expected_pattern": r"auto-cost\s+reference-bandwidth\s+100000", "hint": "Unit is Mbps: `100000`", "points": 25},
            {"instruction": "Configure Area 20 as Totally NSSA", "expected_pattern": r"area\s+20\s+nssa\s+no-summary", "hint": "Use `area 20 nssa no-summary` on the ABR", "points": 25},
            {"instruction": "Summarize Area 20 as 10.20.0.0/22", "expected_pattern": r"area\s+20\s+range\s+10\.20\.0\.0\s+255\.255\.252\.0", "hint": "Use `area 20 range 10.20.0.0 255.255.252.0`", "points": 25},
            {"instruction": "Enable OSPF MD5 authentication on Gi0/0/0", "expected_pattern": r"ip\s+ospf\s+authentication\s+message-digest", "hint": "Apply `ip ospf authentication message-digest` and key under `interface Gi0/0/0`", "points": 25},
        ],
        "ABR summarization uses `area <id> range`; ASBR external summarization uses `summary-address`.",
        "```ios\nrouter ospf 1\n auto-cost reference-bandwidth 100000\n area 20 nssa no-summary\n area 20 range 10.20.0.0 255.255.252.0\ninterface GigabitEthernet0/0/0\n ip ospf authentication message-digest\n ip ospf message-digest-key 1 md5 C1sco#2026\n```",
    ),
    _lab(
        "LAB_03", "T1", "Enterprise", "350-401",
        "IOS-XE: Troubleshoot OSPF ExStart MTU Mismatch & Point-to-Point Fix",
        "IOS-XE", "TROUBLESHOOT", 3, 12, "R2-WAN", "R2-WAN(config)#",
        "interface Gi0/0/1\n ip address 10.1.2.2 255.255.255.252\n ip mtu 1400\n ip ospf 1 area 0",
        "R2-WAN is stuck in `EXSTART/BDR` with R1 (which uses default MTU 1500 and point-to-point network type). Fix the root cause cleanly on `Gi0/0/1` without using `mtu-ignore`, set OSPF network type to point-to-point, and verify `FULL` adjacency.",
        [
            {"instruction": "Restore interface IP MTU to 1500 on Gi0/0/1", "expected_pattern": r"(ip\s+mtu\s+1500|no\s+ip\s+mtu)", "hint": "Remove the 1400 MTU override or set `ip mtu 1500`", "points": 40},
            {"instruction": "Set OSPF network type to point-to-point", "expected_pattern": r"ip\s+ospf\s+network\s+point-to-point", "hint": "Avoids DR/BDR election mismatch on /30 links", "points": 35},
            {"instruction": "Verify OSPF neighbor state", "expected_pattern": r"show\s+ip\s+ospf\s+neighbor", "hint": "Run `show ip ospf neighbor`", "points": 25},
        ],
        "Matching actual IP MTU fixes both control-plane ExStart AND data-plane fragmentation.",
        "```ios\ninterface GigabitEthernet0/0/1\n no ip mtu\n ip ospf network point-to-point\nend\nshow ip ospf neighbor\n```",
    ),
    _lab(
        "LAB_04", "T1", "Enterprise", "350-401",
        "IOS-XE: eBGP Outbound Traffic Engineering via LOCAL_PREF & Community Propagation",
        "IOS-XE", "CLI_LABLET", 4, 18, "EDGE-BGP1", "EDGE-BGP1(config)#",
        "router bgp 65100\n neighbor 198.51.100.1 remote-as 65200\n neighbor 10.255.0.2 remote-as 65100",
        "On `EDGE-BGP1` (AS 65100), prefer ISP-A (`198.51.100.1`) for all outbound traffic AS-wide by setting `LOCAL_PREF 200` inbound via route-map `PREF-ISPA`, set `next-hop-self` toward iBGP peer `10.255.0.2`, and enable community propagation.",
        [
            {"instruction": "Create route-map PREF-ISPA setting local-preference 200", "expected_pattern": r"route-map\s+PREF-ISPA\s+permit\s+10[\s\S]*set\s+local-preference\s+200", "hint": "Use `set local-preference 200` inside `route-map PREF-ISPA`", "points": 35},
            {"instruction": "Apply PREF-ISPA inbound on neighbor 198.51.100.1", "expected_pattern": r"neighbor\s+198\.51\.100\.1\s+route-map\s+PREF-ISPA\s+in", "hint": "Apply inbound on eBGP peer", "points": 25},
            {"instruction": "Configure next-hop-self toward iBGP peer 10.255.0.2", "expected_pattern": r"neighbor\s+10\.255\.0\.2\s+next-hop-self", "hint": "Ensures internal peers can resolve eBGP next hops", "points": 20},
            {"instruction": "Enable sending standard and extended BGP communities to 10.255.0.2", "expected_pattern": r"neighbor\s+10\.255\.0\.2\s+send-community(\s+both)?", "hint": "BGP strips communities unless `send-community` is enabled", "points": 20},
        ],
        "LOCAL_PREF is evaluated at Step 2 and propagates throughout the entire local AS.",
        "```ios\nroute-map PREF-ISPA permit 10\n set local-preference 200\nrouter bgp 65100\n neighbor 198.51.100.1 route-map PREF-ISPA in\n neighbor 10.255.0.2 next-hop-self\n neighbor 10.255.0.2 send-community both\n```",
    ),
    _lab(
        "LAB_05", "T1", "Enterprise", "300-410",
        "IOS-XE (ENARSI): EIGRP Named Mode, Unequal-Cost Variance & Stub Router",
        "IOS-XE", "CLI_LABLET", 4, 15, "BRANCH-R4", "BRANCH-R4(config)#",
        "! Blank EIGRP config; Gi0/0/0=10.1.4.2/30, Gi0/0/1=10.2.4.2/30, Lo0=10.4.4.4/32",
        "Configure EIGRP Named Mode `CORP` (IPv4 unicast AS 100) advertising `10.0.0.0`, enable unequal-cost load balancing (`variance 2`) for Feasible Successors, make `BRANCH-R4` an EIGRP stub (`connected summary`), and suppress Hellos on `Loopback0`.",
        [
            {"instruction": "Enter EIGRP Named Mode CORP for IPv4 unicast AS 100", "expected_pattern": r"router\s+eigrp\s+CORP[\s\S]*address-family\s+ipv4\s+unicast\s+autonomous-system\s+100", "hint": "Use `router eigrp CORP` then `address-family ipv4 unicast autonomous-system 100`", "points": 30},
            {"instruction": "Configure variance 2 under topology base", "expected_pattern": r"topology\s+base[\s\S]*variance\s+2", "hint": "In Named Mode, `variance` lives under `topology base`", "points": 25},
            {"instruction": "Configure EIGRP stub connected summary", "expected_pattern": r"eigrp\s+stub\s+connected\s+summary", "hint": "Limits SIA Query scope", "points": 25},
            {"instruction": "Set Loopback0 as passive under af-interface", "expected_pattern": r"af-interface\s+Loopback0[\s\S]*passive-interface", "hint": "Use `af-interface Loopback0` → `passive-interface`", "points": 20},
        ],
        "Named Mode splits commands across `af-interface`, `topology base`, and `address-family` submodes.",
        "```ios\nrouter eigrp CORP\n address-family ipv4 unicast autonomous-system 100\n  af-interface Loopback0\n   passive-interface\n  exit-af-interface\n  topology base\n   variance 2\n  exit-af-topology\n  eigrp stub connected summary\n  network 10.0.0.0\n```",
    ),
    _lab(
        "LAB_06", "T1", "Enterprise", "300-410",
        "IOS-XE (ENARSI): Loop-Free Mutual Redistribution (OSPF ↔ EIGRP) with Route Tags",
        "IOS-XE", "CLI_LABLET", 5, 20, "ASBR-REDIST1", "ASBR-REDIST1(config)#",
        "router ospf 1\n network 10.0.0.0 0.0.255.255 area 0\nrouter eigrp 100\n network 172.16.0.0",
        "Prevent dual-ASBR routing loops on `ASBR-REDIST1`: deny tag `110` when redistributing EIGRP→OSPF (tag outgoing routes `90` with `subnets`), deny tag `90` when redistributing OSPF→EIGRP (tag outgoing routes `110` with seed metric), and raise OSPF external AD to `175`.",
        [
            {"instruction": "Build route-map EIGRP-TO-OSPF denying tag 110 and setting tag 90", "expected_pattern": r"route-map\s+EIGRP-TO-OSPF\s+deny\s+10[\s\S]*match\s+tag\s+110[\s\S]*set\s+tag\s+90", "hint": "Deny previously OSPF-tagged routes, permit and tag 90", "points": 30},
            {"instruction": "Redistribute EIGRP 100 into OSPF with subnets and route-map", "expected_pattern": r"redistribute\s+eigrp\s+100\s+subnets\s+route-map\s+EIGRP-TO-OSPF", "hint": "Never forget `subnets`!", "points": 25},
            {"instruction": "Raise OSPF external AD to 175", "expected_pattern": r"distance\s+ospf\s+external\s+175", "hint": "Prevents OSPF (110) overriding EIGRP external (170)", "points": 25},
            {"instruction": "Redistribute OSPF 1 into EIGRP 100 with seed metric and route-map", "expected_pattern": r"redistribute\s+ospf\s+1\s+metric\s+\d+[\s\S]*route-map\s+OSPF-TO-EIGRP", "hint": "EIGRP needs a 5-part seed metric (`metric 100000 10 255 1 1500`)", "points": 20},
        ],
        "Always pair bidirectional route-tagging with `distance ospf external 175` when redistributing between OSPF and EIGRP.",
        "```ios\nroute-map EIGRP-TO-OSPF deny 10\n match tag 110\nroute-map EIGRP-TO-OSPF permit 20\n set tag 90\nroute-map OSPF-TO-EIGRP deny 10\n match tag 90\nroute-map OSPF-TO-EIGRP permit 20\n set tag 110\nrouter ospf 1\n redistribute eigrp 100 subnets route-map EIGRP-TO-OSPF\n distance ospf external 175\nrouter eigrp 100\n redistribute ospf 1 metric 100000 10 255 1 1500 route-map OSPF-TO-EIGRP\n```",
    ),
    _lab(
        "LAB_07", "T1", "Enterprise", "300-410",
        "IOS-XE (ENARSI): DMVPN Phase 3 Hub & Spoke with NHRP Redirect/Shortcut",
        "IOS-XE", "CLI_LABLET", 4, 15, "DMVPN-HUB1", "DMVPN-HUB1(config-if)#",
        "interface Tunnel0\n ip address 172.31.0.1 255.255.255.0\n tunnel source GigabitEthernet0/0/0\n tunnel mode gre multipoint",
        "Complete DMVPN Phase 3 on `DMVPN-HUB1` `Tunnel0`: configure NHRP network-id `100`, NHRP authentication `C1scoNHRP`, dynamic mapping (`ip nhrp map multicast dynamic`), enable Phase 3 `ip nhrp redirect`, and attach IPsec profile `DMVPN-SEC`.",
        [
            {"instruction": "Set NHRP network-id 100 and authentication", "expected_pattern": r"ip\s+nhrp\s+network-id\s+100[\s\S]*ip\s+nhrp\s+authentication\s+C1scoNHRP", "hint": "Configure `ip nhrp network-id` and `ip nhrp authentication`", "points": 25},
            {"instruction": "Enable dynamic multicast mapping on Hub", "expected_pattern": r"ip\s+nhrp\s+map\s+multicast\s+dynamic", "hint": "Allows dynamic IGP multicast to registered spokes", "points": 25},
            {"instruction": "Enable DMVPN Phase 3 NHRP redirect on Hub", "expected_pattern": r"ip\s+nhrp\s+redirect", "hint": "Hub uses `ip nhrp redirect`; spokes use `ip nhrp shortcut`", "points": 25},
            {"instruction": "Apply IPsec profile DMVPN-SEC", "expected_pattern": r"tunnel\s+protection\s+ipsec\s+profile\s+DMVPN-SEC", "hint": "Bind IPsec to Tunnel0", "points": 25},
        ],
        "DMVPN Phase 3 allows hub route summarization while still triggering direct spoke-to-spoke tunnels via NHRP Redirect/Shortcut.",
        "```ios\ninterface Tunnel0\n ip nhrp network-id 100\n ip nhrp authentication C1scoNHRP\n ip nhrp map multicast dynamic\n ip nhrp redirect\n tunnel protection ipsec profile DMVPN-SEC\n```",
    ),
    _lab(
        "LAB_08", "T1", "Enterprise", "300-415",
        "IOS-XE (ENSDWI): Catalyst SD-WAN cEdge Control Plane, OMP & App-Aware BFD Audit",
        "IOS-XE", "TROUBLESHOOT", 3, 15, "CEDGE-BR05", "CEDGE-BR05#",
        "! cEdge reports intermittent VoIP drops over biz-internet transport",
        "Verify `CEDGE-BR05` Catalyst SD-WAN control connections to Validator/Controller, inspect OMP TLOCs and routes, verify BFD tunnel loss/latency/jitter stats, and confirm the active centralized policy pushed from Controller (vSmart).",
        [
            {"instruction": "Inspect active DTLS/TLS control connections", "expected_pattern": r"show\s+sdwan\s+control\s+connections", "hint": "Use `show sdwan control connections`", "points": 25},
            {"instruction": "Verify OMP TLOC advertisements", "expected_pattern": r"show\s+sdwan\s+omp\s+tlocs", "hint": "Inspect System IP, Color, Encap", "points": 25},
            {"instruction": "Check BFD sessions and App-Aware SLA metrics", "expected_pattern": r"show\s+sdwan\s+(bfd\s+sessions|app-route\s+stats)", "hint": "Use `show sdwan bfd sessions` or `show sdwan app-route stats`", "points": 25},
            {"instruction": "Inspect policy pushed from vSmart Controller", "expected_pattern": r"show\s+sdwan\s+policy\s+from-vsmart", "hint": "Verify centralized AAR/control policy", "points": 25},
        ],
        "IOS-XE Catalyst SD-WAN commands prefix operational queries with `show sdwan ...`.",
        "```ios\nshow sdwan control connections\nshow sdwan omp tlocs\nshow sdwan bfd sessions\nshow sdwan app-route stats\nshow sdwan policy from-vsmart\n```",
    ),
    _lab(
        "LAB_09", "T1", "Enterprise", "300-440",
        "IOS-XE (ENCC): Cloud IPsec/BGP Tunnel with MTU/MSS Clamping to AWS Transit Gateway",
        "IOS-XE", "CLI_LABLET", 3, 15, "C8000V-CLOUD1", "C8000V-CLOUD1(config)#",
        "interface Tunnel100\n ip address 169.254.10.2 255.255.255.252\n tunnel source Gi1\n tunnel destination 52.14.20.10",
        "Harden `Tunnel100` peering with AWS TGW (AS 64512): set IP MTU to `1400`, clamp TCP MSS to `1360`, configure eBGP peering to `169.254.10.1`, and enable BGP fast-external-fallover / BFD or 10/30 keepalive timers.",
        [
            {"instruction": "Set IP MTU 1400 and TCP MSS 1360 on Tunnel100", "expected_pattern": r"ip\s+mtu\s+1400[\s\S]*ip\s+tcp\s+adjust-mss\s+1360", "hint": "Prevents cloud PMTUD black holes over IPsec", "points": 40},
            {"instruction": "Configure eBGP neighbor 169.254.10.1 remote-as 64512", "expected_pattern": r"neighbor\s+169\.254\.10\.1\s+remote-as\s+64512", "hint": "Standard AWS BGP peer ASN", "points": 30},
            {"instruction": "Set AWS-recommended BGP timers 10 30 on neighbor", "expected_pattern": r"neighbor\s+169\.254\.10\.1\s+timers\s+10\s+30", "hint": "AWS Site-to-Site VPN uses 10s keepalive / 30s hold", "points": 30},
        ],
        "Always clamp MSS to `MTU - 40` (1400 - 40 = 1360) on cloud IPsec VTIs.",
        "```ios\ninterface Tunnel100\n ip mtu 1400\n ip tcp adjust-mss 1360\nrouter bgp 65001\n neighbor 169.254.10.1 remote-as 64512\n neighbor 169.254.10.1 timers 10 30\n```",
    ),
    _lab(
        "LAB_10", "T1", "Enterprise", "300-445",
        "IOS-XE (ENNA): Model-Driven Telemetry (gRPC Dial-Out) & IP SLA/NetFlow Assurance",
        "IOS-XE", "CLI_LABLET", 3, 15, "CAT9300-ACC1", "CAT9300-ACC1(config)#",
        "netconf-yang\n! Collector at 10.200.1.50:57500",
        "Configure IOS-XE Model-Driven Telemetry subscription `101` streaming `yang-push` XPath `/interfaces-ios-xe-oper:interfaces/interface/statistics` every 10 seconds (`1000` centiseconds) via `encode-kvgpb` over `grpc-tcp` to `10.200.1.50` port `57500`.",
        [
            {"instruction": "Create telemetry ietf subscription 101 with kvgpb encoding", "expected_pattern": r"telemetry\s+ietf\s+subscription\s+101[\s\S]*encoding\s+encode-kvgpb", "hint": "Use `telemetry ietf subscription 101` and `encoding encode-kvgpb`", "points": 30},
            {"instruction": "Configure yang-push stream and interface statistics XPath filter", "expected_pattern": r"filter\s+xpath\s+/interfaces-ios-xe-oper:interfaces/interface/statistics[\s\S]*stream\s+yang-push", "hint": "Specify `filter xpath` and `stream yang-push`", "points": 35},
            {"instruction": "Set periodic 10s update-policy and gRPC receiver", "expected_pattern": r"update-policy\s+periodic\s+1000[\s\S]*receiver\s+ip\s+address\s+10\.200\.1\.50\s+57500\s+protocol\s+grpc-tcp", "hint": "10 seconds = 1000 centiseconds", "points": 35},
        ],
        "IOS-XE MDT periodic interval is specified in centiseconds (1/100th of a second).",
        "```ios\ntelemetry ietf subscription 101\n encoding encode-kvgpb\n filter xpath /interfaces-ios-xe-oper:interfaces/interface/statistics\n stream yang-push\n update-policy periodic 1000\n receiver ip address 10.200.1.50 57500 protocol grpc-tcp\n```",
    ),

    # --- T2 WIRELESS (WLC-9800: 4 labs) ---
    _lab(
        "LAB_11", "T2", "Wireless", "350-101",
        "WLC-9800 (WLCOR): 6 GHz Wi-Fi 6E/7 WPA3-Enterprise WLAN & PSC RF Profile",
        "WLC-9800", "CLI_LABLET", 3, 15, "C9800-WLC1", "C9800-WLC1(config)#",
        "! Catalyst 9800-40 IOS-XE 17.15 — Deploy 6 GHz compliant WLAN",
        "Create a 6 GHz RF Profile `CORP-6G-RF` using 80 MHz channels and PSC-only discovery (`channel psc-only`), and configure WLAN `CORP-6E` (ID 20) with mandatory WPA3 (`security wpa wpa3`) and PMF Required (`security pmf mandatory`).",
        [
            {"instruction": "Create 6 GHz RF Profile with 80 MHz width and PSC-only", "expected_pattern": r"ap\s+dot11\s+6ghz\s+rf-profile\s+CORP-6G-RF[\s\S]*channel\s+width\s+80[\s\S]*channel\s+psc-only", "hint": "Use `ap dot11 6ghz rf-profile CORP-6G-RF`", "points": 35},
            {"instruction": "Create WLAN CORP-6E ID 20 with WPA3 security", "expected_pattern": r"wlan\s+CORP-6E\s+20\s+CORP-6E[\s\S]*security\s+wpa\s+wpa3", "hint": "6 GHz mandates WPA3 or OWE", "points": 35},
            {"instruction": "Enforce mandatory PMF (802.11w) and enable WLAN", "expected_pattern": r"security\s+pmf\s+mandatory[\s\S]*no\s+shutdown", "hint": "PMF mandatory is required on 6 GHz", "points": 30},
        ],
        "Legacy Open and WPA2 WLANs will never broadcast on 6 GHz radios.",
        "```ios\nap dot11 6ghz rf-profile CORP-6G-RF\n channel width 80\n channel psc-only\n no shutdown\nwlan CORP-6E 20 CORP-6E\n security wpa wpa3\n security pmf mandatory\n no shutdown\n```",
    ),
    _lab(
        "LAB_12", "T2", "Wireless", "300-120",
        "WLC-9800 (WLSI): FlexConnect Local Switching via Site Tag & Policy Profile",
        "WLC-9800", "CLI_LABLET", 3, 15, "C9800-WLC1", "C9800-WLC1(config)#",
        "wireless profile flex BRANCH-FLEX\n native-vlan-id 99\nwireless tag site BRANCH-SITE\n ap-profile BRANCH-JOIN",
        "Convert APs using `BRANCH-SITE` into FlexConnect mode with local switching and local DHCP on VLAN 120 by updating Policy Profile `BRANCH-POL` and Site Tag `BRANCH-SITE`.",
        [
            {"instruction": "Configure Policy Profile BRANCH-POL with local switching, local DHCP, and VLAN 120", "expected_pattern": r"wireless\s+profile\s+policy\s+BRANCH-POL[\s\S]*no\s+central\s+switching[\s\S]*no\s+central\s+dhcp[\s\S]*vlan\s+120", "hint": "Disable `central switching` and `central dhcp`", "points": 45},
            {"instruction": "Attach flex-profile and disable local-site inside Site Tag BRANCH-SITE", "expected_pattern": r"wireless\s+tag\s+site\s+BRANCH-SITE[\s\S]*flex-profile\s+BRANCH-FLEX[\s\S]*no\s+local-site", "hint": "`no local-site` converts APs to FlexConnect!", "points": 55},
        ],
        "Without `no local-site` inside the Site Tag, Catalyst 9800 APs remain in Local Mode!",
        "```ios\nwireless profile policy BRANCH-POL\n no central switching\n no central dhcp\n vlan 120\n no shutdown\nwireless tag site BRANCH-SITE\n ap-profile BRANCH-JOIN\n flex-profile BRANCH-FLEX\n no local-site\n```",
    ),
    _lab(
        "LAB_13", "T2", "Wireless", "350-101",
        "WLC-9800 (WLCOR): 802.11r/k/v Fast Voice Roaming & Policy Tag Binding",
        "WLC-9800", "CLI_LABLET", 3, 14, "C9800-WLC1", "C9800-WLC1(config)#",
        "wlan VOICE-WLAN 15 VOICE-WLAN\n security dot1x authentication-list ISE-AUTH",
        "Optimize `VOICE-WLAN` for <50 ms roaming: enable 802.11r Fast Transition (`security ft`), 802.11k Neighbor List (`assisted-roaming neighbor-list`), and 802.11v BSS Transition (`bss-transition`), then bind `VOICE-WLAN` to `VOICE-POL` inside Policy Tag `HQ-TAG`.",
        [
            {"instruction": "Enable 802.11r FT, 802.11k neighbor list, and 802.11v BSS transition", "expected_pattern": r"security\s+ft[\s\S]*assisted-roaming\s+neighbor-list[\s\S]*bss-transition", "hint": "Configure all three under `wlan VOICE-WLAN`", "points": 55},
            {"instruction": "Bind VOICE-WLAN to VOICE-POL in wireless tag policy HQ-TAG", "expected_pattern": r"wireless\s+tag\s+policy\s+HQ-TAG[\s\S]*wlan\s+VOICE-WLAN\s+policy\s+VOICE-POL", "hint": "Policy Tag maps WLAN Profile to Policy Profile", "points": 45},
        ],
        "802.11r speeds key exchange, 802.11k supplies neighbor channel lists, and 802.11v guides roaming decisions.",
        "```ios\nwlan VOICE-WLAN 15 VOICE-WLAN\n security ft\n assisted-roaming neighbor-list\n bss-transition\n no shutdown\nwireless tag policy HQ-TAG\n wlan VOICE-WLAN policy VOICE-POL\n```",
    ),
    _lab(
        "LAB_14", "T2", "Wireless", "300-110",
        "WLC-9800 (WLSD/WLCOR): High-Density RF Tuning (RxSOP, Mandatory Data Rates & AI-RRM)",
        "WLC-9800", "CLI_LABLET", 4, 15, "C9800-WLC1", "C9800-WLC1(config)#",
        "ap dot11 5ghz rf-profile STADIUM-5G",
        "Optimize `STADIUM-5G` for a high-density auditorium: disable 6 and 9 Mbps legacy rates, set 12 Mbps mandatory, cap max Tx power to `14 dBm` (min `8 dBm`), set channel width `20` MHz to maximize non-overlapping channels, and configure RxSOP threshold `medium`.",
        [
            {"instruction": "Disable 6/9 Mbps and set 12 Mbps mandatory", "expected_pattern": r"rate\s+RATE_6M\s+disable[\s\S]*rate\s+RATE_9M\s+disable[\s\S]*rate\s+RATE_12M\s+mandatory", "hint": "Trim low rates to shrink cells and cut airtime overhead", "points": 35},
            {"instruction": "Cap Tx power 8–14 dBm and lock channel width 20 MHz", "expected_pattern": r"tx-power-min\s+8[\s\S]*tx-power-max\s+14[\s\S]*channel\s+width\s+20", "hint": "High density favors 20 MHz channels over 80 MHz", "points": 35},
            {"instruction": "Configure RxSOP medium threshold", "expected_pattern": r"high-density\s+rx-sop\s+threshold\s+medium", "hint": "RxSOP drops distant co-channel interference below threshold", "points": 30},
        ],
        "In high-density venues, narrower channels (20 MHz) + higher minimum data rates outperform wide channels.",
        "```ios\nap dot11 5ghz rf-profile STADIUM-5G\n rate RATE_6M disable\n rate RATE_9M disable\n rate RATE_12M mandatory\n tx-power-min 8\n tx-power-max 14\n channel width 20\n high-density rx-sop threshold medium\n no shutdown\n```",
    ),

    # --- T3 AUTOMATION (ANSIBLE 3, TERRAFORM 2, RESTCONF-YANG 2, PYTHON-NETMIKO 1 = 8 labs) ---
    _lab(
        "LAB_15", "T3", "Automation", "350-901",
        "ANSIBLE (AUTOCOR v2.0): Idempotent IOS-XE Resource Modules & Dry-Run Check",
        "ANSIBLE", "AUTOMATION_LAB", 3, 15, "AUTOMATION-CTL", "ansible@ctl:~/netops$",
        "# Inventory group: campus_ios (connection: ansible.netcommon.network_cli)",
        "Author an idempotent Ansible task using `cisco.ios.ios_vlans` with `state: merged` for VLAN `200` (`AI_MGMT`), add a `cisco.ios.ios_l3_interfaces` task for `Loopback10` (`10.250.10.1/32`), and run a safe dry-run check.",
        [
            {"instruction": "Define cisco.ios.ios_vlans task with vlan_id 200 and state merged", "expected_pattern": r"cisco\.ios\.ios_vlans[\s\S]*vlan_id:\s*200[\s\S]*state:\s*merged", "hint": "Use resource module `cisco.ios.ios_vlans`", "points": 35},
            {"instruction": "Define cisco.ios.ios_l3_interfaces for Loopback10", "expected_pattern": r"cisco\.ios\.ios_l3_interfaces[\s\S]*Loopback10[\s\S]*10\.250\.10\.1/32", "hint": "Specify `ipv4: - address: 10.250.10.1/32`", "points": 35},
            {"instruction": "Execute playbook in dry-run check and diff mode", "expected_pattern": r"ansible-playbook\s+[\w\-./]+\.ya?ml.*(--check|--diff)", "hint": "Use `ansible-playbook site.yml --check --diff`", "points": 30},
        ],
        "Resource modules guarantee idempotency across repeated runs without screen-scraping side effects.",
        "```yaml\n- name: Configure VLANs and Loopback\n  hosts: campus_ios\n  gather_facts: false\n  tasks:\n    - name: Merge VLAN 200\n      cisco.ios.ios_vlans:\n        config:\n          - vlan_id: 200\n            name: AI_MGMT\n        state: merged\n    - name: Configure Loopback10 IP\n      cisco.ios.ios_l3_interfaces:\n        config:\n          - name: Loopback10\n            ipv4:\n              - address: 10.250.10.1/32\n        state: merged\n# Run: ansible-playbook site.yml --check --diff\n```",
    ),
    _lab(
        "LAB_16", "T3", "Automation", "300-635",
        "ANSIBLE (DCNAUTO): Nexus NX-OS VXLAN VLAN & BGP EVPN Playbook",
        "ANSIBLE", "AUTOMATION_LAB", 4, 18, "AUTOMATION-CTL", "ansible@ctl:~/dc-netops$",
        "# Target group: nxos_leafs (ansible_network_os: cisco.nxos.nxos)",
        "Write Ansible tasks using `cisco.nxos.nxos_vlans` to map VLAN `1010` to `mapped_vni: 101010` (`state: merged`) and `cisco.nxos.nxos_vxlan_vtep_vni` to bind VNI `101010` on `nve1` with `suppress_arp: true`.",
        [
            {"instruction": "Map VLAN 1010 to mapped_vni 101010 using cisco.nxos.nxos_vlans", "expected_pattern": r"cisco\.nxos\.nxos_vlans[\s\S]*vlan_id:\s*1010[\s\S]*mapped_vni:\s*101010", "hint": "Use `mapped_vni` under `cisco.nxos.nxos_vlans`", "points": 50},
            {"instruction": "Bind VNI 101010 to nve1 with suppress_arp enabled", "expected_pattern": r"cisco\.nxos\.nxos_vxlan_vtep_vni[\s\S]*interface:\s*nve1[\s\S]*vni:\s*101010[\s\S]*suppress_arp:\s*true", "hint": "Use `cisco.nxos.nxos_vxlan_vtep_vni`", "points": 50},
        ],
        "Combining `nxos_vlans` and `nxos_vxlan_vtep_vni` automates repeatable VXLAN fabric tenant onboarding.",
        "```yaml\n- name: Map VLAN 1010 to VNI 101010\n  cisco.nxos.nxos_vlans:\n    config:\n      - vlan_id: 1010\n        mapped_vni: 101010\n    state: merged\n- name: Bind VNI on NVE1 with ARP suppression\n  cisco.nxos.nxos_vxlan_vtep_vni:\n    interface: nve1\n    vni: 101010\n    suppress_arp: true\n    ingress_replication: bgp\n```",
    ),
    _lab(
        "LAB_17", "T3", "Automation", "350-901",
        "ANSIBLE + pyATS (AUTOCOR v2.0): AI-Assisted GitOps Pre-Flight & Regression Gate",
        "ANSIBLE", "AUTOMATION_LAB", 4, 15, "CI-RUNNER", "runner@gitlab-ci:~/pipeline$",
        "# Stage: validate -> deploy -> verify",
        "Build a safe CI/CD verification sequence for AI-drafted configs: capture a baseline OSPF snapshot with `genie learn ospf`, run Ansible in `--check` mode, apply, capture post-change OSPF state, and run `genie diff` to fail the pipeline on any neighbor loss.",
        [
            {"instruction": "Learn pre-change OSPF operational state with Genie", "expected_pattern": r"genie\s+learn\s+ospf\s+--testbed-file\s+\S+\s+--output\s+\S+", "hint": "Use `genie learn ospf --testbed-file tb.yml --output pre`", "points": 35},
            {"instruction": "Run Ansible dry-run check prior to apply", "expected_pattern": r"ansible-playbook.*--check", "hint": "Always dry-run before writing", "points": 30},
            {"instruction": "Diff pre and post snapshots using genie diff", "expected_pattern": r"genie\s+diff\s+\S+\s+\S+", "hint": "Run `genie diff pre post`", "points": 35},
        ],
        "AUTOCOR v2.0 mandates automated pre/post state verification (`genie diff`) before promoting AI-generated changes.",
        "```bash\ngenie learn ospf --testbed-file testbed.yml --output snap_pre\nansible-playbook deploy.yml --check --diff\nansible-playbook deploy.yml\ngenie learn ospf --testbed-file testbed.yml --output snap_post\ngenie diff snap_pre snap_post\n```",
    ),
    _lab(
        "LAB_18", "T3", "Automation", "350-901",
        "TERRAFORM (AUTOCOR / DCACI): Declarative Cisco ACI Tenant, VRF & Bridge Domain",
        "TERRAFORM", "AUTOMATION_LAB", 4, 18, "TF-WORKSTATION", "tf@iac:~/aci-tf$",
        "provider \"aci\" {\n  url = var.apic_url\n}",
        "Author Terraform HCL using `CiscoDevNet/aci` to declare `aci_tenant` (`PROD_TENANT`), child `aci_vrf` (`PROD_VRF`), and `aci_bridge_domain` (`WEB_BD`) referencing the tenant and VRF, then preview safely via `terraform plan`.",
        [
            {"instruction": "Declare aci_tenant resource PROD_TENANT", "expected_pattern": r"resource\s+\"aci_tenant\"\s+\"\w+\"[\s\S]*name\s*=\s*\"PROD_TENANT\"", "hint": "Use `resource \"aci_tenant\" \"prod\"`", "points": 30},
            {"instruction": "Declare aci_vrf linked to aci_tenant.id", "expected_pattern": r"resource\s+\"aci_vrf\"\s+\"\w+\"[\s\S]*tenant_dn\s*=\s*aci_tenant\.\w+\.id", "hint": "Implicit dependency via `aci_tenant.<name>.id`", "points": 30},
            {"instruction": "Declare aci_bridge_domain referencing VRF", "expected_pattern": r"resource\s+\"aci_bridge_domain\"\s+\"\w+\"[\s\S]*relation_fv_rs_ctx\s*=\s*aci_vrf\.\w+\.id", "hint": "Attach BD to VRF with `relation_fv_rs_ctx`", "points": 25},
            {"instruction": "Preview execution plan before applying", "expected_pattern": r"terraform\s+plan", "hint": "Run `terraform init && terraform plan`", "points": 15},
        ],
        "Referencing `.id` attributes creates Terraform's dependency DAG automatically without needing `depends_on`.",
        "```hcl\nresource \"aci_tenant\" \"prod\" {\n  name = \"PROD_TENANT\"\n}\nresource \"aci_vrf\" \"vrf\" {\n  tenant_dn = aci_tenant.prod.id\n  name      = \"PROD_VRF\"\n}\nresource \"aci_bridge_domain\" \"web\" {\n  tenant_dn          = aci_tenant.prod.id\n  name               = \"WEB_BD\"\n  relation_fv_rs_ctx = aci_vrf.vrf.id\n}\n# terraform init && terraform plan -out=tfplan\n```",
    ),
    _lab(
        "LAB_19", "T3", "Automation", "350-901",
        "TERRAFORM (AUTOCOR / ENCC): Remote State Locking & Drift Detection Workflow",
        "TERRAFORM", "AUTOMATION_LAB", 3, 12, "TF-WORKSTATION", "tf@iac:~/cloud-net$",
        "# Multi-engineer IaC repo — prevent concurrent state corruption",
        "Configure an S3 remote backend block with encryption enabled and lockfile/DynamoDB state locking, initialize backend migration, and check for out-of-band manual CLI drift without modifying live devices.",
        [
            {"instruction": "Define encrypted terraform backend s3 block with locking", "expected_pattern": r"backend\s+\"s3\"[\s\S]*encrypt\s*=\s*true[\s\S]*(use_lockfile\s*=\s*true|dynamodb_table)", "hint": "Enable `encrypt = true` plus `use_lockfile = true` or `dynamodb_table`", "points": 45},
            {"instruction": "Initialize Terraform backend", "expected_pattern": r"terraform\s+init", "hint": "Downloads providers and connects remote backend", "points": 25},
            {"instruction": "Run refresh-only plan to detect manual CLI drift safely", "expected_pattern": r"terraform\s+plan\s+-refresh-only", "hint": "`terraform plan -refresh-only` detects drift without altering infra", "points": 30},
        ],
        "Never commit `terraform.tfstate` to Git—store it in an encrypted, locked remote backend.",
        "```hcl\nterraform {\n  backend \"s3\" {\n    bucket       = \"corp-netops-tfstate\"\n    key          = \"enterprise/network.tfstate\"\n    region       = \"us-east-1\"\n    encrypt      = true\n    use_lockfile = true\n  }\n}\n# terraform init\n# terraform plan -refresh-only\n```",
    ),
    _lab(
        "LAB_20", "T3", "Automation", "300-435",
        "RESTCONF-YANG (ENAUTO/AUTOCOR): RFC 8040 PATCH Interface Without Overwriting Leaves",
        "RESTCONF-YANG", "AUTOMATION_LAB", 3, 14, "IOS-XE-CSR1", "dev@netops:~$",
        "# IOS-XE RESTCONF enabled (`restconf` + `ip http secure-server`) at 10.10.1.1",
        "Craft a `curl` or Python `requests` RESTCONF call to update ONLY the description of `GigabitEthernet1` using `ietf-interfaces` YANG without erasing its IP address: choose the proper HTTP verb (`PATCH`), exact RFC 8040 media-type headers, and URI path.",
        [
            {"instruction": "Use HTTP PATCH (merge) against ietf-interfaces URI", "expected_pattern": r"(PATCH|requests\.patch)[\s\S]*/restconf/data/ietf-interfaces:interfaces/interface=GigabitEthernet1", "hint": "PUT overwrites omitted fields; PATCH merges safely", "points": 40},
            {"instruction": "Send RFC 8040 YANG JSON Content-Type and Accept headers", "expected_pattern": r"application/yang-data\+json", "hint": "Plain `application/json` causes HTTP 415 on IOS-XE", "points": 35},
            {"instruction": "Include ietf-interfaces:interface JSON body with description", "expected_pattern": r"\"ietf-interfaces:interface\"[\s\S]*\"description\"", "hint": "Wrap fields in `{\"ietf-interfaces:interface\": {...}}`", "points": 25},
        ],
        "RFC 8040 requires `application/yang-data+json` (or `+xml`), and `PATCH` preserves untouched child leaves.",
        "```bash\ncurl -X PATCH https://10.10.1.1/restconf/data/ietf-interfaces:interfaces/interface=GigabitEthernet1 \\\n  -H 'Accept: application/yang-data+json' \\\n  -H 'Content-Type: application/yang-data+json' \\\n  -u admin:Secret! \\\n  -d '{\"ietf-interfaces:interface\":{\"name\":\"GigabitEthernet1\",\"description\":\"WAN-PRIMARY\"}}'\n```",
    ),
    _lab(
        "LAB_21", "T3", "Automation", "350-901",
        "RESTCONF-YANG (AUTOCOR): NETCONF Candidate Datastore Atomic Edit & Confirmed Commit",
        "RESTCONF-YANG", "AUTOMATION_LAB", 4, 15, "IOS-XE-CORE1", "dev@netops:~$",
        "# Python ncclient connected to IOS-XE TCP/830 with candidate capability",
        "Write a Python `ncclient` workflow that connects over NETCONF port `830`, acquires a `<lock>` on the `candidate` datastore, pushes an `edit_config`, and executes a confirmed commit with 120-second rollback safety.",
        [
            {"instruction": "Connect with ncclient manager.connect on port 830", "expected_pattern": r"manager\.connect\([\s\S]*port\s*=\s*830", "hint": "NETCONF runs over SSH TCP 830", "points": 30},
            {"instruction": "Lock candidate datastore and call edit_config(target='candidate')", "expected_pattern": r"locked\(\s*['\"]candidate['\"]\s*\)[\s\S]*edit_config\(\s*target\s*=\s*['\"]candidate['\"]", "hint": "Use `with m.locked('candidate'):`", "points": 35},
            {"instruction": "Execute confirmed commit with timeout=120", "expected_pattern": r"m\.commit\(\s*confirmed\s*=\s*True[\s\S]*timeout\s*=\s*['\"]?120", "hint": "Auto-reverts if confirming `m.commit()` isn't sent within 120s", "points": 35},
        ],
        "Unlike RESTCONF, NETCONF supports atomic candidate locking and timed confirmed-commit auto-rollback.",
        "```python\nfrom ncclient import manager\nwith manager.connect(host='10.10.1.1', port=830, username='admin', password='Secret!', hostkey_verify=False) as m:\n    with m.locked('candidate'):\n        m.edit_config(target='candidate', config=xml_payload)\n        m.commit(confirmed=True, timeout='120')\n        # Verify reachability, then confirm:\n        m.commit()\n```",
    ),
    _lab(
        "LAB_22", "T3", "Automation", "300-435",
        "PYTHON-NETMIKO (ENAUTO): Multi-Device Structured TextFSM BGP Compliance Audit",
        "PYTHON-NETMIKO", "AUTOMATION_LAB", 3, 15, "AUTOMATION-CTL", "dev@netops:~$",
        "# Netmiko + ntc-templates installed; audit BGP sessions across devices",
        "Write a Python `netmiko` `ConnectHandler` script (`device_type='cisco_ios'`) that retrieves `show ip bgp summary` parsed into structured JSON via `use_textfsm=True`, flags any peer not in an integer prefix-count (Established) state, and closes cleanly with a context manager.",
        [
            {"instruction": "Open Netmiko ConnectHandler with context manager and device_type cisco_ios", "expected_pattern": r"with\s+ConnectHandler\([\s\S]*device_type.*cisco_ios", "hint": "Context manager guarantees SSH teardown", "points": 35},
            {"instruction": "Run send_command('show ip bgp summary', use_textfsm=True)", "expected_pattern": r"send_command\([^)]*show ip bgp summary[^)]*use_textfsm\s*=\s*True", "hint": "TextFSM returns a Python list of dicts", "points": 40},
            {"instruction": "Check state_pfxrcd for non-numeric (down/Idle/Active) peers", "expected_pattern": r"isdigit\(\)|state_pfxrcd", "hint": "Established BGP peers report an integer prefix count in `state_pfxrcd`", "points": 25},
        ],
        "In Cisco `show ip bgp summary`, a numeric `State/PfxRcd` means Established; strings like `Idle` or `Active` indicate a fault.",
        "```python\nfrom netmiko import ConnectHandler\nwith ConnectHandler(device_type='cisco_ios', host='10.10.1.1', username='admin', password='Secret!') as conn:\n    peers = conn.send_command('show ip bgp summary', use_textfsm=True)\n    down = [p for p in peers if not str(p.get('state_pfxrcd', '')).isdigit()]\n    print('Down BGP peers:', down)\n```",
    ),

    # --- T4 SECURITY (ASA-FTD 4 + IOS-XE 2 = 6 labs) ---
    _lab(
        "LAB_23", "T4", "Security", "350-701",
        "IOS-XE (SCOR/SISE): IBNS 2.0 802.1X + MAB Multi-Domain Port & RADIUS CoA",
        "IOS-XE", "CLI_LABLET", 4, 16, "CAT9300-SEC1", "CAT9300-SEC1(config)#",
        "aaa new-model\nradius server ISE1\n address ipv4 10.50.1.10 auth-port 1812 acct-port 1813\n key C1scoISE!",
        "Enable RADIUS CoA (`dynamic-author`) trusting ISE `10.50.1.10`, then configure `Gi1/0/5` for IP Phone + PC (`multi-domain`), `dot1x pae authenticator`, `mab`, and `access-session port-control auto`.",
        [
            {"instruction": "Enable RADIUS dynamic-author (CoA) for ISE 10.50.1.10", "expected_pattern": r"aaa\s+server\s+radius\s+dynamic-author[\s\S]*client\s+10\.50\.1\.10", "hint": "Required for ISE posture/quarantine CoA", "points": 35},
            {"instruction": "Configure multi-domain host-mode and auto port-control on Gi1/0/5", "expected_pattern": r"authentication\s+host-mode\s+multi-domain[\s\S]*access-session\s+port-control\s+auto", "hint": "`multi-domain` supports 1 voice + 1 data MAC", "points": 35},
            {"instruction": "Enable 802.1X authenticator and MAB fallback", "expected_pattern": r"dot1x\s+pae\s+authenticator[\s\S]*mab", "hint": "Enable both `dot1x pae authenticator` and `mab`", "points": 30},
        ],
        "RADIUS CoA uses UDP 1700 on Cisco IOS-XE by default (RFC 5176 also defines UDP 3799).",
        "```ios\naaa server radius dynamic-author\n client 10.50.1.10 server-key C1scoISE!\ninterface GigabitEthernet1/0/5\n switchport mode access\n authentication host-mode multi-domain\n access-session port-control auto\n dot1x pae authenticator\n mab\n```",
    ),
    _lab(
        "LAB_24", "T4", "Security", "300-730",
        "IOS-XE (SVPN): Modern IKEv2 FlexVPN with AES-GCM-256 & ECDH Group 20",
        "IOS-XE", "CLI_LABLET", 4, 15, "VPN-HUB1", "VPN-HUB1(config)#",
        "! Build RFC 7296 IKEv2 AEAD suite (no legacy SHA1/3DES)",
        "Define `crypto ikev2 proposal PROP-GCM` with `aes-gcm-256`, `prf sha512`, and `group 20`, attach it to `crypto ikev2 policy POL-GCM`, and create IPsec transform-set `TS-GCM` using `esp-gcm 256`.",
        [
            {"instruction": "Create IKEv2 proposal with aes-gcm-256, prf sha512, group 20", "expected_pattern": r"crypto\s+ikev2\s+proposal\s+PROP-GCM[\s\S]*encryption\s+aes-gcm-256[\s\S]*prf\s+sha512[\s\S]*group\s+20", "hint": "AES-GCM uses `prf`, NOT separate `integrity`", "points": 45},
            {"instruction": "Bind proposal to crypto ikev2 policy POL-GCM", "expected_pattern": r"crypto\s+ikev2\s+policy\s+POL-GCM[\s\S]*proposal\s+PROP-GCM", "hint": "Attach proposal inside policy", "points": 25},
            {"instruction": "Create IPsec transform-set TS-GCM using esp-gcm 256", "expected_pattern": r"crypto\s+ipsec\s+transform-set\s+TS-GCM\s+esp-gcm\s+256", "hint": "AEAD transform-set needs no separate esp-sha-hmac", "points": 30},
        ],
        "AES-GCM provides combined encryption + authentication (AEAD), so IOS-XE rejects configuring a separate integrity hash.",
        "```ios\ncrypto ikev2 proposal PROP-GCM\n encryption aes-gcm-256\n prf sha512\n group 20\ncrypto ikev2 policy POL-GCM\n proposal PROP-GCM\ncrypto ipsec transform-set TS-GCM esp-gcm 256\n mode tunnel\n```",
    ),
    _lab(
        "LAB_25", "T4", "Security", "300-710",
        "ASA-FTD (SNCF): FTD Lina + Snort 3 Packet-Tracer & Connection Diagnostics",
        "ASA-FTD", "TROUBLESHOOT", 3, 15, "FTD-EDGE1", "FTD-EDGE1>",
        "! Users report HTTPS traffic from 10.10.5.25 to 198.51.100.44:443 is dropped",
        "Using the FTD CLI, run `packet-tracer` simulating TCP from `10.10.5.25` port `51234` to `198.51.100.44` port `443` on interface `inside`, verify Snort 3 engine status, and capture dropped packets via `capture-traffic` / `show asp drop`.",
        [
            {"instruction": "Simulate TCP/443 flow via packet-tracer on inside interface", "expected_pattern": r"packet-tracer\s+input\s+inside\s+tcp\s+10\.10\.5\.25\s+\d+\s+198\.51\.100\.44\s+443", "hint": "Include `detailed` to see Snort verdict", "points": 40},
            {"instruction": "Inspect Accelerated Security Path (ASP) drop counters", "expected_pattern": r"show\s+asp\s+drop", "hint": "Reveals Lina/Snort drop reasons", "points": 30},
            {"instruction": "Check Snort 3 engine health via system support diagnostic-cli or show managers", "expected_pattern": r"(show\s+snort\s+statistics|show\s+asp\s+table\s+classify|system\s+support\s+firewall-engine-debug)", "hint": "Use `show snort statistics` or `system support firewall-engine-debug`", "points": 30},
        ],
        "FTD `packet-tracer` traverses both Lina (NAT/Route/Pre-filter) and Snort 3 (ACP/IPS/URL) phases.",
        "```ios\npacket-tracer input inside tcp 10.10.5.25 51234 198.51.100.44 443 detailed\nshow asp drop\nshow snort statistics\n```",
    ),
    _lab(
        "LAB_26", "T4", "Security", "300-710",
        "ASA-FTD (SNCF): Object NAT (Auto NAT) & Twice NAT Precedence Order",
        "ASA-FTD", "CLI_LABLET", 4, 15, "ASA-DMZ1", "ASA-DMZ1(config)#",
        "interface Gi0/0\n nameif outside\n security-level 0\ninterface Gi0/1\n nameif dmz\n security-level 50",
        "Configure an Auto Object NAT rule publishing DMZ web server `172.16.50.10` statically to `203.0.113.10`, and configure a Section 1 Manual (Twice) NAT identity-NAT exemption between `OBJ-INSIDE` and `OBJ-VPN-REMOTE` with `route-lookup`.",
        [
            {"instruction": "Create network object WEB-SRV with static Auto NAT to 203.0.113.10", "expected_pattern": r"object\s+network\s+WEB-SRV[\s\S]*host\s+172\.16\.50\.10[\s\S]*nat\s+\(dmz,outside\)\s+static\s+203\.0\.113\.10", "hint": "Auto NAT lives inside `object network`", "points": 50},
            {"instruction": "Create Section 1 Twice NAT VPN exemption (no-proxy-arp route-lookup)", "expected_pattern": r"nat\s+\(inside,outside\)\s+source\s+static\s+OBJ-INSIDE\s+OBJ-INSIDE\s+destination\s+static\s+OBJ-VPN-REMOTE\s+OBJ-VPN-REMOTE", "hint": "Manual/Twice NAT is evaluated BEFORE Object/Auto NAT", "points": 50},
        ],
        "ASA/FTD evaluates NAT strictly in 3 sections: Section 1 (Manual/Twice) → Section 2 (Auto/Object) → Section 3 (After-Auto).",
        "```ios\nobject network WEB-SRV\n host 172.16.50.10\n nat (dmz,outside) static 203.0.113.10\nnat (inside,outside) source static OBJ-INSIDE OBJ-INSIDE destination static OBJ-VPN-REMOTE OBJ-VPN-REMOTE no-proxy-arp route-lookup\n```",
    ),
    _lab(
        "LAB_27", "T4", "Security", "300-730",
        "ASA-FTD (SVPN): Site-to-Site IKEv2 Crypto Map with Perfect Forward Secrecy",
        "ASA-FTD", "CLI_LABLET", 3, 15, "ASA-VPN1", "ASA-VPN1(config)#",
        "access-list VPN-ACL extended permit ip 10.1.0.0 255.255.0.0 10.2.0.0 255.255.0.0",
        "Configure ASA IKEv2 policy 10 (AES-256, SHA-256, DH group 19), enable IKEv2 on `outside`, create IPsec proposal `IPSEC-P1`, and bind crypto map `CMAP` seq 10 to peer `198.51.100.5` with PFS `group19`.",
        [
            {"instruction": "Define crypto ikev2 policy 10 and enable on outside", "expected_pattern": r"crypto\s+ikev2\s+policy\s+10[\s\S]*crypto\s+ikev2\s+enable\s+outside", "hint": "Must explicitly enable IKEv2 on the outside interface", "points": 35},
            {"instruction": "Define crypto ipsec ikev2 ipsec-proposal IPSEC-P1", "expected_pattern": r"crypto\s+ipsec\s+ikev2\s+ipsec-proposal\s+IPSEC-P1", "hint": "Specify `protocol esp encryption aes-256` and integrity", "points": 30},
            {"instruction": "Bind crypto map CMAP 10 with peer, PFS group19, and outside interface", "expected_pattern": r"crypto\s+map\s+CMAP\s+10\s+set\s+peer\s+198\.51\.100\.5[\s\S]*set\s+pfs\s+group19[\s\S]*crypto\s+map\s+CMAP\s+interface\s+outside", "hint": "Apply crypto map to `outside`", "points": 35},
        ],
        "PFS forces a fresh Diffie-Hellman exchange during Phase 2 rekeys so compromising one key cannot decrypt past sessions.",
        "```ios\ncrypto ikev2 policy 10\n encryption aes-256\n integrity sha256\n group 19\n prf sha256\ncrypto ikev2 enable outside\ncrypto ipsec ikev2 ipsec-proposal IPSEC-P1\n protocol esp encryption aes-256\n protocol esp integrity sha-256\ncrypto map CMAP 10 match address VPN-ACL\ncrypto map CMAP 10 set peer 198.51.100.5\ncrypto map CMAP 10 set ikev2 ipsec-proposal IPSEC-P1\ncrypto map CMAP 10 set pfs group19\ncrypto map CMAP interface outside\n```",
    ),
    _lab(
        "LAB_28", "T4", "Security", "350-701",
        "ASA-FTD (SCOR): TACACS+ Device Admin AAA with Local Fallback",
        "ASA-FTD", "CLI_LABLET", 2, 12, "ASA-CORE1", "ASA-CORE1(config)#",
        "username admin-local password Secret#26 privilege 15",
        "Configure TACACS+ server group `ISE-TACACS` pointing to `10.50.1.10` (TCP 49), require TACACS+ authentication for SSH console access with `LOCAL` fallback, and enable command authorization and accounting.",
        [
            {"instruction": "Create aaa-server ISE-TACACS protocol tacacs+ and host 10.50.1.10", "expected_pattern": r"aaa-server\s+ISE-TACACS\s+protocol\s+tacacs\+[\s\S]*host\s+10\.50\.1\.10", "hint": "Define TACACS+ server group and host", "points": 35},
            {"instruction": "Configure SSH authentication with LOCAL fallback", "expected_pattern": r"aaa\s+authentication\s+ssh\s+console\s+ISE-TACACS\s+LOCAL", "hint": "`LOCAL` triggers only if TACACS+ is unreachable", "points": 35},
            {"instruction": "Enable command authorization and accounting", "expected_pattern": r"aaa\s+authorization\s+command\s+ISE-TACACS\s+LOCAL[\s\S]*aaa\s+accounting\s+command", "hint": "TACACS+ separates auth, authz, and accounting", "points": 30},
        ],
        "TACACS+ (TCP 49) encrypts the entire payload and supports granular per-command authorization.",
        "```ios\naaa-server ISE-TACACS protocol tacacs+\naaa-server ISE-TACACS (inside) host 10.50.1.10\n key C1scoTac#26\naaa authentication ssh console ISE-TACACS LOCAL\naaa authorization command ISE-TACACS LOCAL\naaa accounting command privilege 15 ISE-TACACS\n```",
    ),

    # --- T5 DATA CENTER (NX-OS 6 + AI-FABRIC-NXOS 4 = 10 labs) ---
    _lab(
        "LAB_29", "T5", "Data Center", "350-601",
        "NX-OS (DCCOR): Nexus 9000 vPC Domain, Peer-Keepalive (UDP 3200) & Peer-Link",
        "NX-OS", "CLI_LABLET", 3, 15, "N9K-AGG1", "N9K-AGG1(config)#",
        "vrf context management\ninterface mgmt0\n ip address 192.168.100.11/24",
        "Enable `feature vpc` and `feature lacp`, build `vpc domain 10` with role priority `100`, configure Peer-Keepalive to `192.168.100.12` over `vrf management`, enable `peer-gateway` and `auto-recovery`, and designate `port-channel1` as the `vpc peer-link`.",
        [
            {"instruction": "Enable feature vpc and feature lacp", "expected_pattern": r"feature\s+vpc[\s\S]*feature\s+lacp", "hint": "NX-OS requires explicit feature activation", "points": 20},
            {"instruction": "Configure vpc domain 10 with priority 100 and peer-keepalive", "expected_pattern": r"vpc\s+domain\s+10[\s\S]*role\s+priority\s+100[\s\S]*peer-keepalive\s+destination\s+192\.168\.100\.12.*vrf\s+management", "hint": "Keepalive uses UDP 3200 out-of-band", "points": 40},
            {"instruction": "Enable peer-gateway and auto-recovery", "expected_pattern": r"peer-gateway[\s\S]*auto-recovery", "hint": "Best practices for vPC L3/NAS stability", "points": 20},
            {"instruction": "Assign port-channel1 as vpc peer-link", "expected_pattern": r"interface\s+port-channel1[\s\S]*vpc\s+peer-link", "hint": "Peer-link must be a trunk port-channel", "points": 20},
        ],
        "Always check `show vpc consistency-parameters global` to catch Type-1 mismatches.",
        "```ios\nfeature vpc\nfeature lacp\nvpc domain 10\n role priority 100\n peer-keepalive destination 192.168.100.12 source 192.168.100.11 vrf management\n peer-gateway\n auto-recovery\ninterface port-channel1\n switchport mode trunk\n vpc peer-link\n```",
    ),
    _lab(
        "LAB_30", "T5", "Data Center", "350-601",
        "NX-OS (DCCOR): VXLAN BGP EVPN Symmetric IRB Leaf & Anycast Gateway",
        "NX-OS", "CLI_LABLET", 5, 20, "N9K-LEAF1", "N9K-LEAF1(config)#",
        "interface loopback1\n ip address 10.255.1.1/32",
        "Configure a VXLAN EVPN Symmetric IRB leaf: enable `nv overlay`, `vn-segment-vlan-based`, `nv overlay evpn`, set global Anycast Gateway MAC `0000.2222.3333`, map L3 VLAN `999` → VNI `50999` inside `vrf context TENANT-A`, and configure `interface nve1` with BGP host-reachability and `member vni 50999 associate-vrf`.",
        [
            {"instruction": "Enable VXLAN EVPN features and global anycast-gateway-mac", "expected_pattern": r"feature\s+nv\s+overlay[\s\S]*nv\s+overlay\s+evpn[\s\S]*fabric\s+forwarding\s+anycast-gateway-mac\s+0000\.2222\.3333", "hint": "All leafs must share the exact same anycast MAC", "points": 35},
            {"instruction": "Configure vrf context TENANT-A with vni 50999 and EVPN route-targets", "expected_pattern": r"vrf\s+context\s+TENANT-A[\s\S]*vni\s+50999[\s\S]*route-target\s+both\s+auto\s+evpn", "hint": "L3 VNI binds the VRF across the fabric", "points": 35},
            {"instruction": "Configure nve1 with BGP reachability, loopback1 source, and associate-vrf", "expected_pattern": r"interface\s+nve1[\s\S]*host-reachability\s+protocol\s+bgp[\s\S]*source-interface\s+loopback1[\s\S]*member\s+vni\s+50999\s+associate-vrf", "hint": "Use `associate-vrf` for the L3 VNI", "points": 30},
        ],
        "Symmetric IRB requires a dedicated L3 VNI (`associate-vrf`) per tenant VRF plus matching Anycast Gateway MACs.",
        "```ios\nfeature nv overlay\nfeature vn-segment-vlan-based\nnv overlay evpn\nfabric forwarding anycast-gateway-mac 0000.2222.3333\nvlan 999\n vn-segment 50999\nvrf context TENANT-A\n vni 50999\n rd auto\n address-family ipv4 unicast\n  route-target both auto\n  route-target both auto evpn\ninterface nve1\n no shutdown\n host-reachability protocol bgp\n source-interface loopback1\n member vni 50999 associate-vrf\n```",
    ),
    _lab(
        "LAB_31", "T5", "Data Center", "300-615",
        "NX-OS (DCIT): Troubleshoot vPC VXLAN Anycast VTEP Secondary IP Mismatch",
        "NX-OS", "TROUBLESHOOT", 4, 15, "N9K-LEAF2", "N9K-LEAF2(config)#",
        "interface loopback1\n ip address 10.255.1.2/32\n ! Peer LEAF1 has secondary IP 10.255.1.100/32",
        "Downstream vPC hosts connected to `N9K-LEAF1` and `N9K-LEAF2` suffer 50% packet loss and MAC flapping over VXLAN EVPN. Fix `N9K-LEAF2` by adding the matching Anycast VTEP secondary IP `10.255.1.100/32` on `loopback1`, advertising it in OSPF underlay, and verifying `show nve interface nve1 detail`.",
        [
            {"instruction": "Add matching secondary IP 10.255.1.100/32 on loopback1", "expected_pattern": r"interface\s+loopback1[\s\S]*ip\s+address\s+10\.255\.1\.100/32\s+secondary", "hint": "Both vPC VTEPs MUST share the exact same secondary loopback IP", "points": 50},
            {"instruction": "Advertise loopback1 in OSPF UNDERLAY area 0", "expected_pattern": r"ip\s+router\s+ospf\s+\S+\s+area\s+0(\.0\.0\.0)?", "hint": "Spines need ECMP paths to the Anycast VTEP IP", "points": 25},
            {"instruction": "Verify NVE Anycast VTEP state", "expected_pattern": r"show\s+nve\s+interface\s+nve1\s+detail", "hint": "Confirm Secondary IP is active on nve1", "points": 25},
        ],
        "Without a shared secondary IP on the NVE loopback, remote VTEPs see vPC host MACs bouncing between two distinct VTEP IPs.",
        "```ios\ninterface loopback1\n ip address 10.255.1.100/32 secondary\n ip router ospf UNDERLAY area 0.0.0.0\nend\nshow nve interface nve1 detail\n```",
    ),
    _lab(
        "LAB_32", "T5", "Data Center", "350-601",
        "NX-OS (DCCOR): SAN Fibre Channel VSAN, NPIV & Enhanced Zoning",
        "NX-OS", "CLI_LABLET", 3, 15, "MDS9148T-CORE", "MDS9148T-CORE(config)#",
        "! Upstream core SAN switch connecting to UCS FI running NPV",
        "Enable NPIV on `MDS9148T-CORE` so upstream UCS Fabric Interconnects in NPV mode can proxy multiple WWN logins, create `vsan 100`, assign `fc1/1` to VSAN 100, and switch VSAN 100 to `enhanced` zoning mode.",
        [
            {"instruction": "Enable feature npiv", "expected_pattern": r"feature\s+npiv", "hint": "Core switch runs NPIV; edge FI runs NPV", "points": 30},
            {"instruction": "Create VSAN 100 and bind fc1/1", "expected_pattern": r"vsan\s+database[\s\S]*vsan\s+100[\s\S]*vsan\s+100\s+interface\s+fc1/1", "hint": "Assign FC interfaces inside `vsan database`", "points": 40},
            {"instruction": "Enable enhanced zoning mode for VSAN 100", "expected_pattern": r"zone\s+mode\s+enhanced\s+vsan\s+100", "hint": "Enhanced zoning adds fabric locking and single-command distribution", "points": 30},
        ],
        "NPV sits on the edge switch (zero Domain ID consumed); NPIV sits on the upstream core FC switch.",
        "```ios\nfeature npiv\nvsan database\n vsan 100 name PROD-SAN-A\n vsan 100 interface fc1/1\nexit\nzone mode enhanced vsan 100\n```",
    ),
    _lab(
        "LAB_33", "T5", "Data Center", "300-620",
        "NX-OS (DCACI): Cisco ACI Leaf Endpoint, COOP & Zoning-Rule Verification",
        "NX-OS", "TROUBLESHOOT", 3, 14, "ACI-LEAF101", "ACI-LEAF101#",
        "! Web EPG cannot reach App EPG across VRF PROD:VRF1 (scope 2621440)",
        "Inspect the ACI Leaf endpoint table (`show endpoint`), verify VRF contract hardware programming (`show zoning-rule`), check policy drops (`show zoning-filter` / `moquery`), and inspect Spine COOP reachability.",
        [
            {"instruction": "Inspect learned local/remote endpoints on ACI leaf", "expected_pattern": r"show\s+endpoint", "hint": "Verify MAC/IP learned on expected EPG/port", "points": 35},
            {"instruction": "Inspect hardware TCAM contract zoning rules for scope 2621440", "expected_pattern": r"show\s+zoning-rule(\s+scope\s+2621440)?", "hint": "Missing contract = no permit rule between Src/Dst pcTags", "points": 40},
            {"instruction": "Inspect ACI policy filter entries", "expected_pattern": r"show\s+zoning-filter", "hint": "Verifies L4 TCP/UDP port filters programmed into TCAM", "points": 25},
        ],
        "ACI enforces contracts in leaf TCAM using 16-bit source/destination pcTags (class IDs) scoped per VRF.",
        "```ios\nshow endpoint\nshow zoning-rule scope 2621440\nshow zoning-filter\n```",
    ),
    _lab(
        "LAB_34", "T5", "Data Center", "300-610",
        "NX-OS (DCID): Nexus OSPF Point-to-Point Unnumbered Underlay + Jumbo MTU 9216",
        "NX-OS", "CLI_LABLET", 3, 14, "N9K-SPINE1", "N9K-SPINE1(config)#",
        "feature ospf\ninterface loopback0\n ip address 10.255.0.1/32",
        "Configure Spine-to-Leaf link `Ethernet1/1` as an L3 routed port (`no switchport`), set jumbo `mtu 9216` for VXLAN overhead, apply `ip unnumbered loopback0`, and bind to `ospf UNDERLAY area 0` as `point-to-point`.",
        [
            {"instruction": "Set Ethernet1/1 as routed L3 port with mtu 9216", "expected_pattern": r"interface\s+Ethernet1/1[\s\S]*no\s+switchport[\s\S]*mtu\s+9216", "hint": "VXLAN adds 50 bytes; jumbo 9216 prevents fragmentation", "points": 35},
            {"instruction": "Configure ip unnumbered loopback0", "expected_pattern": r"ip\s+unnumbered\s+loopback0", "hint": "Eliminates /30 or /31 link-address sprawl in large Clos fabrics", "points": 35},
            {"instruction": "Enable OSPF point-to-point in area 0", "expected_pattern": r"ip\s+ospf\s+network\s+point-to-point[\s\S]*ip\s+router\s+ospf\s+UNDERLAY\s+area\s+0", "hint": "Unnumbered links require point-to-point OSPF", "points": 30},
        ],
        "IP unnumbered OSPF P2P + MTU 9216 is Cisco's reference VXLAN underlay design for rapid zero-touch leaf scaling.",
        "```ios\ninterface Ethernet1/1\n no switchport\n mtu 9216\n ip unnumbered loopback0\n ip ospf network point-to-point\n ip router ospf UNDERLAY area 0.0.0.0\n no shutdown\n```",
    ),
    _lab(
        "LAB_35", "T5", "Data Center", "300-640",
        "AI-FABRIC-NXOS (DCAI 2026): RoCEv2 DSCP 26 Classification & Lossless PFC CoS 3",
        "AI-FABRIC-NXOS", "CLI_LABLET", 4, 18, "N9K-AI-LEAF1", "N9K-AI-LEAF1(config)#",
        "! NVIDIA H200 GPU backend — lossless RoCEv2 (UDP 4791, DSCP 26 -> qos-group 3 -> CoS 3)",
        "Configure Nexus 9000 AI Fabric lossless QoS: match `dscp 26` in `class-map type qos ROCE-CLS`, map it to `qos-group 3`, configure `policy-map type network-qos ROCE-NQ` with `pause pfc-cos 3` and `mtu 9216`, and attach to `system qos`.",
        [
            {"instruction": "Match DSCP 26 and set qos-group 3 in type qos policy", "expected_pattern": r"class-map\s+type\s+qos[\s\S]*match\s+dscp\s+26[\s\S]*set\s+qos-group\s+3", "hint": "RoCEv2 commonly uses DSCP 26 (AF31)", "points": 35},
            {"instruction": "Enable lossless pause pfc-cos 3 and mtu 9216 in network-qos policy", "expected_pattern": r"policy-map\s+type\s+network-qos[\s\S]*pause\s+pfc-cos\s+3[\s\S]*mtu\s+9216", "hint": "Activates IEEE 802.1Qbb PFC on CoS 3", "points": 40},
            {"instruction": "Apply policies under system qos", "expected_pattern": r"system\s+qos[\s\S]*service-policy\s+type\s+network-qos", "hint": "Nexus applies network-qos globally under `system qos`", "points": 25},
        ],
        "Lossless RoCEv2 requires consistent DSCP→qos-group→PFC CoS mapping plus jumbo MTU 9216 across every GPU NIC, leaf, and spine.",
        "```ios\nclass-map type qos match-all ROCE-CLS\n match dscp 26\npolicy-map type qos ROCE-IN\n class ROCE-CLS\n  set qos-group 3\nclass-map type network-qos ROCE-NQ-CLS\n match qos-group 3\npolicy-map type network-qos ROCE-NQ\n class type network-qos ROCE-NQ-CLS\n  pause pfc-cos 3\n  mtu 9216\nsystem qos\n service-policy type qos input ROCE-IN\n service-policy type network-qos ROCE-NQ\n```",
    ),
    _lab(
        "LAB_36", "T5", "Data Center", "300-640",
        "AI-FABRIC-NXOS (DCAI 2026): WRED ECN Marking for DCQCN Congestion Control",
        "AI-FABRIC-NXOS", "CLI_LABLET", 4, 15, "N9K-AI-LEAF1", "N9K-AI-LEAF1(config)#",
        "! PFC XOFF triggers at ~2000 KB; ECN must mark CE well BEFORE PFC!",
        "Configure egress queuing policy `ROCE-ECN-OUT` on queue `c-out-8q-q3` with WRED ECN marking (`min 150 kbytes`, `max 1500 kbytes`, `drop-probability 7`, `weight 0`, `ecn`) so DCQCN CNP throttling fires well ahead of PFC XOFF.",
        [
            {"instruction": "Create policy-map type queuing ROCE-ECN-OUT matching c-out-8q-q3", "expected_pattern": r"policy-map\s+type\s+queuing\s+ROCE-ECN-OUT[\s\S]*class\s+type\s+queuing\s+c-out-8q-q3", "hint": "Target lossless queue 3", "points": 35},
            {"instruction": "Configure WRED ECN thresholds 150–1500 kbytes with ecn keyword", "expected_pattern": r"random-detect\s+minimum-threshold\s+150\s+kbytes\s+maximum-threshold\s+1500\s+kbytes[\s\S]*ecn", "hint": "Ensure `ecn` is at the end so packets are marked CE instead of dropped", "points": 45},
            {"instruction": "Apply queuing policy outbound under system qos", "expected_pattern": r"service-policy\s+type\s+queuing\s+output\s+ROCE-ECN-OUT", "hint": "Apply outbound on `system qos` or GPU interfaces", "points": 20},
        ],
        "If `ecn` is omitted from `random-detect`, WRED drops RoCEv2 packets instead of marking IP ECN CE (`11`)!",
        "```ios\npolicy-map type queuing ROCE-ECN-OUT\n class type queuing c-out-8q-q3\n  bandwidth remaining percent 50\n  random-detect minimum-threshold 150 kbytes maximum-threshold 1500 kbytes drop-probability 7 weight 0 ecn\nsystem qos\n service-policy type queuing output ROCE-ECN-OUT\n```",
    ),
    _lab(
        "LAB_37", "T5", "Data Center", "300-640",
        "AI-FABRIC-NXOS (DCAI 2026): PFC Watchdog Deadlock Protection & Telemetry Audit",
        "AI-FABRIC-NXOS", "TROUBLESHOOT", 4, 15, "N9K-AI-SPINE1", "N9K-AI-SPINE1(config)#",
        "! A faulty GPU NIC is flooding continuous PFC PAUSE frames, stalling the AI cluster",
        "Protect the AI Clos fabric against PFC pause storms/deadlocks: enable global `priority-flow-control watch-dog` with a `100` ms detection interval, set `shutdown-multiplier 2`, and verify live PFC/ECN counters.",
        [
            {"instruction": "Enable global PFC watchdog interval 100 ms", "expected_pattern": r"priority-flow-control\s+watch-dog-interval\s+100", "hint": "Detects wedged PAUSE queues in 100 ms increments", "points": 40},
            {"instruction": "Configure shutdown-multiplier 2 for watchdog recovery", "expected_pattern": r"priority-flow-control\s+watch-dog\s+shutdown-multiplier\s+2", "hint": "Automatically restores PFC after stalled frames flush", "points": 30},
            {"instruction": "Inspect per-interface PFC and ECN counters", "expected_pattern": r"show\s+(interface\s+priority-flow-control|queuing\s+interface)", "hint": "Use `show interface priority-flow-control` and `show queuing interface`", "points": 30},
        ],
        "Without PFC Watchdog, a single hung NIC can backpressure PAUSE frames across the entire spine-leaf GPU fabric.",
        "```ios\npriority-flow-control watch-dog-interval 100\npriority-flow-control watch-dog shutdown-multiplier 2\nend\nshow interface priority-flow-control\nshow queuing interface ethernet1/1\n```",
    ),
    _lab(
        "LAB_38", "T5", "Data Center", "300-640",
        "AI-FABRIC-NXOS (DCAI 2026): BGP ECMP & Dynamic Load Balancing (DLB) for GPU Elephant Flows",
        "AI-FABRIC-NXOS", "CLI_LABLET", 4, 15, "N9K-AI-LEAF1", "N9K-AI-LEAF1(config)#",
        "router bgp 65501\n ! 8-way spine uplinks carrying 400G RoCEv2 NCCL all-reduce flows",
        "Eliminate 5-tuple static hash polarization on 400G AI elephant flows: configure BGP `maximum-paths 8` and `bestpath as-path multipath-relax`, enable hardware Dynamic Load Balancing (`hardware profile load-balance-algorithm` / `load-balance dynamic`), and verify ECMP utilization.",
        [
            {"instruction": "Configure BGP maximum-paths 8 and multipath-relax", "expected_pattern": r"bestpath\s+as-path\s+multipath-relax[\s\S]*maximum-paths\s+8", "hint": "Allows ECMP across distinct spine ASNs in eBGP Clos", "points": 45},
            {"instruction": "Enable Dynamic Load Balancing (DLB / flowlet) in NX-OS", "expected_pattern": r"(load-balance\s+dynamic|hardware\s+profile.*dlb|port-channel\s+load-balance\s+resilient)", "hint": "DLB steers flowlets onto least-congested spine links", "points": 35},
            {"instruction": "Verify BGP multipath ECMP entries in routing table", "expected_pattern": r"show\s+ip\s+route\s+bgp", "hint": "Check equal-cost next-hop count", "points": 20},
        ],
        "eBGP spine-leaf AI fabrics require `bestpath as-path multipath-relax` when each spine uses a unique ASN.",
        "```ios\nrouter bgp 65501\n bestpath as-path multipath-relax\n address-family ipv4 unicast\n  maximum-paths 8\nhardware profile load-balance-algorithm dlb\nend\nshow ip route bgp\n```",
    ),

    # --- T6 SERVICE PROVIDER (IOS-XR: 5 labs) ---
    _lab(
        "LAB_39", "T6", "Service Provider", "350-501",
        "IOS-XR (SPCOR): IS-IS Level-2 Segment Routing (SR-MPLS) & TI-LFA <50ms FRR",
        "IOS-XR", "CLI_LABLET", 4, 18, "XR-P1", "RP/0/RP0/CPU0:XR-P1(config)#",
        "interface Loopback0\n ipv4 address 10.255.0.1/32",
        "Configure IS-IS `SP-CORE` (`level-2-only`, `metric-style wide`), activate `segment-routing mpls`, assign `prefix-sid index 1` on `Loopback0`, enable `fast-reroute per-prefix ti-lfa` on `Gi0/0/0/0`, and `commit`.",
        [
            {"instruction": "Enable IS-IS metric-style wide and segment-routing mpls", "expected_pattern": r"metric-style\s+wide[\s\S]*segment-routing\s+mpls", "hint": "Wide metrics are mandatory for SR TLVs", "points": 35},
            {"instruction": "Assign prefix-sid index 1 on Loopback0", "expected_pattern": r"interface\s+Loopback0[\s\S]*prefix-sid\s+index\s+1", "hint": "Produces MPLS label 16001 under default SRGB 16000-23999", "points": 25},
            {"instruction": "Enable TI-LFA per-prefix fast-reroute on Gi0/0/0/0 and commit", "expected_pattern": r"fast-reroute\s+per-prefix\s+ti-lfa[\s\S]*commit", "hint": "IOS-XR changes do nothing until `commit`!", "points": 40},
        ],
        "Never forget `commit` on IOS-XR—all config stays uncommitted in the target buffer until committed.",
        "```ios\nrouter isis SP-CORE\n is-type level-2-only\n net 49.0001.0102.5500.0001.00\n address-family ipv4 unicast\n  metric-style wide\n  segment-routing mpls\n interface Loopback0\n  passive\n  address-family ipv4 unicast\n   prefix-sid index 1\n interface GigabitEthernet0/0/0/0\n  point-to-point\n  address-family ipv4 unicast\n   fast-reroute per-prefix\n   fast-reroute per-prefix ti-lfa\ncommit\n```",
    ),
    _lab(
        "LAB_40", "T6", "Service Provider", "300-515",
        "IOS-XR (SPVI): MPLS L3VPN VRF + Fixing Zero-Prefix eBGP Mandatory RPL",
        "IOS-XR", "TROUBLESHOOT", 4, 18, "XR-PE1", "RP/0/RP0/CPU0:XR-PE1(config)#",
        "vrf CUST1\n address-family ipv4 unicast\n  import route-target\n   65000:10\n  export route-target\n   65000:10\nrouter bgp 65000\n vrf CUST1\n  rd 65000:10\n  neighbor 192.0.2.2\n   remote-as 65101\n   address-family ipv4 unicast",
        "CE peer `192.0.2.2` is `Established` on `XR-PE1`, yet `0` prefixes are sent or received. Create an RPL `PASS-CE` permitting prefixes, attach it both `in` and `out` under VRF `CUST1` neighbor `192.0.2.2`, and `commit`.",
        [
            {"instruction": "Create route-policy PASS-CE with pass and end-policy", "expected_pattern": r"route-policy\s+PASS-CE[\s\S]*pass[\s\S]*end-policy", "hint": "RPL blocks close with `end-policy`", "points": 35},
            {"instruction": "Attach route-policy PASS-CE inbound and outbound on eBGP peer 192.0.2.2", "expected_pattern": r"route-policy\s+PASS-CE\s+in[\s\S]*route-policy\s+PASS-CE\s+out", "hint": "IOS-XR RFC 8212 denies all eBGP routes without explicit RPL", "points": 45},
            {"instruction": "Commit IOS-XR configuration", "expected_pattern": r"\bcommit\b", "hint": "Activate configuration with `commit`", "points": 20},
        ],
        "IOS-XR requires explicit inbound AND outbound `route-policy` on every eBGP neighbor.",
        "```ios\nroute-policy PASS-CE\n pass\nend-policy\nrouter bgp 65000\n vrf CUST1\n  neighbor 192.0.2.2\n   address-family ipv4 unicast\n    route-policy PASS-CE in\n    route-policy PASS-CE out\ncommit\n```",
    ),
    _lab(
        "LAB_41", "T6", "Service Provider", "300-510",
        "IOS-XR (SPRI): Safe Change Control via `commit confirmed` & Config Rollback",
        "IOS-XR", "CLI_LABLET", 2, 10, "XR-CORE2", "RP/0/RP0/CPU0:XR-CORE2(config)#",
        "! Remote PE router — risk of losing SSH management during BGP policy change",
        "Apply a staged BGP change with a 60-second automatic rollback guard (`commit confirmed 60`), verify the commit history (`show configuration commit list`), and confirm or roll back the last commit safely.",
        [
            {"instruction": "Commit with 60-second auto-rollback timer", "expected_pattern": r"commit\s+confirmed\s+60", "hint": "Reverts automatically if not confirmed within 60 seconds", "points": 40},
            {"instruction": "Confirm the commit after verifying reachability", "expected_pattern": r"^commit\b|\ncommit\b", "hint": "Run plain `commit` to make it permanent", "points": 25},
            {"instruction": "Inspect commit IDs or roll back last 1 commit", "expected_pattern": r"(show\s+configuration\s+commit\s+list|rollback\s+configuration\s+last\s+1)", "hint": "Use `show configuration commit list` and `rollback configuration last 1`", "points": 35},
        ],
        "`commit confirmed <seconds>` is the SP engineer's lifeline when editing live remote PE routers.",
        "```ios\ncommit confirmed 60\n! Verify SSH/BGP health, then:\ncommit\nshow configuration commit list\n! If rollback needed:\nrollback configuration last 1\n```",
    ),
    _lab(
        "LAB_42", "T6", "Service Provider", "350-501",
        "IOS-XR (SPCOR/SPCNI): SRv6 Micro-SID (uSID) Locator & IS-IS IPv6 Advertisement",
        "IOS-XR", "CLI_LABLET", 5, 18, "XR-SRV6-PE1", "RP/0/RP0/CPU0:XR-SRV6-PE1(config)#",
        "segment-routing\n srv6\n  encapsulation\n   source-address fc00:0:1::1",
        "Configure an SRv6 uSID locator `MAIN` with prefix `fc00:0:1::/48` (`micro-segment behavior unode psp-usd`), advertise locator `MAIN` inside `router isis CORE` `address-family ipv6 unicast`, and `commit`.",
        [
            {"instruction": "Define SRv6 locator MAIN prefix fc00:0:1::/48 with uSID behavior", "expected_pattern": r"locator\s+MAIN[\s\S]*micro-segment\s+behavior\s+unode[\s\S]*prefix\s+fc00:0:1::/48", "hint": "Configure under `segment-routing srv6 locators`", "points": 45},
            {"instruction": "Advertise SRv6 locator MAIN in IS-IS IPv6 unicast", "expected_pattern": r"segment-routing\s+srv6[\s\S]*locator\s+MAIN", "hint": "Enable under `router isis CORE` → `address-family ipv6 unicast`", "points": 35},
            {"instruction": "Commit SRv6 configuration", "expected_pattern": r"\bcommit\b", "hint": "Commit IOS-XR changes", "points": 20},
        ],
        "SRv6 uSID packs up to six 16-bit micro-SIDs inside a single 128-bit IPv6 header—zero MPLS stack needed!",
        "```ios\nsegment-routing\n srv6\n  locators\n   locator MAIN\n    micro-segment behavior unode psp-usd\n    prefix fc00:0:1::/48\nrouter isis CORE\n address-family ipv6 unicast\n  segment-routing srv6\n   locator MAIN\ncommit\n```",
    ),

    # --- T7 COLLABORATION (IOS-XE CUBE: 1 lab) & T8 CYBERSECURITY (PYTHON-NETMIKO/XDR: 1 lab) ---
    _lab(
        "LAB_43", "T7", "Collaboration", "350-801",
        "IOS-XE (CLCOR v2.0): CUBE Local Gateway SIP-TLS Trunk for Webex Calling & DSCP Marking",
        "IOS-XE", "CLI_LABLET", 4, 16, "CUBE-GW1", "CUBE-GW1(config)#",
        "voice service voip\n mode border-element\n allow-connections sip to sip",
        "Configure CUBE `CUBE-GW1` as a Webex Calling Local Gateway: force Early Offer (`early-offer forced`), configure outbound `dial-peer voice 100 voip` using `session protocol sipv2`, `session transport tcp tls`, `dtmf-relay rtp-nte`, and mark voice/signaling QoS (`ip qos dscp ef media` & `ip qos dscp cs3 signaling`).",
        [
            {"instruction": "Enable forced SIP Early Offer under voice service voip -> sip", "expected_pattern": r"early-offer\s+forced", "hint": "Webex Calling / ITSP trunks typically expect Early Offer", "points": 25},
            {"instruction": "Configure dial-peer 100 with SIPv2 over TCP TLS and rtp-nte DTMF", "expected_pattern": r"dial-peer\s+voice\s+100\s+voip[\s\S]*session\s+protocol\s+sipv2[\s\S]*session\s+transport\s+tcp\s+tls[\s\S]*dtmf-relay\s+rtp-nte", "hint": "SIP-TLS runs on TCP 5061", "points": 45},
            {"instruction": "Mark media DSCP EF and signaling DSCP CS3", "expected_pattern": r"ip\s+qos\s+dscp\s+ef\s+media[\s\S]*ip\s+qos\s+dscp\s+cs3\s+signaling", "hint": "EF=46 for RTP media, CS3=24 for SIP signaling", "points": 30},
        ],
        "Voice RTP always maps to DSCP EF (46); SIP signaling maps to DSCP CS3 (24).",
        "```ios\nvoice service voip\n sip\n  early-offer forced\ndial-peer voice 100 voip\n destination-pattern +1[2-9]..[2-9]......\n session protocol sipv2\n session transport tcp tls\n dtmf-relay rtp-nte\n ip qos dscp ef media\n ip qos dscp cs3 signaling\n codec g711ulaw\n```",
    ),
    _lab(
        "LAB_44", "T8", "Cybersecurity", "350-201",
        "PYTHON-NETMIKO / SOAR (CBRCOR/CBRFIR): Automated Compromised-Host Quarantine via ISE ANC API",
        "PYTHON-NETMIKO", "AUTOMATION_LAB", 4, 15, "SOC-SOAR1", "soc@xdr:~/playbooks$",
        "# Endpoint MAC 00:50:56:AA:BB:CC triggered C2 beacon alert — preserve RAM, isolate network!",
        "Write a Python `requests` SOAR action calling Cisco ISE ERS Adaptive Network Control (`PUT /ers/config/ancendpoint/apply`) to quarantine MAC `00:50:56:AA:BB:CC` with policy `QUARANTINE_SOC` (preserving live RAM for DFIR capture instead of shutting down the host) and verify HTTP `204`.",
        [
            {"instruction": "Call ISE ERS ancendpoint/apply endpoint via HTTP PUT", "expected_pattern": r"(/ers/config/ancendpoint/apply[\s\S]*requests\.put|requests\.put\([^)]*/ers/config/ancendpoint/apply)", "hint": "ISE ANC apply uses HTTP PUT with JSON payload", "points": 40},
            {"instruction": "Include macAddress 00:50:56:AA:BB:CC and policyName QUARANTINE_SOC", "expected_pattern": r"00:50:56:AA:BB:CC[\s\S]*QUARANTINE_SOC", "hint": "Specify both `macAddress` and `policyName`", "points": 35},
            {"instruction": "Send ERS JSON headers and assert status_code == 204", "expected_pattern": r"application/json[\s\S]*204", "hint": "ISE ANC apply returns HTTP 204 No Content on success", "points": 25},
        ],
        "Network quarantine via ISE ANC/CoA stops lateral movement immediately while preserving volatile memory for CBRFIR forensics.",
        "```python\nimport requests\nurl = 'https://ise.corp.local:9060/ers/config/ancendpoint/apply'\nheaders = {'Accept': 'application/json', 'Content-Type': 'application/json'}\npayload = {\n    'OperationAdditionalData': {\n        'additionalData': [\n            {'name': 'macAddress', 'value': '00:50:56:AA:BB:CC'},\n            {'name': 'policyName', 'value': 'QUARANTINE_SOC'},\n        ]\n    }\n}\nresp = requests.put(url, headers=headers, json=payload, auth=('ers-soc', 'Secret!'), verify=True)\nassert resp.status_code == 204\n```",
    ),
]


def _q(
    qid: str,
    domain_id: str,
    track: str,
    paper_code: str,
    item_type: str,
    stem: str,
    options: list[str],
    correct: list[int],
    explanation: str,
    distractors: list[str],
    citation: str,
    trap: str = "",
    provenance: str = "BLUEPRINT_SCENARIO",
    difficulty: int = 3,
    tags: list[str] | None = None,
) -> dict[str, Any]:
    return {
        "id": qid,
        "domain_id": domain_id,
        "track": track,
        "paper_code": paper_code,
        "item_type": item_type,
        "stem": stem,
        "options": options,
        "correct_indices": correct,
        "explanation_right": explanation,
        "distractor_analysis": {str(i): d for i, d in enumerate(distractors)},
        "official_citation": citation,
        "community_trap_warning": trap,
        "community_key_corrected": bool(trap),
        "provenance": provenance,
        "difficulty": difficulty,
        "tags": tags or [paper_code, track.lower()],
    }


QUESTIONS: list[dict[str, Any]] = [
    # ===================== T1 ENTERPRISE (36 Questions) =====================
    _q(
        "CCNP_Q_001", "T1", "Enterprise", "350-401", "MCQ",
        "An enterprise candidate preparing for 350-401 ENCOR v1.2 (effective March 19, 2026) asks how wireless topics are assessed on the updated ENCOR exam. Which statement is accurate?",
        [
            "Wireless topics were removed from 350-401 ENCOR v1.2 and moved into the relaunched CCNP Wireless track (350-101 WLCOR).",
            "ENCOR v1.2 increased wireless RF and Catalyst 9800 weight to 30% of the blueprint.",
            "Wireless remains unchanged in ENCOR v1.2 while 300-425 ENWLSD continues as an active Enterprise concentration.",
            "Only Wi-Fi 7 6 GHz AFC topics were added to ENCOR v1.2 without altering legacy AireOS topics.",
        ],
        [0],
        "Effective March 19, 2026, Cisco removed wireless topics from 350-401 ENCOR v1.2 and relaunched standalone CCNP Wireless anchored by 350-101 WLCOR v1.0, 300-110 WLSD, and 300-120 WLSI.",
        [
            "Correct — Cisco 350-401 ENCOR v1.2 (Mar 19, 2026) explicitly removed wireless and migrated it to CCNP Wireless.",
            "Incorrect — wireless weight was removed, not increased.",
            "Incorrect — 300-425 ENWLSD and 300-430 ENWLSI were retired from Enterprise and replaced by 300-110 WLSD and 300-120 WLSI.",
            "Incorrect — Wi-Fi 7 and 6 GHz AFC belong to 350-101 WLCOR v1.0, not ENCOR v1.2.",
        ],
        "Cisco 350-401 ENCOR v1.2 & 350-101 WLCOR v1.0 Official Blueprints (March 19, 2026)",
        trap="COMMUNITY KEY TRAP: Outdated pre-2026 ENCOR v1.1 practice banks still test CAPWAP/AireOS/WLC roaming under 350-401. On ENCOR v1.2 (Mar 19, 2026), wireless is removed and tested under 350-101 WLCOR.",
        provenance="OFFICIAL_SAMPLE", difficulty=2, tags=["350-401", "encor-v1.2", "delta-2026"],
    ),
    _q(
        "CCNP_Q_002", "T1", "Enterprise", "350-401", "MCQ",
        "Two IOS-XE routers connected via GigabitEthernet0/0/1 are configured for OSPFv2 Area 0. `show ip ospf neighbor` repeatedly shows both peers alternating between `EXSTART` and `EXCHANGE` before dropping to `DOWN`. What is the most likely root cause?",
        [
            "A mismatched IP MTU between the two GigabitEthernet0/0/1 interfaces.",
            "A mismatched OSPF Hello or Dead timer on GigabitEthernet0/0/1.",
            "Both routers have identical OSPF Area IDs configured.",
            "One interface is configured with `passive-interface`.",
        ],
        [0],
        "In RFC 2328, OSPF neighbors verify Hello/Dead timers, Area ID, and auth before reaching 2-Way. During ExStart/Exchange, routers compare the Interface MTU field inside Database Description (DBD) packets; a mismatch halts adjacency at ExStart.",
        [
            "Correct — DBD packets advertise Interface MTU during ExStart; a mismatch stalls progression to Loading/Full.",
            "Incorrect — mismatched Hello/Dead timers prevent the neighbor from ever leaving Init/Down.",
            "Incorrect — matching Area IDs is required for adjacency to succeed.",
            "Incorrect — `passive-interface` suppresses Hellos altogether, so no neighbor state appears.",
        ],
        "RFC 2328 Section 10.6 & Cisco IOS-XE OSPF Troubleshooting Guide",
        trap="COMMUNITY KEY TRAP: Many community forums blame Hello/Dead timer mismatch for ExStart hangs. Timer mismatches fail BEFORE 2-Way; ExStart/Exchange hangs point specifically to IP MTU mismatch (or unicast drop).",
        provenance="PUBLIC_WEB_VERIFIED", difficulty=3, tags=["350-401", "ospf", "mtu", "exstart"],
    ),
    _q(
        "CCNP_Q_003", "T1", "Enterprise", "350-401", "MCQ",
        "An EIGRP router has a Successor route to `10.88.0.0/16` with Feasible Distance (FD) `30720`. Two alternate neighbors advertise `10.88.0.0/16`: Neighbor B reports Advertised Distance (AD) `30720` with total metric `33280`, and Neighbor C reports AD `28160` with total metric `40960`. If `variance 2` is configured, which paths are installed in the RIB?",
        [
            "Successor and Neighbor C only.",
            "Successor, Neighbor B, and Neighbor C.",
            "Successor and Neighbor B only.",
            "Successor only because Neighbor C has a higher total metric than Neighbor B.",
        ],
        [0],
        "EIGRP Feasibility Condition (RFC 7868) strictly requires `AD < FD`. Neighbor B has `AD == FD` (30720 is NOT strictly less than 30720), so it fails FC and cannot be a Feasible Successor or used by `variance`. Neighbor C has `AD 28160 < FD 30720` AND total metric `40960 <= 30720 × 2 (61440)`, so it is installed.",
        [
            "Correct — Neighbor C satisfies `AD < FD` (28160 < 30720) and `metric <= FD * 2` (40960 <= 61440).",
            "Incorrect — Neighbor B fails the strict inequality `AD < FD` (30720 == 30720).",
            "Incorrect — Neighbor B is NOT a Feasible Successor even though its total metric is lower than Neighbor C's.",
            "Incorrect — `variance 2` installs any Feasible Successor with total metric up to 61440.",
        ],
        "RFC 7868 (EIGRP) & Cisco IOS-XE IP Routing: EIGRP Configuration Guide",
        trap="COMMUNITY KEY TRAP: Numerous unofficial dumps mistakenly apply `AD <= FD` and include Neighbor B. RFC 7868 strictly mandates `AD < FD` to prove loop-freedom.",
        provenance="PUBLIC_WEB_VERIFIED", difficulty=4, tags=["350-401", "eigrp", "feasibility-condition", "variance"],
    ),
    _q(
        "CCNP_Q_004", "T1", "Enterprise", "350-401", "MCQ",
        "An enterprise edge router receives prefix `198.51.100.0/24` via two eBGP peers in DIFFERENT neighbor ASNs: ISP-1 (AS 65101) sends MED `10`, and ISP-2 (AS 65102) sends MED `500`. Weight, LOCAL_PREF, AS_PATH length, and Origin are tied. Which statement describes Cisco IOS-XE default BGP best-path behavior?",
        [
            "BGP skips MED comparison because the paths come from different neighbor ASNs and proceeds to the next tie-breaker (eBGP vs iBGP / oldest path).",
            "BGP immediately selects ISP-1 because MED 10 is lower than MED 500.",
            "BGP immediately selects ISP-2 because higher MED is preferred over lower MED.",
            "BGP installs both routes automatically via ECMP without `maximum-paths`.",
        ],
        [0],
        "Per RFC 4271 and Cisco IOS-XE default behavior, MED is compared ONLY between routes learned from the SAME neighboring AS unless `bgp always-compare-med` is explicitly configured.",
        [
            "Correct — default IOS-XE skips MED across distinct neighbor ASNs (AS 65101 vs AS 65102).",
            "Incorrect — only true if `bgp always-compare-med` were enabled.",
            "Incorrect — lower MED is preferred when MED is compared, never higher.",
            "Incorrect — BGP installs only one best path by default unless `maximum-paths` is configured.",
        ],
        "RFC 4271 Section 9.1.2.2 & Cisco IOS-XE BGP Best Path Selection Algorithm",
        trap="COMMUNITY KEY TRAP: Many community keys claim BGP picks the lower MED between two different ISPs by default. Without `bgp always-compare-med`, MED is ignored across different neighbor ASNs!",
        provenance="PUBLIC_WEB_VERIFIED", difficulty=4, tags=["350-401", "bgp", "med", "best-path"],
    ),
    _q(
        "CCNP_Q_005", "T1", "Enterprise", "350-401", "MULTI_SELECT",
        "Which TWO configuration parameters must match identically on two Catalyst 9300 switches for them to belong to the same MSTP (IEEE 802.1s) region? (Choose two.)",
        [
            "MST Region Name (case-sensitive)",
            "MST Revision Number",
            "Bridge Priority for Instance 0",
            "Root Port Cost Calculation Method (short vs long)",
            "VTP Domain Name",
        ],
        [0, 1],
        "An MST region is uniquely defined by three matching attributes: Region Name, Revision Number, and the VLAN-to-Instance mapping table (transmitted as a 16-byte MD5 digest in MST BPDUs).",
        [
            "Correct — Region Name is one of the 3 mandatory MST region-matching attributes.",
            "Correct — Revision Number is one of the 3 mandatory MST region-matching attributes.",
            "Incorrect — Bridge Priority determines the Root Bridge, not region membership.",
            "Incorrect — path cost method does not govern MST region boundaries.",
            "Incorrect — VTP domain is independent of IEEE 802.1s MST regions.",
        ],
        "IEEE 802.1Q / 802.1s & Cisco IOS-XE Catalyst 9300 Layer 2 Configuration Guide",
        provenance="OFFICIAL_SAMPLE", difficulty=2, tags=["350-401", "mstp", "stp"],
    ),
    _q(
        "CCNP_Q_006", "T1", "Enterprise", "350-401", "MCQ",
        "An engineer attempts to harden an uplink switchport on a Catalyst 9500 by configuring both `spanning-tree guard root` and `spanning-tree guard loop` on `TenGigabitEthernet1/0/1`. What is the result on Cisco IOS-XE?",
        [
            "The two features are mutually exclusive on the same interface; enabling Loop Guard disables Root Guard.",
            "Both features activate simultaneously and place the port into `inconsistent` state on any BPDU.",
            "The switch automatically converts the port into an LACP EtherChannel.",
            "Root Guard protects the port while Loop Guard moves to global mode automatically.",
        ],
        [0],
        "Root Guard protects Designated ports facing downstream switches from superior BPDUs, while Loop Guard protects Root/Alternate ports facing upstream switches from missing BPDUs. On IOS-XE they are mutually exclusive per interface.",
        [
            "Correct — configuring one replaces/disables the other on the same port.",
            "Incorrect — IOS-XE prevents both from running concurrently on one interface.",
            "Incorrect — STP guards have no effect on EtherChannel bundling.",
            "Incorrect — interface-level Loop Guard does not enable global Loop Guard.",
        ],
        "Cisco IOS-XE Catalyst 9500 Spanning Tree Protocol Configuration Guide",
        trap="COMMUNITY KEY TRAP: Many dumps list 'enable both Root Guard and Loop Guard on all trunk ports' as a best practice. They are mutually exclusive per interface!",
        provenance="PUBLIC_WEB_VERIFIED", difficulty=3, tags=["350-401", "stp", "root-guard", "loop-guard"],
    ),
    _q(
        "CCNP_Q_007", "T1", "Enterprise", "350-401", "MCQ",
        "In a Cisco SD-Access fabric, which protocol maintains the Endpoint ID (EID) to Routing Locator (RLOC) mapping database on Control Plane Nodes, and which encapsulation carries the 16-bit Scalable Group Tag (SGT) in the data plane?",
        [
            "LISP for control plane; VXLAN-GPO for data plane",
            "MP-BGP EVPN for control plane; MPLS LDP for data plane",
            "IS-IS for control plane; GRE for data plane",
            "OMP for control plane; IPsec ESP for data plane",
        ],
        [0],
        "Cisco SD-Access uses LISP (Locator/ID Separation Protocol) for its Host Tracking Database (EID→RLOC mappings) and VXLAN-GPO (Group Policy Option) to transport both the 24-bit VNI (Virtual Network) and 16-bit SGT.",
        [
            "Correct — LISP maps EIDs to RLOCs and VXLAN-GPO transports VNI + SGT.",
            "Incorrect — MP-BGP EVPN is used in Data Center VXLAN fabrics, not SD-Access campus control plane.",
            "Incorrect — IS-IS is the automated SD-Access IP underlay IGP, not the overlay EID/RLOC control plane.",
            "Incorrect — OMP + IPsec describes Cisco Catalyst SD-WAN, not SD-Access.",
        ],
        "Cisco SD-Access Solution Design Guide (CVD) & 350-401 ENCOR v1.2",
        provenance="OFFICIAL_SAMPLE", difficulty=2, tags=["350-401", "sd-access", "lisp", "vxlan"],
    ),
    _q(
        "CCNP_Q_008", "T1", "Enterprise", "350-401", "MCQ",
        "An IOS-XE router learns `10.50.0.0/16` via two OSPF paths: an Intra-Area (`O`) route through a 100 Mbps link (cost 1000) and an Inter-Area (`O IA`) route through a 10 Gbps link (cost 10). Which route does OSPF install into the RIB?",
        [
            "The Intra-Area (`O`) route with cost 1000.",
            "The Inter-Area (`O IA`) route with cost 10.",
            "Both routes via unequal-cost load balancing.",
            "Neither route until `auto-cost reference-bandwidth` is raised.",
        ],
        [0],
        "Per RFC 2328, OSPF strictly prefers route types in the order `O > O IA > O E1 > O E2 > O N1 > O N2` regardless of cumulative cost. Intra-Area (`O`) always beats Inter-Area (`O IA`).",
        [
            "Correct — OSPF path type precedence (`O > O IA`) overrides lower cost.",
            "Incorrect — cost is only compared among routes of the same OSPF route type.",
            "Incorrect — OSPF never supports unequal-cost load balancing.",
            "Incorrect — reference bandwidth does not change OSPF route-type precedence.",
        ],
        "RFC 2328 Section 16 & Cisco IOS-XE OSPF Path Selection Reference",
        trap="COMMUNITY KEY TRAP: Candidates often pick the lower-cost 10G path (`O IA` cost 10). OSPF ALWAYS prefers `O` over `O IA` even if the intra-area cost is 100× worse!",
        provenance="PUBLIC_WEB_VERIFIED", difficulty=3, tags=["350-401", "ospf", "path-selection"],
    ),
    _q(
        "CCNP_Q_009", "T1", "Enterprise", "350-401", "MCQ",
        "An HSRPv2 group `45` (`0x2D`) is active on a Catalyst 9500 SVI. Which virtual MAC address and multicast destination IP does HSRPv2 advertise?",
        [
            "Virtual MAC `0000.0c9f.f02d` and multicast `224.0.0.102`",
            "Virtual MAC `0000.0c07.ac2d` and multicast `224.0.0.2`",
            "Virtual MAC `0000.5e00.012d` and multicast `224.0.0.18`",
            "Virtual MAC `0007.b400.2d01` and multicast `224.0.0.102`",
        ],
        [0],
        "HSRPv2 supports groups 0–4095 using virtual MAC range `0000.0c9f.f000`–`0000.0c9f.ffff` (45 decimal = `02d` hex) and multicast IP `224.0.0.102` (UDP 1985).",
        [
            "Correct — HSRPv2 uses `0000.0c9f.fXXX` and `224.0.0.102`.",
            "Incorrect — `0000.0c07.acXX` and `224.0.0.2` belong to HSRPv1.",
            "Incorrect — `0000.5e00.01XX` and `224.0.0.18` belong to VRRP (RFC 5798).",
            "Incorrect — `0007.b400.XXYY` belongs to Cisco GLBP.",
        ],
        "Cisco IOS-XE First Hop Redundancy Protocols Configuration Guide",
        trap="COMMUNITY KEY TRAP: Many dumps confuse HSRPv1 (`0000.0c07.acXX` / `224.0.0.2`) with HSRPv2 (`0000.0c9f.fXXX` / `224.0.0.102`). Always verify the HSRP version in the stem!",
        provenance="BLUEPRINT_SCENARIO", difficulty=3, tags=["350-401", "hsrp", "fhrp"],
    ),
    _q(
        "CCNP_Q_010", "T1", "Enterprise", "350-401", "MCQ",
        "A BGP Route Reflector (RR) receives prefix `203.0.113.0/24` from a Non-Client iBGP peer. To which peers will the RR advertise this prefix?",
        [
            "Route Reflector Clients and eBGP peers only.",
            "All iBGP peers (Clients and Non-Clients) plus eBGP peers.",
            "Other Non-Client iBGP peers only.",
            "eBGP peers only; iBGP split-horizon blocks Clients too.",
        ],
        [0],
        "Per RFC 4456, a Route Reflector reflects Non-Client routes ONLY to its Clients and eBGP peers—never from one Non-Client to another Non-Client (Non-Clients must remain fully meshed).",
        [
            "Correct — Non-Client → Clients + eBGP only.",
            "Incorrect — Non-Client to Non-Client reflection is forbidden by RFC 4456.",
            "Incorrect — exact opposite of the RFC 4456 reflection rule.",
            "Incorrect — RRs specifically relax split-horizon toward Clients.",
        ],
        "RFC 4456 (BGP Route Reflection) & Cisco IOS-XE BGP Configuration Guide",
        trap="COMMUNITY KEY TRAP: Unofficial notes often claim 'a Route Reflector reflects all iBGP routes to all peers'. Per RFC 4456, Non-Client → Non-Client reflection is strictly FORBIDDEN!",
        provenance="OFFICIAL_SAMPLE", difficulty=3, tags=["350-401", "bgp", "route-reflector"],
    ),
    _q(
        "CCNP_Q_011", "T1", "Enterprise", "350-401", "DRAG_DROP",
        "Match the Cisco BGP Best-Path Selection order (first 4 evaluated attributes after NEXT_HOP reachability) from highest precedence (1st) to 4th precedence.",
        [
            "1. Highest Weight → 2. Highest LOCAL_PREF → 3. Locally Originated → 4. Shortest AS_PATH",
            "1. Highest LOCAL_PREF → 2. Highest Weight → 3. Shortest AS_PATH → 4. Locally Originated",
            "1. Highest Weight → 2. Shortest AS_PATH → 3. Highest LOCAL_PREF → 4. Lowest MED",
            "1. Lowest MED → 2. Highest Weight → 3. Highest LOCAL_PREF → 4. Shortest AS_PATH",
        ],
        [0],
        "Cisco BGP evaluates attributes strictly in N-WLLA-OMNI order: Next-Hop reachability → 1. Weight (highest) → 2. LOCAL_PREF (highest) → 3. Locally Originated → 4. Shortest AS_PATH.",
        [
            "Correct — matches Cisco IOS-XE BGP 13-step best-path order exactly.",
            "Incorrect — Weight is always evaluated BEFORE LOCAL_PREF.",
            "Incorrect — LOCAL_PREF and Locally Originated both precede AS_PATH.",
            "Incorrect — MED is evaluated at Step 6, after Origin.",
        ],
        "Cisco IOS-XE BGP Best Path Selection Algorithm (Document ID 13753)",
        provenance="OFFICIAL_SAMPLE", difficulty=2, tags=["350-401", "bgp", "drag-drop"],
    ),
    _q(
        "CCNP_Q_012", "T1", "Enterprise", "350-401", "MCQ",
        "An enterprise multicast network runs PIM Sparse Mode (PIM-SM). When a First-Hop Router (FHR) receives multicast packets from source `10.1.1.50` for group `239.10.10.10`, how does the FHR notify the Rendezvous Point (RP)?",
        [
            "It encapsulates the multicast data inside unicast PIM Register messages addressed to the RP.",
            "It floods the multicast packets across every interface using PIM Dense Mode prune/graft.",
            "It sends an IGMPv3 Membership Report directly to `224.0.0.13`.",
            "It waits for the RP to send a PIM `(*,G)` Join toward the source before forwarding anything.",
        ],
        [0],
        "In PIM-SM (RFC 7761), the FHR encapsulates initial source packets in unicast PIM Register messages to the RP. The RP then builds an SPT `(S,G)` Join back to the FHR and sends Register-Stop once native multicast arrives.",
        [
            "Correct — FHR sends unicast PIM Register packets to the RP.",
            "Incorrect — PIM-SM never floods-and-prunes like PIM-DM.",
            "Incorrect — IGMP operates between receivers and Last-Hop Routers, not FHR-to-RP.",
            "Incorrect — the RP cannot know source `S` exists until the FHR sends PIM Register.",
        ],
        "RFC 7761 (PIM-SM) & Cisco IOS-XE IP Multicast Configuration Guide",
        provenance="BLUEPRINT_SCENARIO", difficulty=3, tags=["350-401", "multicast", "pim-sm"],
    ),
    _q(
        "CCNP_Q_013", "T1", "Enterprise", "350-401", "MCQ",
        "An engineer configures `set community no-export` in an outbound BGP route-map on an IOS-XE router, yet `show bgp ipv4 unicast 192.0.2.0/24` on the eBGP neighbor shows no community attribute. Why?",
        [
            "The `neighbor <ip> send-community` command is missing on the advertising router.",
            "`no-export` is stripped automatically on all eBGP sessions by RFC 1997.",
            "Standard communities only work on iBGP sessions, never eBGP.",
            "The receiving router must enable `bgp community new-format` before receiving communities.",
        ],
        [0],
        "Cisco IOS-XE strips BGP community attributes outbound by default unless `neighbor <ip> send-community` (or `send-community both`) is explicitly configured.",
        [
            "Correct — IOS-XE requires explicit `send-community` per neighbor/peer-group.",
            "Incorrect — `no-export` IS specifically designed to be sent over eBGP to stop the peer AS from re-advertising further.",
            "Incorrect — communities propagate across eBGP when `send-community` is enabled.",
            "Incorrect — `new-format` only changes display notation from 32-bit decimal to `AA:NN`.",
        ],
        "RFC 1997 & Cisco IOS-XE BGP Configuration Guide",
        trap="COMMUNITY KEY TRAP: Many engineers think `no-export` cannot cross an eBGP boundary. You CAN send `no-export` to an eBGP peer (once `send-community` is configured) so that peer keeps the route inside its own AS!",
        provenance="PUBLIC_WEB_VERIFIED", difficulty=3, tags=["350-401", "bgp", "community"],
    ),
    _q(
        "CCNP_Q_014", "T1", "Enterprise", "350-401", "MCQ",
        "An IOS-XE router runs Embedded Event Manager (EEM) to shut down a misbehaving tunnel whenever Syslog reports `%OSPF-5-ADJCHG: ... FULL to DOWN`. Which EEM detector triggers on Syslog messages?",
        [
            "`event syslog pattern`",
            "`event cli pattern`",
            "`event timer watchdog`",
            "`event track`",
        ],
        [0],
        "In Cisco EEM applets, `event syslog pattern \"<regex>\"` matches console/logging Syslog messages and invokes configured `action` lines.",
        [
            "Correct — `event syslog pattern` matches Syslog messages via regular expression.",
            "Incorrect — `event cli pattern` intercepts interactive CLI commands typed by an operator.",
            "Incorrect — `event timer watchdog` fires on a recurring clock interval.",
            "Incorrect — `event track` reacts to IP SLA / object-tracking state changes.",
        ],
        "Cisco IOS-XE Embedded Event Manager Configuration Guide",
        provenance="BLUEPRINT_SCENARIO", difficulty=2, tags=["350-401", "eem", "automation"],
    ),
    _q(
        "CCNP_Q_015", "T1", "Enterprise", "350-401", "HOTSPOT",
        "Inspect the QoS policy applied outbound on a 100 Mbps WAN link: `class VOICE` has `priority percent 30`, `class VIDEO` has `bandwidth percent 25`, `class SIG` has `bandwidth percent 5`. If `class VOICE` bursts to 45 Mbps during congestion, what happens to the excess 15 Mbps of voice traffic?",
        [
            "The excess 15 Mbps is immediately policed (dropped) by the implicit LLQ policer to protect lower-priority classes from starvation.",
            "The excess 15 Mbps borrows unused bandwidth from `class VIDEO` during congestion.",
            "The excess 15 Mbps is buffered in a shaping queue until congestion clears.",
            "All 45 Mbps is forwarded unconditionally because strict priority has no upper cap.",
        ],
        [0],
        "Cisco Low Latency Queuing (`priority`) includes an **implicit policer** active during congestion. Any LLQ traffic exceeding its configured 30% (30 Mbps) rate during congestion is dropped so CBWFQ classes are not starved.",
        [
            "Correct — LLQ polices excess priority traffic during congestion.",
            "Incorrect — LLQ may exceed its rate ONLY when the link is NOT congested; during congestion the implicit policer enforces the cap.",
            "Incorrect — LLQ polices rather than shapes excess packets (buffering voice ruins jitter).",
            "Incorrect — strict priority without an implicit policer would starve routing protocols and data queues.",
        ],
        "Cisco IOS-XE Modular QoS Command-Line Interface Configuration Guide (LLQ)",
        trap="COMMUNITY KEY TRAP: Many candidates assume `priority percent 30` only sets a minimum guarantee like `bandwidth`. In Cisco LLQ, `priority` enforces BOTH strict precedence AND a hard congestion policer!",
        provenance="PUBLIC_WEB_VERIFIED", difficulty=3, tags=["350-401", "qos", "llq", "hotspot"],
    ),
    _q(
        "CCNP_Q_016", "T1", "Enterprise", "350-401", "MCQ",
        "Which DSCP decimal value corresponds to Assured Forwarding class `AF31` (commonly used for mission-critical data and RoCEv2 AI traffic)?",
        [
            "26",
            "34",
            "24",
            "46",
        ],
        [0],
        "Using RFC 2597 formula `AFxy = 8x + 2y`, `AF31 = 8(3) + 2(1) = 26` (binary `011010`).",
        [
            "Correct — `8×3 + 2×1 = 26`.",
            "Incorrect — 34 is `AF41` (`8×4 + 2×1`), used for interactive video.",
            "Incorrect — 24 is `CS3` (`8×3`), used for SIP call signaling.",
            "Incorrect — 46 is `EF` (`101110`), used for voice RTP bearer.",
        ],
        "RFC 2597 (Assured Forwarding PHB) & Cisco Enterprise QoS SRND",
        provenance="OFFICIAL_SAMPLE", difficulty=2, tags=["350-401", "qos", "dscp"],
    ),
    _q(
        "CCNP_Q_017", "T1", "Enterprise", "350-401", "LABLET",
        "An engineer configures RSPAN across two trunked Catalyst 9300 switches to mirror `Gi1/0/5` on SW1 to a sniffer on `Gi1/0/24` on SW2 using VLAN 900. Which command is REQUIRED on VLAN 900 on both switches?",
        [
            "`remote-span` under `vlan 900` configuration mode",
            "`monitor session 1 destination remote vlan 900` on SW2",
            "`spanning-tree bpdufilter enable` on VLAN 900",
            "`switchport mode private-vlan isolated` on the trunk",
        ],
        [0],
        "RSPAN requires creating a dedicated Layer 2 VLAN marked with `remote-span` on the source, intermediate, and destination switches so MAC learning is disabled and mirrored traffic floods cleanly across trunks.",
        [
            "Correct — `vlan 900` → `remote-span` designates the RSPAN transport VLAN.",
            "Incorrect — on SW2 (destination switch), VLAN 900 is the `source remote vlan 900`, not destination!",
            "Incorrect — BPDU filter is not used for RSPAN.",
            "Incorrect — Private VLANs are unrelated to RSPAN.",
        ],
        "Cisco IOS-XE Catalyst 9300 Network Management Guide (SPAN/RSPAN/ERSPAN)",
        provenance="BLUEPRINT_SCENARIO", difficulty=3, tags=["350-401", "rspan", "lablet"],
    ),
    _q(
        "CCNP_Q_018", "T1", "Enterprise", "350-401", "MCQ",
        "On a Cisco Catalyst 9500 running StackWise Virtual (SVL), what is the primary function of the Dual-Active Detection (DAD) link?",
        [
            "Detecting a split-brain condition if the StackWise Virtual Link (SVL) fails so the former active switch moves to recovery mode and avoids duplicate L2/L3 forwarding.",
            "Carrying all east-west user data-plane traffic between switch chassis.",
            "Synchronizing routing tables faster than the SVL control channel.",
            "Electing the Spanning Tree Root Bridge on access ports.",
        ],
        [0],
        "If the StackWise Virtual Link (SVL) fails completely, both switches could assume Active status (dual-active). DAD (via direct link or ePAgP) detects the split-brain and puts the old active chassis into recovery mode.",
        [
            "Correct — DAD prevents dual-active split-brain forwarding loops/IP conflicts.",
            "Incorrect — data-plane and control-plane traffic traverse the SVL, not the DAD link.",
            "Incorrect — stateful sync occurs over the SVL.",
            "Incorrect — STP root election is unrelated to SVL DAD.",
        ],
        "Cisco Catalyst 9500 High Availability Configuration Guide (StackWise Virtual)",
        provenance="OFFICIAL_SAMPLE", difficulty=2, tags=["350-401", "stackwise-virtual", "ha"],
    ),
    _q(
        "CCNP_Q_019", "T1", "Enterprise", "300-410", "MCQ",
        "In a dual-homed redistribution topology between OSPF (AD 110) and EIGRP (Internal AD 90, External AD 170) at routers R1 and R2, an EIGRP external prefix `172.16.99.0/24` redistributed into OSPF on R1 is learned by R2 via OSPF and preferred over R2's direct EIGRP external route, causing a routing loop. Why does R2 prefer OSPF?",
        [
            "OSPF External routes have AD 110, which is lower than EIGRP External AD 170.",
            "OSPF always overrides EIGRP regardless of Administrative Distance.",
            "EIGRP suppresses external routes whenever OSPF runs on the same router.",
            "OSPF Type E2 routes carry AD 90 by default.",
        ],
        [0],
        "OSPF uses AD 110 for all routes (internal and external E1/E2), whereas EIGRP uses AD 170 for external routes. R2 compares AD 110 (OSPF) vs AD 170 (EIGRP external) and installs the suboptimal OSPF path unless route-tagging and `distance ospf external 175` are applied.",
        [
            "Correct — AD 110 (OSPF E2) beats AD 170 (EIGRP External).",
            "Incorrect — Internal EIGRP (AD 90) beats OSPF (AD 110).",
            "Incorrect — EIGRP does not suppress routes automatically.",
            "Incorrect — OSPF E2 defaults to AD 110, not 90.",
        ],
        "Cisco IOS-XE ENARSI 300-410 IP Routing Redistribution Design Guide",
        trap="COMMUNITY KEY TRAP: Many examinees recall 'EIGRP (90) beats OSPF (110)' and miss that REDISTRIBUTED EIGRP routes have AD 170, losing to OSPF's AD 110!",
        provenance="PUBLIC_WEB_VERIFIED", difficulty=4, tags=["300-410", "redistribution", "ad", "ospf", "eigrp"],
    ),
    _q(
        "CCNP_Q_020", "T1", "Enterprise", "300-410", "MCQ",
        "An engineer runs `redistribute eigrp 100` under `router ospf 1` on an IOS-XE ASBR. Classful network `192.168.50.0/24` appears in OSPF, but `10.10.20.0/24` and `172.16.4.0/25` are missing from the OSPF LSDB. What caused this?",
        [
            "The `subnets` keyword was omitted from the `redistribute eigrp 100 subnets` command.",
            "OSPF requires an explicit `default-metric` before redistributing EIGRP.",
            "EIGRP external routes cannot be redistributed into OSPF Area 0.",
            "OSPF refuses to redistribute RFC 1918 private prefixes.",
        ],
        [0],
        "On IOS-XE, omitting `subnets` in `redistribute <proto> subnets` instructs OSPF to redistribute ONLY classful network boundaries (`/8`, `/16`, `/24`), silently dropping every subnetted prefix!",
        [
            "Correct — without `subnets`, IOS-XE OSPF skips all classless subnets (`10.10.20.0/24` is a subnet of Class A `10.0.0.0/8`).",
            "Incorrect — OSPF has a default seed metric of 20 (Type E2); EIGRP/RIP are the protocols requiring an explicit seed metric.",
            "Incorrect — EIGRP external routes redistribute normally into OSPF Area 0.",
            "Incorrect — OSPF has no restriction on RFC 1918 networks.",
        ],
        "Cisco IOS-XE OSPF Command Reference (`redistribute`)",
        trap="COMMUNITY KEY TRAP: Because `192.168.50.0/24` is a classful Class C network, it slips through without `subnets`, fooling engineers into thinking redistribution works while `10.x.x.0/24` subnets silently vanish!",
        provenance="PUBLIC_WEB_VERIFIED", difficulty=3, tags=["300-410", "ospf", "redistribution", "subnets"],
    ),
    _q(
        "CCNP_Q_021", "T1", "Enterprise", "300-410", "MCQ",
        "In a DMVPN Phase 3 deployment, the Hub summarizes all spoke prefixes as `10.0.0.0/8` out `Tunnel0`. What allows Spoke 1 to build a direct spoke-to-spoke IPsec tunnel to Spoke 2 despite only holding the Hub's `10.0.0.0/8` summary route?",
        [
            "The Hub sends an NHRP Redirect (`ip nhrp redirect`) and Spokes install NHRP CEF overrides (`ip nhrp shortcut`).",
            "Disabling `next-hop-self` on the Hub's EIGRP interface is sufficient for Phase 3.",
            "DMVPN Phase 3 uses static `ip nhrp map` entries between every spoke.",
            "OSPF Area 0 automatically converts hub summaries into `/32` host routes on spokes.",
        ],
        [0],
        "DMVPN Phase 3 decouples spoke-to-spoke tunneling from IGP next-hop preservation: the Hub sends NHRP Redirect upon hairpinned packets, and Spokes trigger NHRP Resolution + CEF shortcut overrides via `ip nhrp shortcut`.",
        [
            "Correct — `ip nhrp redirect` on Hub + `ip nhrp shortcut` on Spokes define Phase 3.",
            "Incorrect — preserving next-hop without summarization is DMVPN Phase 2 (which breaks if the Hub summarizes!).",
            "Incorrect — static spoke-to-spoke mappings defeat dynamic DMVPN.",
            "Incorrect — OSPF does not rewrite summaries into spoke `/32` NHRP mappings.",
        ],
        "Cisco Enterprise DMVPN Phase 3 Design Guide (300-410 ENARSI)",
        provenance="OFFICIAL_SAMPLE", difficulty=3, tags=["300-410", "dmvpn", "nhrp"],
    ),
    _q(
        "CCNP_Q_022", "T1", "Enterprise", "300-410", "MCQ",
        "An engineer configures Policy-Based Routing (PBR) using `set ip next-hop 10.1.1.2` vs `set ip default next-hop 10.1.1.2`. What is the behavioral difference?",
        [
            "`set ip next-hop` overrides the routing table first; `set ip default next-hop` checks the routing table first and applies only if no explicit (non-default) route exists.",
            "`set ip default next-hop` applies only to traffic destined to `0.0.0.0/0`.",
            "`set ip next-hop` requires BFD tracking, whereas `set ip default next-hop` does not.",
            "There is no difference on IOS-XE CEF-switched packets.",
        ],
        [0],
        "Regular `set ip next-hop` intercepts matched traffic BEFORE consulting the RIB. `set ip default next-hop` lets the router look up an explicit destination route in the RIB first, intervening only if the packet would otherwise use the default route or be dropped.",
        [
            "Correct — `default` instructs PBR to check the RIB for a specific route first.",
            "Incorrect — it triggers whenever no specific matching RIB route exists, not only for destination 0.0.0.0.",
            "Incorrect — neither command mandates BFD.",
            "Incorrect — IOS-XE CEF strictly enforces the order difference.",
        ],
        "Cisco IOS-XE IP Routing: Protocol-Independent Configuration Guide (PBR)",
        trap="COMMUNITY KEY TRAP: Many candidates think `set ip default next-hop` only matches traffic destined to `0.0.0.0/0`. Actually, it means 'check the RIB for a specific route first; only apply PBR if no specific route exists'!",
        provenance="PUBLIC_WEB_VERIFIED", difficulty=3, tags=["300-410", "pbr", "routing"],
    ),
    _q(
        "CCNP_Q_023", "T1", "Enterprise", "300-410", "MCQ",
        "An OSPF Area 30 is configured as a standard NSSA (`area 30 nssa`, WITHOUT `no-summary`). Why do internal Area 30 routers lack a default route (`0.0.0.0/0`) to reach external Type-5 prefixes in Area 0?",
        [
            "A standard NSSA ABR does NOT inject a default route automatically; you must configure `area 30 nssa default-information-originate` (or use Totally NSSA `no-summary`).",
            "NSSA areas forbid default routes completely.",
            "Only the ASBR inside Area 30 can originate a default route.",
            "Type-7 LSAs automatically block Type-3 default routes.",
        ],
        [0],
        "Unlike a standard Stub area (which automatically injects a Type-3 `0.0.0.0/0`), a standard NSSA does NOT generate a default route automatically. You must add `default-information-originate` (Type-7 default) or `no-summary` (Type-3 default).",
        [
            "Correct — standard NSSA requires explicit `default-information-originate` or `no-summary`.",
            "Incorrect — NSSA supports both Type-7 and Type-3 default routes.",
            "Incorrect — the NSSA ABR injects the default toward Area 0.",
            "Incorrect — Totally NSSA routinely injects a Type-3 default alongside Type-7 LSAs.",
        ],
        "RFC 3101 (OSPF NSSA Option) & Cisco IOS-XE OSPF Configuration Guide",
        trap="COMMUNITY KEY TRAP: Candidates assume NSSA behaves like a Stub area and injects a `0.0.0.0/0` default automatically. Only Stub, Totally Stubby, and Totally NSSA inject defaults automatically—plain NSSA does NOT!",
        provenance="PUBLIC_WEB_VERIFIED", difficulty=4, tags=["300-410", "ospf", "nssa"],
    ),
    _q(
        "CCNP_Q_024", "T1", "Enterprise", "300-410", "MCQ",
        "An engineer implements Unicast Reverse Path Forwarding (uRPF) in **Strict Mode** (`ip verify unicast source reachable-via rx`) on a dual-homed ISP edge interface with asymmetric BGP routing. What problem occurs?",
        [
            "Legitimate inbound packets arriving on an interface that is not the best-path return interface in the FIB are dropped.",
            "Outbound BGP updates are filtered by uRPF.",
            "uRPF Strict Mode only inspects packets matching an ACL.",
            "Strict Mode automatically switches to Loose Mode when BGP is active.",
        ],
        [0],
        "uRPF Strict Mode requires that the source IP exist in the CEF FIB AND that the best return path point back out the EXACT ingress interface. Asymmetric multihomed internet links require **Loose Mode** (`reachable-via any`).",
        [
            "Correct — asymmetric return paths fail Strict Mode's ingress-interface match and drop legitimate traffic.",
            "Incorrect — uRPF checks ingress source IPs, not outbound BGP control packets.",
            "Incorrect — ACLs in uRPF are optional exception lists, not triggers.",
            "Incorrect — IOS-XE never auto-downgrades Strict Mode to Loose Mode.",
        ],
        "RFC 3704 & Cisco IOS-XE Security Configuration Guide (Unicast RPF)",
        provenance="OFFICIAL_SAMPLE", difficulty=3, tags=["300-410", "urpf", "security"],
    ),
    _q(
        "CCNP_Q_025", "T1", "Enterprise", "300-410", "MCQ",
        "In an MPLS LDP network on IOS-XE, what happens when the egress PE router advertises an **Implicit Null (Label 3)** to its upstream P router?",
        [
            "The penultimate P router pops the outer transport label before forwarding the packet to the egress PE (Penultimate Hop Popping), saving an extra LFIB lookup.",
            "The egress PE drops all labeled packets matching label 3.",
            "The P router pushes an extra Explicit Null label 0 to preserve QoS EXP bits.",
            "LDP tears down the session due to a reserved label error.",
        ],
        [0],
        "Implicit Null (Label 3) instructs the Penultimate (second-to-last) P router to perform PHP—popping the top transport label so the egress PE does a single lookup (inner VPN label or IP FIB) instead of two.",
        [
            "Correct — Label 3 triggers Penultimate Hop Popping (PHP).",
            "Incorrect — Label 3 is signaled in control plane only and never appears on the wire.",
            "Incorrect — Explicit Null (Label 0 for IPv4 / 2 for IPv6) is a separate feature used when preserving EXP/TC QoS bits to the final hop.",
            "Incorrect — Label 3 is standard RFC 3032 behavior.",
        ],
        "RFC 3032 (MPLS Label Stack Encoding) & Cisco IOS-XE MPLS LDP Guide",
        trap="COMMUNITY KEY TRAP: Examinees frequently confuse Implicit Null (Label 3, pops top label at penultimate P router) with Explicit Null (Label 0 for IPv4, keeps a dummy label on the wire to preserve QoS EXP bits).",
        provenance="BLUEPRINT_SCENARIO", difficulty=3, tags=["300-410", "mpls", "php", "ldp"],
    ),
    _q(
        "CCNP_Q_026", "T1", "Enterprise", "300-410", "MCQ",
        "An IPv6 host uses SLAAC with Router Advertisements (RAs) where the **M-flag = 0** and **O-flag = 1**. How does the host obtain its IPv6 address and DNS server information?",
        [
            "It generates its IPv6 address via SLAAC from the RA prefix and queries Stateless DHCPv6 for DNS/domain options.",
            "It obtains both its IPv6 address and DNS options from Stateful DHCPv6.",
            "It uses SLAAC with RDNSS only and sends no DHCPv6 packets.",
            "It ignores the RA completely and falls back to link-local addressing.",
        ],
        [0],
        "In RFC 4861/8415, `M=0` (Managed=off) + `O=1` (Other Config=on) instructs hosts to configure their IPv6 address via SLAAC and request non-address options (DNS, NTP, domain search) via Stateless DHCPv6.",
        [
            "Correct — `M=0, O=1` = Stateless DHCPv6 + SLAAC addressing.",
            "Incorrect — Stateful DHCPv6 requires `M=1`.",
            "Incorrect — `M=0, O=0` uses pure SLAAC / RDNSS without DHCPv6.",
            "Incorrect — hosts process the RA prefix normally when the A-flag is set.",
        ],
        "RFC 4861 (IPv6 Neighbor Discovery) & Cisco IOS-XE IPv6 Configuration Guide",
        trap="COMMUNITY KEY TRAP: Community flashcards often mix up Stateful (`M=1`) vs Stateless (`M=0, O=1`) DHCPv6 flags. Remember: `M` = Managed Address, `O` = Other Config (DNS) only!",
        provenance="BLUEPRINT_SCENARIO", difficulty=2, tags=["300-410", "ipv6", "slaac", "dhcpv6"],
    ),
    _q(
        "CCNP_Q_027", "T1", "Enterprise", "300-415", "MCQ",
        "In Cisco Catalyst SD-WAN (300-415 ENSDWI), how do two WAN Edge routers (cEdges) establish data-plane IPsec encryption keys between each other?",
        [
            "Each WAN Edge generates local symmetric IPsec keys and advertises them inside OMP TLOC routes via the SD-WAN Controller (vSmart) over DTLS/TLS.",
            "WAN Edges run peer-to-peer IKEv2 Main Mode directly with every other WAN Edge.",
            "The SD-WAN Validator (vBond) generates and pushes shared static pre-shared keys to every site.",
            "IPsec keys are negotiated inside BFD hello frames.",
        ],
        [0],
        "Cisco Catalyst SD-WAN eliminates `O(N^2)` peer-to-peer IKEv2 sessions by exchanging each edge's symmetric AES-256-GCM IPsec SA keys inside OMP TLOC advertisements distributed securely through the Controller (vSmart).",
        [
            "Correct — OMP distributes IPsec SA keys inside TLOC updates over authenticated DTLS/TLS control tunnels.",
            "Incorrect — WAN Edges do NOT run IKE/IKEv2 with each other.",
            "Incorrect — Validator (vBond) handles initial certificate auth and NAT traversal, not IPsec data-plane key distribution.",
            "Incorrect — BFD measures loss/latency/jitter inside already-encrypted IPsec tunnels.",
        ],
        "Cisco Catalyst SD-WAN Systems and Interfaces Configuration Guide (300-415 ENSDWI)",
        trap="COMMUNITY KEY TRAP: Engineers with traditional IPsec/DMVPN backgrounds routinely guess 'IKEv2 between WAN edges'. Catalyst SD-WAN uses OMP via vSmart to distribute IPsec keys!",
        provenance="OFFICIAL_SAMPLE", difficulty=3, tags=["300-415", "sd-wan", "omp", "ipsec"],
    ),
    _q(
        "CCNP_Q_028", "T1", "Enterprise", "300-415", "MCQ",
        "A Cisco Catalyst SD-WAN branch cEdge is dual-homed to `mpls` and `biz-internet`. Why does the administrator need to watch Administrative Distance when running OSPF on the service-side LAN alongside OMP?",
        [
            "OMP has a default AD of 251, which is higher than OSPF (110) and iBGP (200), risking routing loops at dual-homed sites unless OSPF Down-Bit / BGP SoO / overlay tags are enforced.",
            "OMP has an AD of 10, so it always overrides connected interfaces.",
            "OMP routes are never installed into the IOS-XE service VPN RIB.",
            "OSPF cannot run inside SD-WAN service VPNs (VPN 1–511).",
        ],
        [0],
        "Cisco SD-WAN OMP carries an AD of **251** (higher than OSPF 110, EIGRP 90/170, and iBGP 200). At dual-homed sites, cEdges automatically tag OMP→OSPF routes with the OSPF Down-Bit / external tag and use BGP Site-of-Origin (SoO) to stop loops.",
        [
            "Correct — OMP AD 251 is intentionally high so local site routes win, requiring loop-prevention tags on mutual redistribution.",
            "Incorrect — OMP AD is 251, not 10.",
            "Incorrect — OMP routes populate the respective service VPN VRF RIB.",
            "Incorrect — OSPF/BGP/EIGRP routinely run in service VPNs 1–511.",
        ],
        "Cisco Catalyst SD-WAN Routing Configuration Guide (OMP Administrative Distance)",
        trap="COMMUNITY KEY TRAP: Many study guides misstate OMP AD as 250 or 200. On Cisco Catalyst SD-WAN (cEdge/vEdge), OMP AD is **251**!",
        provenance="PUBLIC_WEB_VERIFIED", difficulty=4, tags=["300-415", "sd-wan", "omp", "ad"],
    ),
    _q(
        "CCNP_Q_029", "T1", "Enterprise", "300-415", "MCQ",
        "In Cisco Catalyst SD-WAN, where are **Centralized Data Policies** (such as App-Aware Routing and Traffic Engineering) executed in the data plane?",
        [
            "Configured on Manager (vManage), pushed via OMP by Controller (vSmart), and enforced locally in the data plane on the WAN Edge routers.",
            "Enforced inline by the SD-WAN Controller (vSmart) as traffic transits it.",
            "Enforced by the SD-WAN Validator (vBond) at the internet edge.",
            "Executed directly inside the Manager (vManage) virtual machine.",
        ],
        [0],
        "Catalyst SD-WAN cleanly separates control and data planes: Centralized Data/AAR policies are authored on Manager, distributed over OMP by Controller (vSmart), and applied directly on the WAN Edge data plane.",
        [
            "Correct — WAN Edges execute all data-plane policies locally.",
            "Incorrect — vSmart is strictly control-plane and never touches user data packets.",
            "Incorrect — vBond is orchestration-plane only.",
            "Incorrect — vManage is management-plane only.",
        ],
        "Cisco Catalyst SD-WAN Policies Configuration Guide (300-415 ENSDWI)",
        provenance="OFFICIAL_SAMPLE", difficulty=2, tags=["300-415", "sd-wan", "aar"],
    ),
    _q(
        "CCNP_Q_030", "T1", "Enterprise", "300-415", "MULTI_SELECT",
        "Which TWO Cisco Catalyst SD-WAN VPN IDs are reserved exclusively for Transport (underlay) and Out-of-Band Management, respectively? (Choose two.)",
        [
            "VPN 0 — Transport VPN (underlay WAN interfaces)",
            "VPN 512 — Management VPN (out-of-band management)",
            "VPN 1 — Reserved for Validator orchestration only",
            "VPN 100 — Mandatory for BFD probes",
            "VPN 65535 — Global default service VPN",
        ],
        [0, 1],
        "Cisco Catalyst SD-WAN strictly reserves **VPN 0** for Transport (underlay WAN & controller reachability) and **VPN 512** for out-of-band Management. VPNs `1–511` and `513–65530` are Service VPNs for user/enterprise VRF segmentation.",
        [
            "Correct — VPN 0 carries WAN transport interfaces and DTLS/TLS control tunnels.",
            "Correct — VPN 512 carries out-of-band management (SSH/SNMP/Syslog) and is never carried over OMP.",
            "Incorrect — VPN 1 is a normal user Service VPN.",
            "Incorrect — BFD runs over VPN 0 IPsec tunnels automatically.",
            "Incorrect — Service VPNs use 1–511 and 513–65530.",
        ],
        "Cisco Catalyst SD-WAN Segmentation (VPN) Configuration Guide",
        provenance="OFFICIAL_SAMPLE", difficulty=2, tags=["300-415", "sd-wan", "vpn0", "vpn512"],
    ),
    _q(
        "CCNP_Q_031", "T1", "Enterprise", "300-420", "MCQ",
        "During an Enterprise Design (300-420 ENSLD) review for a 20,000-user campus, why is a **Routed Access** (L3 to the access switch) design preferred over a traditional L2 access-to-distribution loop?",
        [
            "It eliminates Spanning Tree blocked uplinks, enables full ECMP bandwidth on all uplinks, contains broadcast/failure domains per closet, and delivers sub-second IGP/BFD convergence.",
            "It allows stretching a single VLAN across every building without an overlay.",
            "It eliminates the need for IP routing protocols on distribution switches.",
            "It reduces the number of IP subnets needed across the campus to one.",
        ],
        [0],
        "Routed Access terminates L2 VLANs at the access closet SVI and runs L3 routing (OSPF/EIGRP/IS-IS) on all uplinks, unlocking full ECMP utilization, fast BFD convergence, and zero STP loop risk.",
        [
            "Correct — removes STP blocking, uses all uplinks via ECMP, and shrinks blast radius.",
            "Incorrect — L2 VLAN stretching across buildings requires an overlay like SD-Access VXLAN, not plain L3 routed access.",
            "Incorrect — distribution and access switches actively run L3 routing protocols.",
            "Incorrect — Routed Access uses dedicated subnets per access switch rather than one flat subnet.",
        ],
        "Cisco Enterprise Campus 3.0 Architecture Design Guide (300-420 ENSLD)",
        provenance="BLUEPRINT_SCENARIO", difficulty=2, tags=["300-420", "ensld", "routed-access"],
    ),
    _q(
        "CCNP_Q_032", "T1", "Enterprise", "300-420", "MCQ",
        "When designing an OSPF multi-area hub-and-spoke WAN (300-420 ENSLD), what is the primary scaling benefit of summarizing contiguous branch subnets at Area Border Routers (`area X range`)?",
        [
            "It suppresses Type-3 LSA churn and prevents remote areas from running full SPF recalculations whenever a single branch link flaps.",
            "It eliminates Type-1 Router LSAs inside the branch area.",
            "It automatically converts the area into an NSSA.",
            "It increases the maximum MTU of all OSPF packets.",
        ],
        [0],
        "ABR summarization hides individual subnet flaps behind an aggregate Type-3 LSA; as long as at least one component prefix remains up, Backbone and remote areas experience zero LSA flooding and zero SPF runs.",
        [
            "Correct — isolates topology instability and shrinks LSDB/RIB tables across the backbone.",
            "Incorrect — Type-1 LSAs remain unchanged within the originating area.",
            "Incorrect — summarization does not change area type.",
            "Incorrect — summarization has no impact on interface MTU.",
        ],
        "Cisco Enterprise Routing Design Guide (300-420 ENSLD) & RFC 2328",
        provenance="BLUEPRINT_SCENARIO", difficulty=2, tags=["300-420", "ensld", "ospf", "summarization"],
    ),
    _q(
        "CCNP_Q_033", "T1", "Enterprise", "300-440", "MCQ",
        "An enterprise architect implementing 300-440 ENCC connects an on-premises Catalyst 8000v SD-WAN hub to multiple AWS VPCs over a single AWS Direct Connect circuit using **AWS Transit Gateway (TGW)**. Which Direct Connect Virtual Interface (VIF) type is required?",
        [
            "Transit VIF",
            "Public VIF",
            "Private VIF",
            "Hosted VIF only",
        ],
        [0],
        "Connecting AWS Direct Connect to an AWS Transit Gateway (via Direct Connect Gateway) specifically requires a **Transit VIF**. Private VIFs connect to individual VPC Virtual Private Gateways (VGWs), and Public VIFs reach public AWS endpoints.",
        [
            "Correct — Transit VIF links Direct Connect Gateway to AWS Transit Gateway.",
            "Incorrect — Public VIF accesses AWS public service endpoints (e.g., S3 public IPs).",
            "Incorrect — Private VIF terminates on a single VPC VGW, not a TGW.",
            "Incorrect — Hosted vs Dedicated describes circuit allocation, not the VIF routing type.",
        ],
        "Cisco 300-440 ENCC Cloud Connectivity Guide & AWS Direct Connect Architecture",
        provenance="BLUEPRINT_SCENARIO", difficulty=3, tags=["300-440", "encc", "aws", "direct-connect"],
    ),
    _q(
        "CCNP_Q_034", "T1", "Enterprise", "300-440", "MCQ",
        "Users accessing an Azure-hosted SaaS ERP over an IPsec VPN tunnel (`ip mtu 1400`) from an on-premises Catalyst 8000v experience TCP sessions that complete the 3-way handshake but hang whenever large pages transfer. ICMP Type 3 Code 4 (Fragmentation Needed) is blocked by a transit firewall. Which IOS-XE command on the Tunnel interface resolves the PMTUD black hole?",
        [
            "`ip tcp adjust-mss 1360`",
            "`ip ospf mtu-ignore`",
            "`ip verify unicast source reachable-via any`",
            "`tunnel path-mtu-discovery`",
        ],
        [0],
        "Clamping TCP MSS to `1360` (`1400 MTU - 20B IPv4 - 20B TCP`) forces both endpoints during the TCP SYN/SYN-ACK handshake to limit segment payloads so packets never exceed the 1400-byte tunnel MTU, bypassing broken PMTUD.",
        [
            "Correct — `ip tcp adjust-mss 1360` prevents oversize TCP packets inside a 1400-byte IPsec tunnel.",
            "Incorrect — `ip ospf mtu-ignore` only bypasses OSPF DBD checks, not data-plane TCP black holes.",
            "Incorrect — uRPF does not alter TCP MSS.",
            "Incorrect — PMTUD still relies on ICMP Type 3 Code 4, which is blocked in the scenario.",
        ],
        "Cisco 300-440 ENCC Cloud Connectivity Troubleshooting & IOS-XE IPsec Guide",
        trap="COMMUNITY KEY TRAP: Many engineers set `ip tcp adjust-mss 1460` by reflex. On a 1400-byte IPsec tunnel, MSS MUST be `1400 - 40 = 1360` (not 1460)!",
        provenance="PUBLIC_WEB_VERIFIED", difficulty=3, tags=["300-440", "encc", "mss", "ipsec"],
    ),
    _q(
        "CCNP_Q_035", "T1", "Enterprise", "300-445", "MCQ",
        "Under Cisco 300-445 ENNA (Enterprise Network Assurance), a remote worker complains that Microsoft 365 loads slowly from home Wi-Fi while office users report normal performance. Which Cisco ThousandEyes agent type gives visibility into the remote user's local Wi-Fi signal, home router hop, ISP path, and browser page-load timing?",
        [
            "Endpoint Agent",
            "Cloud Agent",
            "Enterprise Agent hosted on a DC Catalyst 9300",
            "BGP Monitor only",
        ],
        [0],
        "ThousandEyes **Endpoint Agents** install directly on user Windows/macOS laptops to capture local Wi-Fi quality, VPN tunnel overhead, hop-by-hop ISP path visualization, and real browser session telemetry.",
        [
            "Correct — Endpoint Agents monitor from the remote user's actual device and local Wi-Fi/ISP.",
            "Incorrect — Cloud Agents run in global ISP/cloud PoPs, not the employee's home network.",
            "Incorrect — Enterprise Agents monitor from corporate branches/DCs, not residential home networks.",
            "Incorrect — BGP Monitors show global prefix routing, not local Wi-Fi or browser timings.",
        ],
        "Cisco 300-445 ENNA Official Blueprint & Cisco ThousandEyes Agent Architecture",
        provenance="OFFICIAL_SAMPLE", difficulty=2, tags=["300-445", "enna", "thousandeyes"],
    ),
    _q(
        "CCNP_Q_036", "T1", "Enterprise", "300-445", "MCQ",
        "An IOS-XE switch streams Model-Driven Telemetry (MDT) using `update-policy periodic 500`. How frequently does the switch push YANG telemetry samples to the gRPC collector?",
        [
            "Every 5 seconds",
            "Every 500 seconds",
            "Every 500 milliseconds",
            "Only on-change when a counter increments by 500",
        ],
        [0],
        "Cisco IOS-XE `telemetry ietf subscription` specifies `update-policy periodic` in **centiseconds** (1/100th of a second). Therefore `500` centiseconds = **5 seconds**.",
        [
            "Correct — `500 / 100 = 5 seconds`.",
            "Incorrect — the unit is centiseconds, not seconds.",
            "Incorrect — 500 ms would be `50` centiseconds (minimum supported periodic cadence depends on platform).",
            "Incorrect — event-driven streaming uses `update-policy on-change`, not `periodic`.",
        ],
        "Cisco IOS-XE Programmability Configuration Guide (Model-Driven Telemetry)",
        trap="COMMUNITY KEY TRAP: Examinees constantly misread `periodic 500` as 500 ms or 500 seconds. IOS-XE MDT periodic intervals are strictly in **centiseconds**!",
        provenance="PUBLIC_WEB_VERIFIED", difficulty=3, tags=["300-445", "enna", "mdt", "telemetry"],
    ),

    # ===================== T2 WIRELESS (22 Questions) =====================
    _q(
        "CCNP_Q_037", "T2", "Wireless", "350-101", "MCQ",
        "An access point radio transmits at `14 dBm` through a coax cable with `3 dB` total insertion loss into an external antenna rated at `9 dBi`. What is the resulting EIRP in dBm and milliwatts?",
        [
            "20 dBm (100 mW)",
            "26 dBm (400 mW)",
            "17 dBm (50 mW)",
            "10 dBm (10 mW)",
        ],
        [0],
        "`EIRP = Tx Power - Loss + Antenna Gain = 14 - 3 + 9 = 20 dBm`. Using the Rule of 10s (`0 dBm = 1 mW`, `+10 dB = ×10`), `20 dBm = 1 × 10 × 10 = 100 mW`.",
        [
            "Correct — `14 - 3 + 9 = 20 dBm = 100 mW`.",
            "Incorrect — adds cable loss instead of subtracting it (`14 + 3 + 9`).",
            "Incorrect — miscalculates gain minus loss.",
            "Incorrect — subtracts antenna gain instead of adding it.",
        ],
        "Cisco 350-101 WLCOR v1.0 RF Fundamentals Guide (Rule of 3s and 10s)",
        provenance="OFFICIAL_SAMPLE", difficulty=2, tags=["350-101", "wlcor", "rf", "eirp"],
    ),
    _q(
        "CCNP_Q_038", "T2", "Wireless", "350-101", "MCQ",
        "A wireless engineer deploys a new SSID exclusively on the **6 GHz band** (Wi-Fi 6E / Wi-Fi 7) on a Catalyst 9800 WLC. Clients fail to see or associate with the SSID when configured with `WPA2-PSK (AES)`. Why?",
        [
            "IEEE 802.11ax / Wi-Fi Alliance strictly prohibit WPA2 and legacy Open security on 6 GHz; WPA3 (SAE/Enterprise) or OWE with mandatory PMF (802.11w) is required.",
            "6 GHz radios only support WEP and TKIP fallback.",
            "Catalyst 9800 requires FlexConnect local switching for all 6 GHz SSIDs.",
            "6 GHz SSIDs require disabling 802.11k Neighbor Reports.",
        ],
        [0],
        "On the 6 GHz band, legacy Open, WEP, WPA, and WPA2 are forbidden. Every 6 GHz WLAN MUST enforce **WPA3** (SAE or Enterprise) or **OWE (Enhanced Open)** with **PMF (802.11w) Required**.",
        [
            "Correct — 6 GHz mandates WPA3 or OWE plus mandatory PMF (802.11w).",
            "Incorrect — WEP and TKIP are deprecated and illegal on 6 GHz.",
            "Incorrect — 6 GHz works in Local, FlexConnect, and Fabric modes.",
            "Incorrect — RNR and 802.11k actually aid 6 GHz discovery.",
        ],
        "Wi-Fi Alliance 6E/7 Specification & Cisco 350-101 WLCOR Catalyst 9800 6 GHz Guide",
        trap="COMMUNITY KEY TRAP: Configuring WPA2/WPA3 Transition Mode on a 6 GHz-only WLAN is rejected or hidden by compliant 6 GHz clients. Pure WPA3 (or OWE) with PMF Required is mandatory on 6 GHz!",
        provenance="PUBLIC_WEB_VERIFIED", difficulty=3, tags=["350-101", "wlcor", "6ghz", "wpa3"],
    ),
    _q(
        "CCNP_Q_039", "T2", "Wireless", "350-101", "MCQ",
        "Why does 6 GHz Wi-Fi 6E/7 designate **15 Preferred Scanning Channels (PSCs)** (`5, 21, 37, 53, ...`) across the 1200 MHz US 6 GHz spectrum?",
        [
            "To reduce client active-scanning discovery latency across 59 possible 20 MHz channels by concentrating primary 20 MHz beacons on every 4th (80 MHz-spaced) channel.",
            "To avoid DFS military weather radar on 6 GHz.",
            "To allow 802.11b legacy clients to connect to 6 GHz APs.",
            "To eliminate the need for AFC on outdoor Standard Power APs.",
        ],
        [0],
        "Actively probing all 59 × 20 MHz channels on 6 GHz would delay roaming and drain battery. Placing AP primary channels on the 15 PSCs (`5 + 16n`) lets clients scan 4× fewer channels (alongside Out-of-Band RNR on 2.4/5 GHz).",
        [
            "Correct — PSCs cut 6 GHz active scan time dramatically.",
            "Incorrect — DFS radar rules apply to 5 GHz UNII-2/2e, whereas 6 GHz uses AFC for Standard Power.",
            "Incorrect — 802.11b is 2.4 GHz only.",
            "Incorrect — Outdoor Standard Power (SP) 6 GHz APs still require AFC database coordination.",
        ],
        "IEEE 802.11ax-2021 & Cisco 350-101 WLCOR 6 GHz Design Guide",
        provenance="OFFICIAL_SAMPLE", difficulty=3, tags=["350-101", "wlcor", "psc", "6ghz"],
    ),
    _q(
        "CCNP_Q_040", "T2", "Wireless", "350-101", "MCQ",
        "An enterprise deploys outdoor Wi-Fi 6E/7 Catalyst 9166D1 APs in **Standard Power (SP)** mode on 6 GHz. What external regulatory mechanism is mandatory before the APs can transmit at Standard Power EIRP?",
        [
            "Automated Frequency Coordination (AFC) database query using the AP's verified geolocation.",
            "Dynamic Frequency Selection (DFS) 10-minute Channel Availability Check.",
            "Cisco CleanAir manual spectrum override.",
            "802.11h Transmit Power Control (TPC) peer voting.",
        ],
        [0],
        "In the 6 GHz band, **Standard Power (SP)** APs (outdoor or high-EIRP indoor up to 36 dBm) must obtain authorized frequencies and maximum EIRP from an FCC-approved **AFC (Automated Frequency Coordination)** system using GPS/geolocation to protect licensed 6 GHz microwave incumbents.",
        [
            "Correct — AFC protects licensed 6 GHz fixed microwave incumbents before enabling SP mode.",
            "Incorrect — DFS CAC applies to 5 GHz UNII-2/2e radar channels.",
            "Incorrect — CleanAir detects local RF interferers, not regulatory incumbent databases.",
            "Incorrect — 802.11h TPC does not authorize 6 GHz SP transmission.",
        ],
        "FCC 6 GHz AFC Rules & Cisco 350-101 WLCOR v1.0 Wireless Core Guide",
        provenance="OFFICIAL_SAMPLE", difficulty=3, tags=["350-101", "wlcor", "afc", "6ghz"],
    ),
    _q(
        "CCNP_Q_041", "T2", "Wireless", "350-101", "MULTI_SELECT",
        "Which TWO headline physical/MAC-layer features are newly introduced by **Wi-Fi 7 (IEEE 802.11be)** beyond Wi-Fi 6E (802.11ax)? (Choose two.)",
        [
            "320 MHz channel bandwidth and 4096-QAM (4K-QAM) modulation",
            "Multi-Link Operation (MLO) enabling simultaneous multi-band aggregation/failover",
            "OFDMA Resource Units (RUs) and BSS Coloring",
            "Introduction of 6 GHz spectrum and Target Wake Time (TWT)",
            "Downlink MU-MIMO on 5 GHz",
        ],
        [0, 1],
        "Wi-Fi 7 (IEEE 802.11be / EHT) introduces **320 MHz channels** (on 6 GHz), **4096-QAM**, **Multi-Link Operation (MLO)**, and **Multi-RU Preamble Puncturing**. OFDMA, BSS Coloring, TWT, and 6 GHz arrived in Wi-Fi 6/6E (802.11ax).",
        [
            "Correct — 320 MHz channels and 4096-QAM are signature IEEE 802.11be enhancements.",
            "Correct — MLO allows clients to transmit/receive simultaneously across 5 GHz and 6 GHz links.",
            "Incorrect — OFDMA and BSS Coloring were introduced in Wi-Fi 6 (802.11ax).",
            "Incorrect — 6 GHz (6E) and TWT were introduced in 802.11ax.",
            "Incorrect — Downlink MU-MIMO arrived in Wi-Fi 5 (802.11ac Wave 2).",
        ],
        "IEEE 802.11be (Wi-Fi 7) & Cisco 350-101 WLCOR v1.0 Standards Blueprint",
        provenance="OFFICIAL_SAMPLE", difficulty=2, tags=["350-101", "wifi7", "802.11be", "mlo"],
    ),
    _q(
        "CCNP_Q_042", "T2", "Wireless", "350-101", "MCQ",
        "Which statement accurately describes CAPWAP transport ports and default DTLS encryption between a Catalyst 9166 AP and a Catalyst 9800 WLC?",
        [
            "CAPWAP Control uses UDP 5246 (DTLS-encrypted by default); CAPWAP Data uses UDP 5247 (unencrypted by default unless Data DTLS is enabled).",
            "Both CAPWAP Control (UDP 5246) and CAPWAP Data (UDP 5247) are DTLS-encrypted by default.",
            "CAPWAP Control uses TCP 5246 and CAPWAP Data uses UDP 5247.",
            "CAPWAP Control uses UDP 5247 (unencrypted) and CAPWAP Data uses UDP 5246 (encrypted).",
        ],
        [0],
        "Per RFC 5415 and Cisco Catalyst 9800 defaults, CAPWAP Control rides **UDP 5246** with mandatory DTLS encryption, whereas CAPWAP Data rides **UDP 5247** in cleartext by default (user frames are already encrypted over the air via WPA2/WPA3).",
        [
            "Correct — Control = UDP 5246 (DTLS on), Data = UDP 5247 (cleartext default).",
            "Incorrect — Data DTLS is OFF by default to avoid controller throughput overhead.",
            "Incorrect — both CAPWAP channels run over UDP, never TCP.",
            "Incorrect — reverses port numbers and encryption state.",
        ],
        "RFC 5415 (CAPWAP) & Cisco Catalyst 9800 IOS-XE Configuration Guide",
        trap="COMMUNITY KEY TRAP: Many unofficial study banks falsely assert 'both CAPWAP tunnels are DTLS encrypted by default'. Only Control (UDP 5246) is encrypted by default; Data (UDP 5247) is cleartext unless explicitly enabled!",
        provenance="PUBLIC_WEB_VERIFIED", difficulty=3, tags=["350-101", "capwap", "dtls"],
    ),
    _q(
        "CCNP_Q_043", "T2", "Wireless", "350-101", "MCQ",
        "On a Cisco Catalyst 9800 WLC, an engineer creates a Flex Profile and attaches it to Site Tag `BRANCH-TAG`, yet newly joined branch APs remain in **Local Mode** instead of FlexConnect Mode. What configuration step was missed?",
        [
            "Configuring `no local-site` inside `wireless tag site BRANCH-TAG`.",
            "Rebooting the Catalyst 9800 WLC chassis.",
            "Disabling CAPWAP UDP 5246 on the AP Join Profile.",
            "Moving the Flex Profile into the Policy Tag.",
        ],
        [0],
        "On Catalyst 9800 IOS-XE, a Site Tag defaults to `local-site` (Local Mode). You MUST explicitly configure `no local-site` inside the Site Tag to switch assigned APs into FlexConnect mode.",
        [
            "Correct — `no local-site` inside the Site Tag activates FlexConnect mode.",
            "Incorrect — WLC reboot is not needed; APs rejoin automatically on Site Tag change.",
            "Incorrect — CAPWAP UDP 5246 is still required for FlexConnect control plane.",
            "Incorrect — Flex Profiles belong exclusively in Site Tags, never Policy Tags.",
        ],
        "Cisco Catalyst 9800 FlexConnect Deployment Guide (350-101 WLCOR / 300-120 WLSI)",
        trap="COMMUNITY KEY TRAP: Coming from AireOS where AP mode was toggled directly on the AP, candidates forget that Catalyst 9800 requires `no local-site` inside the Site Tag!",
        provenance="PUBLIC_WEB_VERIFIED", difficulty=3, tags=["350-101", "c9800", "flexconnect"],
    ),
    _q(
        "CCNP_Q_044", "T2", "Wireless", "350-101", "DRAG_DROP",
        "Match each Catalyst 9800 IOS-XE Tag to the exact profiles it binds together.",
        [
            "Policy Tag → WLAN + Policy Profile | Site Tag → AP Join + Flex Profile | RF Tag → 2.4/5/6 GHz RF Profiles",
            "Policy Tag → AP Join + RF Profile | Site Tag → WLAN + Policy Profile | RF Tag → Flex + QoS Profile",
            "Policy Tag → VLAN + Flex Profile | Site Tag → RF + WLAN Profile | RF Tag → AP Join Profile",
            "Policy Tag → ACL + AAA only | Site Tag → 6 GHz RF only | RF Tag → CAPWAP timers",
        ],
        [0],
        "Catalyst 9800's Three-Tag architecture strictly separates: **Policy Tag** (WLAN Profile ↔ Policy Profile), **Site Tag** (AP Join Profile + optional Flex Profile), and **RF Tag** (2.4/5/6 GHz RF Profiles).",
        [
            "Correct — exact Catalyst 9800 Policy/Site/RF Tag mapping.",
            "Incorrect — scrambles Policy, Site, and RF tag responsibilities.",
            "Incorrect — WLAN profiles never bind inside Site Tags.",
            "Incorrect — CAPWAP timers belong in AP Join Profile (Site Tag), not RF Tag.",
        ],
        "Cisco Catalyst 9800 Configuration Model Best Practices (350-101 WLCOR)",
        provenance="OFFICIAL_SAMPLE", difficulty=2, tags=["350-101", "c9800", "tags", "drag-drop"],
    ),
    _q(
        "CCNP_Q_045", "T2", "Wireless", "350-101", "MCQ",
        "A client roams between two Catalyst 9800 WLCs in the same Mobility Group whose SSIDs map to **different client VLANs/subnets** (Layer 3 Inter-Controller Roaming). What happens to the client's IP address and data traffic?",
        [
            "The client retains its original IP address; the new (Foreign) WLC tunnels the client's traffic back to the original (Anchor) WLC over CAPWAP/EoIP.",
            "The client immediately runs DHCP Discover to acquire a new IP address and drops all TCP sessions.",
            "Both WLCs run VRRP to share the client's IP subnet seamlessly.",
            "The Foreign WLC performs NAT on the client's IP address.",
        ],
        [0],
        "During Layer 3 Inter-Controller roaming, the original WLC becomes the **Anchor** and the new WLC becomes the **Foreign** controller. The client keeps its original IP so TCP/voice sessions survive while traffic tunnels Foreign → Anchor.",
        [
            "Correct — Anchor/Foreign tunneling preserves the client's IP across L3 boundaries.",
            "Incorrect — avoiding IP renewal and session drops is the entire purpose of L3 roaming.",
            "Incorrect — VRRP does not stretch client subnets across WLCs.",
            "Incorrect — Foreign WLCs tunnel, rather than NAT, client traffic.",
        ],
        "Cisco Catalyst 9800 Mobility Configuration Guide (350-101 WLCOR)",
        provenance="OFFICIAL_SAMPLE", difficulty=3, tags=["350-101", "roaming", "mobility"],
    ),
    _q(
        "CCNP_Q_046", "T2", "Wireless", "350-101", "MCQ",
        "Which IEEE 802.11 amendment enables a Catalyst 9800 WLC to proactively suggest a less-congested target AP to a sticky client using **BSS Transition Management (BTM)** frames?",
        [
            "IEEE 802.11v",
            "IEEE 802.11r",
            "IEEE 802.11k",
            "IEEE 802.11w",
        ],
        [0],
        "**IEEE 802.11v** (Wireless Network Management) provides BSS Transition Management (BTM) frames for AP-assisted roaming/load balancing. `802.11k` supplies Neighbor Reports, `802.11r` speeds key handoff (FT), and `802.11w` protects management frames (PMF).",
        [
            "Correct — 802.11v implements BSS Transition Management.",
            "Incorrect — 802.11r is Fast BSS Transition (key hierarchy).",
            "Incorrect — 802.11k is Radio Resource Measurement (Neighbor Reports).",
            "Incorrect — 802.11w is Protected Management Frames (PMF).",
        ],
        "IEEE 802.11v & Cisco Catalyst 9800 Fast Roaming Deployment Guide",
        trap="COMMUNITY KEY TRAP: Study guides routinely swap `802.11k` (Neighbor Reports) and `802.11v` (BSS Transition Management steering). Think: `k` = Know neighbors, `v` = Vector steer!",
        provenance="OFFICIAL_SAMPLE", difficulty=2, tags=["350-101", "802.11v", "roaming"],
    ),
    _q(
        "CCNP_Q_047", "T2", "Wireless", "350-101", "MCQ",
        "On 5 GHz UNII-2e channels `120, 124, 128` (TDWR Weather Radar channels in ETSI/FCC), how long must an AP wait during a **Channel Availability Check (CAC)** when switching onto those channels without Zero Wait DFS?",
        [
            "10 minutes (600 seconds), compared to 60 seconds on standard DFS channels.",
            "10 seconds across all 5 GHz channels.",
            "Zero seconds because DFS only applies to 2.4 GHz.",
            "30 minutes (Non-Occupancy Period).",
        ],
        [0],
        "Standard 5 GHz DFS channels require a 60-second CAC before transmitting, whereas Weather Radar channels (120–128) require a **10-minute (600s) CAC** (unless Zero Wait DFS pre-scans using an auxiliary radio). 30 minutes is the **Non-Occupancy Period** after radar is detected.",
        [
            "Correct — Weather Radar channels require a 10-minute CAC; standard DFS is 60s.",
            "Incorrect — 10 seconds is far below regulatory DFS CAC requirements.",
            "Incorrect — DFS applies strictly to 5 GHz UNII-2/2e, never 2.4 GHz.",
            "Incorrect — 30 minutes is the Non-Occupancy Period after a radar hit, not the CAC.",
        ],
        "ETSI EN 301 893 / FCC UNII-2e & Cisco 350-101 WLCOR RF Operations Guide",
        trap="COMMUNITY KEY TRAP: Candidates frequently confuse the 30-minute Non-Occupancy Period (NOP) with the 10-minute Weather Radar CAC (and 60s normal DFS CAC).",
        provenance="PUBLIC_WEB_VERIFIED", difficulty=4, tags=["350-101", "dfs", "cac", "5ghz"],
    ),
    _q(
        "CCNP_Q_048", "T2", "Wireless", "350-101", "MCQ",
        "In the WLCOR v1.0 Automation & AI domain (10%), what key advantage does **Catalyst Center AI-Enhanced RRM** offer over legacy static RRM on a Catalyst 9800 WLC?",
        [
            "It leverages historical busy-hour cloud ML analytics to schedule non-disruptive RF changes, tune channel widths dynamically, and validate performance gains against baseline KPIs.",
            "It replaces CAPWAP with SNMPv2c write communities.",
            "It disables DCA and locks every AP to Channel 36 permanently.",
            "It requires deploying a separate AireOS controller per floor.",
        ],
        [0],
        "AI-Enhanced RRM streams telemetry from Catalyst 9800 WLCs to Catalyst Center AI Analytics, learning busy-hour patterns to optimize channel width, Tx power, and DCA sensitivity without mid-day voice disruption.",
        [
            "Correct — AI-Enhanced RRM uses ML busy-hour analytics and continuous KPI validation.",
            "Incorrect — AI-Enhanced RRM uses streaming telemetry and YANG/NETCONF, not SNMPv2c.",
            "Incorrect — locking all APs to Channel 36 creates severe co-channel interference.",
            "Incorrect — AI-Enhanced RRM runs on Catalyst 9800 IOS-XE + Catalyst Center, not legacy AireOS.",
        ],
        "Cisco Catalyst Center AI-Enhanced RRM Deployment Guide (350-101 WLCOR v1.0)",
        provenance="OFFICIAL_SAMPLE", difficulty=2, tags=["350-101", "ai-rrm", "automation"],
    ),
    _q(
        "CCNP_Q_049", "T2", "Wireless", "350-101", "MCQ",
        "An enterprise voice-over-Wi-Fi deployment exhibits choppy audio when users walk between APs. Site survey logs show `-76 dBm` RSSI and `14 dB` SNR at cell edges. What are Cisco's recommended minimum RF targets for Voice over WLAN?",
        [
            "RSSI `>= -67 dBm`, SNR `>= 25 dB`, and `15–20%` cell overlap",
            "RSSI `>= -82 dBm`, SNR `>= 10 dB`, and `0%` cell overlap",
            "RSSI `>= -50 dBm`, SNR `>= 45 dB`, and `50%` cell overlap",
            "RSSI `>= -75 dBm`, SNR `>= 15 dB`, and `5%` cell overlap",
        ],
        [0],
        "Cisco's Wireless LAN Design Guide for Voice mandates at least **`-67 dBm` RSSI**, **`25 dB` SNR**, and **`15–20%` cell overlap** at `-67 dBm` to guarantee clean roaming and <1% packet loss.",
        [
            "Correct — Cisco Voice over WLAN baseline is `-67 dBm`, `25 dB` SNR, `15–20%` overlap.",
            "Incorrect — `-82 dBm` / `10 dB` SNR causes severe retransmissions and dropped calls.",
            "Incorrect — `50%` overlap creates excessive co-channel contention (CCI).",
            "Incorrect — `-75 dBm` / `15 dB` SNR is below voice thresholds.",
        ],
        "Cisco Enterprise Wireless Design Guide (350-101 WLCOR / 300-110 WLSD)",
        provenance="OFFICIAL_SAMPLE", difficulty=2, tags=["350-101", "300-110", "voice-wifi", "snr"],
    ),
    _q(
        "CCNP_Q_050", "T2", "Wireless", "350-101", "MCQ",
        "In IEEE 802.11ax/be (Wi-Fi 6/6E/7), how does **OFDMA** differ fundamentally from legacy OFDM?",
        [
            "OFDMA subdivides a single Wi-Fi channel into smaller Resource Units (RUs) so an AP can serve multiple clients simultaneously in the same transmission opportunity.",
            "OFDMA doubles transmit power above FCC limits on 2.4 GHz.",
            "OFDMA eliminates the need for CSMA/CA entirely on legacy 802.11a clients.",
            "OFDMA only works for downlink broadcast beacons.",
        ],
        [0],
        "Unlike OFDM (which gives the entire channel to 1 client per TXOP), OFDMA partitions subcarriers into **Resource Units (RUs)** (as small as 26 tones / ~2 MHz) so multiple low-bandwidth clients transmit/receive concurrently in both UL and DL.",
        [
            "Correct — OFDMA slices channels into RUs for simultaneous multi-user UL/DL efficiency.",
            "Incorrect — OFDMA does not violate regulatory EIRP caps.",
            "Incorrect — legacy 802.11a/n/ac clients still contend via CSMA/CA.",
            "Incorrect — OFDMA operates on both uplink (Trigger-Frame scheduled) and downlink data.",
        ],
        "IEEE 802.11ax-2021 & Cisco 350-101 WLCOR v1.0 Guide",
        provenance="OFFICIAL_SAMPLE", difficulty=2, tags=["350-101", "ofdma", "wifi6e"],
    ),
    _q(
        "CCNP_Q_051", "T2", "Wireless", "350-101", "MCQ",
        "During 802.11ax/be operation in a dense office, **BSS Coloring** tags frames with a 6-bit color identifier (1–63). What problem does BSS Coloring mitigate?",
        [
            "Co-Channel Interference (CCI / OBSS contention) by letting stations ignore weak Overlapping BSS frames of a different color above a spatial-reuse threshold.",
            "Adjacent Channel Interference caused by overlapping 2.4 GHz channels 2 and 3.",
            "RADIUS timeout delays during EAP-TLS handshakes.",
            "Multicast-to-Unicast conversion overhead on Catalyst 9800.",
        ],
        [0],
        "BSS Coloring (Spatial Reuse) lets Wi-Fi 6/6E/7 radios distinguish intra-BSS frames from distant OBSS frames on the same channel, transmitting concurrently when the foreign BSS signal is below the OBSS-PD threshold.",
        [
            "Correct — mitigates OBSS/Co-Channel contention via Spatial Reuse.",
            "Incorrect — Adjacent Channel Interference causes unintelligible RF noise that cannot be decoded for BSS color.",
            "Incorrect — BSS Coloring is PHY/MAC layer, unrelated to RADIUS.",
            "Incorrect — unrelated to multicast conversion.",
        ],
        "IEEE 802.11ax Spatial Reuse & Cisco 350-101 WLCOR Guide",
        provenance="BLUEPRINT_SCENARIO", difficulty=3, tags=["350-101", "bss-coloring", "cci"],
    ),
    _q(
        "CCNP_Q_052", "T2", "Wireless", "350-101", "MCQ",
        "What does **Wi-Fi 7 (802.11be) Multi-RU Preamble Puncturing** allow an AP to do when a narrowband interferer occupies a 20 MHz slice inside a 160 MHz or 320 MHz channel?",
        [
            "Notch out (puncture) only the interfered 20 MHz sub-channel while continuing to transmit across all remaining clean sub-channels.",
            "Drop the entire channel down to 20 MHz immediately.",
            "Switch automatically to 2.4 GHz channel 1.",
            "Increase Tx power by +10 dB on the interfered sub-channel.",
        ],
        [0],
        "Preamble Puncturing notches out the specific 20/40 MHz sub-channel suffering radar or narrowband interference so the AP keeps utilizing the rest of the wide 80/160/320 MHz channel instead of collapsing to 20 MHz.",
        [
            "Correct — preserves wideband throughput by puncturing around narrowband interference.",
            "Incorrect — collapsing to 20 MHz was the limitation of legacy Wi-Fi 5/6 without puncturing.",
            "Incorrect — does not force fallback to 2.4 GHz.",
            "Incorrect — boosting power on an interfered channel violates masks and worsens interference.",
        ],
        "IEEE 802.11be & Cisco 350-101 WLCOR v1.0 Guide",
        provenance="BLUEPRINT_SCENARIO", difficulty=3, tags=["350-101", "wifi7", "puncturing"],
    ),
    _q(
        "CCNP_Q_053", "T2", "Wireless", "300-110", "MCQ",
        "While designing an outdoor 5 GHz point-to-point wireless bridge (`300-110 WLSD`) spanning 4 km, what minimum percentage of the **first Fresnel zone** must remain free of trees and buildings to avoid severe multipath phase cancellation?",
        [
            "60% of the first Fresnel zone",
            "20% of the first Fresnel zone",
            "100% of the third Fresnel zone",
            "Visual Line of Sight (0% Fresnel clearance) is sufficient",
        ],
        [0],
        "RF engineering standards require at least **60% clearance of the first Fresnel zone** (plus Earth bulge allowance on long links) to prevent destructive phase cancellation and diffraction loss.",
        [
            "Correct — >=60% 1st Fresnel zone clearance is the RF standard.",
            "Incorrect — 20% clearance leaves 80% obstructed, causing severe signal degradation.",
            "Incorrect — 100% of the 3rd zone is unnecessary and excessive.",
            "Incorrect — optical visual LoS alone is insufficient for RF propagation.",
        ],
        "Cisco 300-110 WLSD Wireless Design Guide (Outdoor Mesh & PtP Bridges)",
        provenance="OFFICIAL_SAMPLE", difficulty=2, tags=["300-110", "wlsd", "fresnel", "rf"],
    ),
    _q(
        "CCNP_Q_054", "T2", "Wireless", "300-110", "MCQ",
        "In a high-density stadium or lecture hall (`300-110 WLSD`), why should an engineer configure **20 MHz channels** on 5 GHz and disable legacy 6/9 Mbps data rates rather than enabling 80 MHz channels?",
        [
            "20 MHz channels maximize channel reuse (up to 25 non-overlapping channels) to minimize Co-Channel Interference, while raising the lowest mandatory rate shrinks cell size and cuts management-frame airtime.",
            "80 MHz channels are unsupported on Catalyst 9166 APs.",
            "Disabling 6/9 Mbps doubles the maximum EIRP permitted by the FCC.",
            "20 MHz channels automatically enable 4096-QAM.",
        ],
        [0],
        "High-density capacity is constrained by **channel reuse and airtime**, not single-client peak PHY rate. Using 20 MHz channels maximizes non-overlapping channel count, and setting 12/24 Mbps mandatory shrinks cells and speeds up beacons.",
        [
            "Correct — maximizes spatial channel reuse and reduces beacon/management airtime.",
            "Incorrect — Catalyst 9166 supports up to 160 MHz on 5/6 GHz.",
            "Incorrect — data rates do not change FCC EIRP limits.",
            "Incorrect — 4096-QAM is a Wi-Fi 7 modulation dependent on high SNR, not 20 MHz width.",
        ],
        "Cisco High-Density Wi-Fi Design Guide (300-110 WLSD)",
        provenance="OFFICIAL_SAMPLE", difficulty=3, tags=["300-110", "wlsd", "high-density"],
    ),
    _q(
        "CCNP_Q_055", "T2", "Wireless", "300-110", "MCQ",
        "When designing a **Passive vs Active vs Predictive** site survey (`300-110 WLSD`), which survey type is best for validating live roaming latency, throughput, and packet loss on an ALREADY deployed production WLAN?",
        [
            "Active Survey (Post-Deployment Validation)",
            "Predictive Survey only",
            "Passive Survey only",
            "AP-on-a-Stick (APoS) Pre-Deployment Survey",
        ],
        [0],
        "An **Active Survey** associates the survey adapter to the live SSID to test actual throughput, packet loss, DHCP/RADIUS auth, and roaming transitions. Passive surveys listen to beacons/RSSI/SNR without associating.",
        [
            "Correct — Active surveys measure real client association, throughput, and roaming.",
            "Incorrect — Predictive modeling estimates coverage before APs exist.",
            "Incorrect — Passive surveys capture RF beacons/SNR but cannot test roaming or DHCP/throughput.",
            "Incorrect — APoS validates wall attenuation pre-deployment with a single portable AP.",
        ],
        "Cisco 300-110 WLSD Site Survey Methodology Guide",
        provenance="BLUEPRINT_SCENARIO", difficulty=2, tags=["300-110", "wlsd", "survey"],
    ),
    _q(
        "CCNP_Q_056", "T2", "Wireless", "300-120", "MCQ",
        "An engineer implements **Catalyst 9800 High Availability SSO** (`300-120 WLSI`) between two 9800-40 WLCs. Which state is synchronized across the Redundancy Port (RP) to achieve sub-second failover without dropping active client sessions?",
        [
            "AP CAPWAP state AND authenticated client sessions (in RUN state) are synced to the Hot Standby WLC.",
            "Only the startup configuration file is synced; all APs must reboot and rebuild CAPWAP tunnels.",
            "Only 6 GHz RF profiles are synced; 5 GHz clients must re-authenticate.",
            "Active-Active load sharing runs across both WLCs simultaneously.",
        ],
        [0],
        "Catalyst 9800 HA SSO runs Active/Hot-Standby and syncs configuration, AP CAPWAP sessions, and authenticated (`RUN` state) client sessions over the Redundancy Port so failover preserves active voice/data sessions.",
        [
            "Correct — HA SSO maintains both AP CAPWAP and client RUN state on the Standby WLC.",
            "Incorrect — AP reboot/rejoin describes N+1 redundancy, not HA SSO.",
            "Incorrect — HA SSO synchronizes all bands identically.",
            "Incorrect — HA SSO is Active/Standby (not Active/Active).",
        ],
        "Cisco Catalyst 9800 High Availability SSO Deployment Guide (300-120 WLSI)",
        provenance="OFFICIAL_SAMPLE", difficulty=3, tags=["300-120", "wlsi", "ha-sso"],
    ),
    _q(
        "CCNP_Q_057", "T2", "Wireless", "300-120", "LABLET",
        "On a Catalyst 9800 WLC (`300-120 WLSI`), a corporate laptop fails 802.1X authentication on `CORP-WIFI`. Which IOS-XE diagnostic command captures per-client MAC debug traces across WLC processes without overwhelming the CPU?",
        [
            "`debug wireless mac <client-mac> monitor` (or `show logging profile wireless filter mac <mac> to-file`)",
            "`debug all`",
            "`show ip cef summary`",
            "`debug capwap detail` globally without filters",
        ],
        [0],
        "Catalyst 9800 uses **Radioactive Tracing** (`debug wireless mac <mac>` / Always-On Tracing `show logging profile wireless filter mac ...`) to isolate a single client's full association, EAP, RADIUS, and DHCP lifecycle safely.",
        [
            "Correct — Radioactive Tracing filters per-MAC traces cleanly with minimal CPU impact.",
            "Incorrect — `debug all` can crash a production WLC.",
            "Incorrect — CEF summary does not debug 802.1X client onboarding.",
            "Incorrect — unfiltered global CAPWAP debug floods the console.",
        ],
        "Cisco Catalyst 9800 Troubleshooting Guide — Radioactive Tracing (300-120 WLSI)",
        provenance="OFFICIAL_SAMPLE", difficulty=3, tags=["300-120", "wlsi", "radioactive-trace", "lablet"],
    ),
    _q(
        "CCNP_Q_058", "T2", "Wireless", "300-120", "MCQ",
        "In a FlexConnect branch (`300-120 WLSI`), the WAN link to the HQ Catalyst 9800 WLC goes down. How can existing and newly arriving 802.1X/PSK clients continue connecting seamlessly during the WAN outage?",
        [
            "Configure **FlexConnect Local Authentication** (with local RADIUS / EAP or PSK) and **Local Switching** so APs enter Standalone Mode and keep authenticating clients locally.",
            "Enable Central Switching and Central Authentication on the Policy Profile.",
            "Disable CAPWAP heartbeat timers permanently.",
            "Configure Anchor/Foreign tunneling to the HQ WLC.",
        ],
        [0],
        "FlexConnect **Local Switching** + **Local Auth** allows branch APs in Standalone Mode (WAN down) to switch local VLAN traffic and authenticate clients via a local RADIUS server or AP-cached credentials without the central WLC.",
        [
            "Correct — Local Switching + Local Auth delivers full WAN-outage survivability.",
            "Incorrect — Central Switching/Auth stops working completely when the WAN link fails.",
            "Incorrect — disabling heartbeats does not restore local authentication.",
            "Incorrect — Anchor/Foreign tunneling requires WAN connectivity to the HQ WLC.",
        ],
        "Cisco Catalyst 9800 FlexConnect Standalone Mode Guide (300-120 WLSI)",
        provenance="BLUEPRINT_SCENARIO", difficulty=3, tags=["300-120", "wlsi", "flexconnect"],
    ),

    # ===================== T3 AUTOMATION (20 Questions) =====================
    _q(
        "CCNP_Q_059", "T3", "Automation", "350-901", "MCQ",
        "Effective **February 3, 2026**, how did Cisco restructure the DevNet Professional certification into the active CCNP portfolio?",
        [
            "DevNet Professional was rebranded to **CCNP Automation**, anchored by `350-901 AUTOCOR v2.0` (introducing 20% AI in Automation) with active concentrations `300-435 ENAUTO` and `300-635 DCNAUTO`.",
            "DevNet Professional was retired permanently with no replacement core exam.",
            "`350-901 DEVCOR v1.1` and `300-910 DEVOPS` remain unchanged through 2028.",
            "CCNP Automation merged into `350-401 ENCOR v1.2` as a single exam.",
        ],
        [0],
        "On February 3, 2026, Cisco transitioned DevNet Professional to **CCNP Automation** with `350-901 AUTOCOR v2.0` (20% AI in Automation) and active concentrations `300-435 ENAUTO` and `300-635 DCNAUTO`, retiring legacy Feb 2, 2026 DevNet concentrations (`DEVOPS`, `DEVIOT`, `DEVWBX`, `CLAUTO`, `SPAUTO`, `SAUTO`).",
        [
            "Correct — accurately reflects the Feb 3, 2026 CCNP Automation launch.",
            "Incorrect — it was modernized and rebranded, not eliminated.",
            "Incorrect — `DEVCOR v1.1` and `300-910 DEVOPS` retired Feb 2, 2026.",
            "Incorrect — Automation is a standalone active CCNP track (Track 3).",
        ],
        "Cisco CCNP Automation (`350-901 AUTOCOR v2.0`) Official Blueprint (Feb 3, 2026)",
        trap="COMMUNITY KEY TRAP: Outdated study guides still list `300-910 DEVOPS`, `300-915 DEVIOT`, and `300-735 SAUTO` as active exams. All were retired Feb 2, 2026!",
        provenance="OFFICIAL_SAMPLE", difficulty=2, tags=["350-901", "autocor", "delta-2026"],
    ),
    _q(
        "CCNP_Q_060", "T3", "Automation", "350-901", "MCQ",
        "Which statement accurately compares data encodings and transports for **NETCONF (RFC 6241)** and **RESTCONF (RFC 8040)**?",
        [
            "NETCONF uses XML over SSH (TCP 830); RESTCONF supports BOTH JSON and XML over HTTPS (TCP 443).",
            "NETCONF uses JSON over TCP 830; RESTCONF uses XML-only over TCP 443.",
            "NETCONF uses XML over TCP 830; RESTCONF uses JSON-ONLY over TCP 443.",
            "Both NETCONF and RESTCONF run over HTTP/2 gRPC with Protobuf.",
        ],
        [0],
        "Per RFC 6241, NETCONF uses **XML over SSH (TCP 830)**. Per RFC 8040 Section 5.2, RESTCONF runs over **HTTPS (TCP 443)** and supports **BOTH** `application/yang-data+json` AND `application/yang-data+xml`.",
        [
            "Correct — NETCONF = XML/SSH-830; RESTCONF = JSON+XML/HTTPS-443.",
            "Incorrect — NETCONF never uses JSON.",
            "Incorrect — RESTCONF supports both JSON and XML per RFC 8040.",
            "Incorrect — HTTP/2 + Protobuf describes gNMI, not NETCONF/RESTCONF.",
        ],
        "RFC 6241 (NETCONF) & RFC 8040 (RESTCONF) Section 5.2",
        trap="COMMUNITY KEY TRAP: One of the most widespread errors in unofficial Cisco dumps is claiming 'RESTCONF supports JSON only'. RFC 8040 explicitly supports BOTH JSON and XML!",
        provenance="PUBLIC_WEB_VERIFIED", difficulty=3, tags=["350-901", "restconf", "netconf", "rfc8040"],
    ),
    _q(
        "CCNP_Q_061", "T3", "Automation", "350-901", "MCQ",
        "A Python script sends a RESTCONF `PATCH` to an IOS-XE router with header `Content-Type: application/json`, and the router returns **HTTP 415 Unsupported Media Type**. How do you fix the request?",
        [
            "Change `Content-Type` (and `Accept`) to `application/yang-data+json`.",
            "Switch HTTP method from `PATCH` to `GET`.",
            "Change the port from TCP 443 to TCP 830.",
            "Add `verify=False` to disable TLS certificate checking.",
        ],
        [0],
        "RFC 8040 mandates YANG-specific MIME types: `application/yang-data+json` or `application/yang-data+xml`. Generic `application/json` triggers HTTP 415 on IOS-XE RESTCONF.",
        [
            "Correct — IOS-XE RESTCONF requires `application/yang-data+json` (or `+xml`).",
            "Incorrect — `GET` reads data rather than patching it.",
            "Incorrect — TCP 830 is NETCONF over SSH, not RESTCONF.",
            "Incorrect — TLS verification errors happen before HTTP 415 is ever returned.",
        ],
        "RFC 8040 Section 3.6 & Cisco IOS-XE Programmability Guide (RESTCONF)",
        trap="COMMUNITY KEY TRAP: Standard REST tutorials use `application/json`, which immediately fails with HTTP 415 on IOS-XE RESTCONF!",
        provenance="PUBLIC_WEB_VERIFIED", difficulty=3, tags=["350-901", "restconf", "http415"],
    ),
    _q(
        "CCNP_Q_062", "T3", "Automation", "350-901", "MCQ",
        "An engineer sends an HTTP **PUT** vs HTTP **PATCH** to `/restconf/data/ietf-interfaces:interfaces/interface=GigabitEthernet2` containing only `{\"name\": \"GigabitEthernet2\", \"description\": \"UPLINK\"}`. What happens if `PUT` is used by mistake?",
        [
            "`PUT` completely replaces the entire `GigabitEthernet2` resource, erasing existing child leaves such as its IPv4 address if omitted from the payload.",
            "`PUT` merges the description and preserves the IPv4 address identically to `PATCH`.",
            "`PUT` fails with HTTP 405 Method Not Allowed on IOS-XE.",
            "`PUT` automatically locks the `candidate` datastore until committed.",
        ],
        [0],
        "In RESTCONF (RFC 8040), `PUT` is a full-resource create/replace operation—any omitted writable child nodes are deleted! Use `PATCH` for partial non-destructive merges.",
        [
            "Correct — `PUT` replaces the target resource wholesale; `PATCH` merges only provided leaves.",
            "Incorrect — only `PATCH` performs a partial merge.",
            "Incorrect — `PUT` is fully supported in RESTCONF.",
            "Incorrect — RESTCONF is stateless and has no `<lock>` candidate datastore semantics.",
        ],
        "RFC 8040 Section 4.5 & 4.6 (PUT vs PATCH)",
        trap="COMMUNITY KEY TRAP: Sending `PUT` with a minimal JSON snippet to change an interface description is a notorious real-world outage cause because it wipes the interface's IP address!",
        provenance="PUBLIC_WEB_VERIFIED", difficulty=3, tags=["350-901", "restconf", "put-vs-patch"],
    ),
    _q(
        "CCNP_Q_063", "T3", "Automation", "350-901", "MCQ",
        "In the new **20% AI in Automation** domain of `350-901 AUTOCOR v2.0`, an operations team builds an LLM-powered NetOps assistant that generates Ansible playbooks from natural-language tickets. Which deployment architecture aligns with Cisco's production AI governance best practices?",
        [
            "Ground the LLM via RAG on approved YANG/golden-config docs, commit generated playbooks to a Git PR, run automated `ansible-playbook --check` + pyATS/Batfish pre-flight validation, require human-in-the-loop (HITL) approval, and execute canary rollout with automated rollback.",
            "Grant the LLM agent root SSH credentials to push generated CLI directly onto core BGP routers in real time.",
            "Disable Git version control so the AI can self-modify production switch configs faster.",
            "Train a custom LLM on unredacted customer PII and plaintext TACACS+ secrets.",
        ],
        [0],
        "AUTOCOR v2.0 emphasizes safe Agentic/LLM NetOps: RAG grounding against authoritative specs, GitOps PR workflows, deterministic pre-flight validation (`--check`, Batfish, pyATS), least-privilege RBAC, HITL sign-off, and automated post-change rollback.",
        [
            "Correct — combines RAG grounding, GitOps, deterministic testing, HITL, and rollback.",
            "Incorrect — unvalidated direct LLM writes to core routers risk catastrophic outages.",
            "Incorrect — removing version control eliminates auditability and rollback.",
            "Incorrect — exposing plaintext secrets/PII violates security compliance.",
        ],
        "Cisco 350-901 AUTOCOR v2.0 Blueprint — AI in Network Automation (20% Domain)",
        provenance="OFFICIAL_SAMPLE", difficulty=3, tags=["350-901", "autocor", "ai-automation", "delta-2026"],
    ),
    _q(
        "CCNP_Q_064", "T3", "Automation", "350-901", "MCQ",
        "An Ansible playbook manages switch VLANs using `cisco.ios.ios_vlans` with `state: overridden` and lists only VLANs 10 and 20. The target switch currently has VLANs 10, 20, 30, and 40 configured. What happens when the playbook runs?",
        [
            "VLANs 10 and 20 are enforced AND unlisted VLANs 30 and 40 are deleted from the switch.",
            "VLANs 10 and 20 are updated while VLANs 30 and 40 remain untouched.",
            "Ansible aborts with an idempotency error.",
            "Only VLAN 10 is modified; VLAN 20 is ignored.",
        ],
        [0],
        "In Ansible network resource modules: `merged` adds/updates only listed attributes; `replaced` replaces listed items only; `overridden` replaces listed items AND deletes every unlisted instance of that resource on the device!",
        [
            "Correct — `state: overridden` makes the playbook the sole source of truth and removes unlisted VLANs 30 and 40.",
            "Incorrect — keeping unlisted VLANs untouched is the behavior of `state: merged` or `state: replaced`.",
            "Incorrect — `overridden` is a valid idempotent state.",
            "Incorrect — all listed VLANs are enforced.",
        ],
        "Ansible `cisco.ios` Collection Resource Module Documentation & 350-901 AUTOCOR v2.0",
        trap="COMMUNITY KEY TRAP: Confusing `state: replaced` with `state: overridden` causes accidental deletion of production VLANs/ACLs/interfaces on live switches!",
        provenance="PUBLIC_WEB_VERIFIED", difficulty=3, tags=["350-901", "ansible", "idempotency"],
    ),
    _q(
        "CCNP_Q_065", "T3", "Automation", "350-901", "MCQ",
        "Two network engineers run `terraform apply` simultaneously against the same Cisco ACI fabric using a local `terraform.tfstate` file committed to Git. What is the correct IaC remediation?",
        [
            "Migrate state to an encrypted remote backend (e.g., S3/GCS/Terraform Cloud) with state locking enabled, and remove `terraform.tfstate` from Git.",
            "Delete `terraform.tfstate` after every apply so Terraform starts fresh.",
            "Run `terraform apply -auto-approve` twice in parallel.",
            "Hardcode APIC admin passwords inside `main.tf` to synchronize locks.",
        ],
        [0],
        "Terraform state contains sensitive metadata and resource mappings. Teams must use an encrypted remote backend with **state locking** to serialize concurrent applies and never commit `terraform.tfstate` to Git.",
        [
            "Correct — remote encrypted backend + state locking prevents concurrent state corruption and secret leakage.",
            "Incorrect — deleting state orphans live infrastructure so Terraform loses track of resources.",
            "Incorrect — concurrent applies without locking corrupt state.",
            "Incorrect — hardcoding credentials in HCL is a severe security violation.",
        ],
        "HashiCorp Terraform Remote State Docs & Cisco 350-901 AUTOCOR v2.0 IaC Guide",
        provenance="OFFICIAL_SAMPLE", difficulty=2, tags=["350-901", "terraform", "state-locking"],
    ),
    _q(
        "CCNP_Q_066", "T3", "Automation", "350-901", "MCQ",
        "A Python automation script polling Cisco Meraki Dashboard API receives **HTTP 429 Too Many Requests** with header `Retry-After: 2`. What is the resilient API client pattern required by AUTOCOR v2.0?",
        [
            "Pause for the duration specified in `Retry-After` (plus jitter/exponential backoff on repeated 429s) before retrying the request.",
            "Spawn 10 additional parallel threads immediately to push through the throttle.",
            "Treat HTTP 429 as HTTP 200 and discard the response.",
            "Switch authentication from API key to HTTP Basic over cleartext HTTP.",
        ],
        [0],
        "HTTP 429 signals API rate-limit exhaustion (Meraki allows 10 req/s per org). Compliant clients honor the `Retry-After` response header and apply truncated exponential backoff with jitter.",
        [
            "Correct — honoring `Retry-After` + exponential backoff resolves rate limiting cleanly.",
            "Incorrect — adding threads amplifies rate-limit exhaustion and risks temporary bans.",
            "Incorrect — HTTP 429 means the operation was NOT executed.",
            "Incorrect — Meraki API requires HTTPS and `X-Cisco-Meraki-API-Key` / Bearer auth.",
        ],
        "RFC 6585 (HTTP 429) & Cisco Meraki / AUTOCOR v2.0 API Resilience Guide",
        provenance="OFFICIAL_SAMPLE", difficulty=2, tags=["350-901", "http429", "python", "api"],
    ),
    _q(
        "CCNP_Q_067", "T3", "Automation", "350-901", "MCQ",
        "When comparing **gNMI (gRPC Network Management Interface)** to legacy SNMPv3 for streaming operational counters from 500 routers to an AIOps anomaly detector, why does gNMI scale far better?",
        [
            "gNMI runs over multiplexed HTTP/2 + TLS using compact binary Protocol Buffers (Protobuf) and push-based `Subscribe` streams backed by YANG schemas.",
            "gNMI uses UDP broadcast packets with zero authentication.",
            "gNMI requires polling every OID sequentially over ASN.1 BER every second.",
            "gNMI compresses CLI `show` screen-scrapes into CSV files over FTP.",
        ],
        [0],
        "gNMI replaces pull-based SNMP polling with push-based streaming subscriptions over HTTP/2 gRPC/TLS encoded in efficient binary Protobuf mapped to OpenConfig/native YANG paths.",
        [
            "Correct — HTTP/2 + Protobuf + YANG push streaming eliminates polling overhead.",
            "Incorrect — gNMI uses TCP/HTTP2/TLS with authentication.",
            "Incorrect — sequential OID polling over ASN.1 BER describes SNMP, not gNMI.",
            "Incorrect — gNMI streams structured YANG data, not CLI screen-scrapes.",
        ],
        "OpenConfig gNMI Specification & Cisco 350-901 AUTOCOR v2.0 Telemetry Guide",
        provenance="OFFICIAL_SAMPLE", difficulty=2, tags=["350-901", "gnmi", "protobuf", "telemetry"],
    ),
    _q(
        "CCNP_Q_068", "T3", "Automation", "350-901", "MCQ",
        "Why does a network automation engineer prefer **NETCONF** over **RESTCONF** when pushing a coordinated multi-interface routing change across a core router?",
        [
            "NETCONF supports locking the `candidate` datastore, validating syntax, and executing atomic `<commit>` / `confirmed-commit` auto-rollback.",
            "NETCONF supports JSON encoding whereas RESTCONF only supports XML.",
            "NETCONF runs over UDP for lower latency than RESTCONF.",
            "NETCONF automatically backs up configs to GitHub.",
        ],
        [0],
        "NETCONF (RFC 6241) exposes explicit `<lock>`, `candidate` datastore staging, `<validate>`, `<discard-changes>`, and timed `confirmed-commit` rollback—capabilities RESTCONF lacks natively.",
        [
            "Correct — atomic candidate datastore transactions + confirmed-commit are NETCONF's killer features.",
            "Incorrect — NETCONF is XML-only; RESTCONF supports JSON and XML.",
            "Incorrect — NETCONF runs over SSH (TCP 830), not UDP.",
            "Incorrect — NETCONF has no built-in GitHub integration.",
        ],
        "RFC 6241 (NETCONF Protocol) & Cisco 350-901 AUTOCOR v2.0",
        trap="COMMUNITY KEY TRAP: Some braindumps claim RESTCONF supports candidate-datastore locking and confirmed commits. Only NETCONF (RFC 6241) supports `<lock>`, `candidate`, and `confirmed-commit`!",
        provenance="BLUEPRINT_SCENARIO", difficulty=3, tags=["350-901", "netconf", "candidate"],
    ),
    _q(
        "CCNP_Q_069", "T3", "Automation", "350-901", "MCQ",
        "In a GitOps network CI/CD pipeline (`350-901 AUTOCOR v2.0`), what role does **Cisco pyATS / Genie** play during automated deployment?",
        [
            "It parses device operational state into structured Python/JSON models (`genie learn`) and runs automated pre/post-change regression assertions (`genie diff`).",
            "It replaces Terraform for cloud VPC provisioning.",
            "It acts as a BGP Route Reflector inside Catalyst SD-WAN.",
            "It encrypts CAPWAP data tunnels on Catalyst 9800 WLCs.",
        ],
        [0],
        "Cisco pyATS/Genie is an end-to-end Python network testing framework that parses multi-OS CLI/YANG output into structured models and diffs pre- vs post-change routing, interface, and neighbor states.",
        [
            "Correct — pyATS/Genie automates structured state capture and pre/post diff validation.",
            "Incorrect — pyATS validates network state; Terraform/Ansible provision config.",
            "Incorrect — pyATS is a test framework, not a BGP Route Reflector.",
            "Incorrect — unrelated to CAPWAP encryption.",
        ],
        "Cisco pyATS / Genie Official Documentation & 350-901 AUTOCOR v2.0",
        provenance="OFFICIAL_SAMPLE", difficulty=2, tags=["350-901", "pyats", "genie", "cicd"],
    ),
    _q(
        "CCNP_Q_070", "T3", "Automation", "350-901", "MCQ",
        "In an AI-assisted NetOps observability pipeline (`350-901 AUTOCOR v2.0`), what is the primary risk of feeding an LLM raw, unvalidated telemetry without **RAG grounding or deterministic tool calls**?",
        [
            "Hallucinated CLI syntax, fabricated YANG XPaths, or stale config recommendations that fail or cause outages if applied unchecked.",
            "The router's CPU automatically switches from IOS-XE to IOS-XR.",
            "BGP Administrative Distance changes from 20 to 255.",
            "YANG models lose XML namespace support.",
        ],
        [0],
        "Without RAG grounding on exact vendor YANG/OS docs and deterministic tool validation (schema lint, Batfish/pyATS), LLMs can hallucinate nonexistent IOS-XE commands, invalid XPaths, or wrong subnet masks.",
        [
            "Correct — hallucinated syntax/XPaths are mitigated by RAG grounding, schema validation, and dry-run testing.",
            "Incorrect — an LLM cannot change router OS images via telemetry.",
            "Incorrect — AD defaults are unaffected.",
            "Incorrect — YANG specifications are unaffected.",
        ],
        "Cisco 350-901 AUTOCOR v2.0 — AI in Network Automation Guardrails",
        provenance="BLUEPRINT_SCENARIO", difficulty=2, tags=["350-901", "ai-automation", "rag", "delta-2026"],
    ),
    _q(
        "CCNP_Q_071", "T3", "Automation", "350-901", "MCQ",
        "An engineer inspects a YANG module containing `leaf mtu { type uint16; config true; }` and `leaf oper-status { type enumeration; config false; }`. What does `config false` indicate?",
        [
            "The leaf represents read-only operational state data and cannot be modified via `<edit-config>` or RESTCONF `PATCH`/`PUT`.",
            "The leaf is deprecated and ignored by NETCONF.",
            "The leaf disables configuration mode on the switch.",
            "The leaf can only be edited via SNMP SET.",
        ],
        [0],
        "In YANG (RFC 7950), `config true` marks writable configuration nodes, whereas `config false` marks read-only operational/telemetry state (counters, link status, neighbor tables).",
        [
            "Correct — `config false` = read-only operational state.",
            "Incorrect — deprecated nodes use `status deprecated`, not `config false`.",
            "Incorrect — it does not disable device configuration mode.",
            "Incorrect — operational YANG leaves are read via NETCONF `<get>`, RESTCONF `GET`, or gNMI `Subscribe`.",
        ],
        "RFC 7950 (YANG 1.1 Data Modeling Language) Section 7.21.1",
        provenance="OFFICIAL_SAMPLE", difficulty=2, tags=["350-901", "yang", "rfc7950"],
    ),
    _q(
        "CCNP_Q_072", "T3", "Automation", "350-901", "HOTSPOT",
        "Examine the Dockerfile below for a Python NetOps microservice:\n`FROM python:3.12-slim`\n`COPY . /app`\n`RUN pip install -r /app/requirements.txt`\nWhy is copying all source code BEFORE `pip install` an anti-pattern in CI/CD?",
        [
            "Any edit to application source code invalidates the Docker layer cache for `pip install`, forcing full dependency re-downloads on every build; copy `requirements.txt` and run `pip install` BEFORE `COPY . /app`.",
            "Docker forbids running `pip install` inside `python:3.12-slim`.",
            "`COPY . /app` automatically exposes SSH port 22.",
            "Layer ordering has zero impact on Docker build caching.",
        ],
        [0],
        "Docker caches build layers sequentially. Copying `requirements.txt` first and installing dependencies before `COPY . /app` ensures code-only edits reuse the cached dependency layer.",
        [
            "Correct — copying `requirements.txt` first maximizes Docker layer cache hits.",
            "Incorrect — `pip install` works normally in `python:3.12-slim`.",
            "Incorrect — `COPY` does not expose network ports.",
            "Incorrect — layer order is the primary determinant of Docker cache invalidation.",
        ],
        "Docker Best Practices & Cisco 350-901 AUTOCOR v2.0 Application Deployment Guide",
        provenance="BLUEPRINT_SCENARIO", difficulty=2, tags=["350-901", "docker", "cicd", "hotspot"],
    ),
    _q(
        "CCNP_Q_073", "T3", "Automation", "300-435", "MCQ",
        "When automating **Cisco Catalyst Center** (`300-435 ENAUTO`) via its Intent REST API, which authentication workflow obtains the required `X-Auth-Token`?",
        [
            "Send an HTTP `POST` to `/dna/system/api/v1/auth/token` using HTTP Basic Auth, then pass the returned JWT in header `X-Auth-Token` on subsequent calls.",
            "Send an HTTP `GET` to `/dna/intent/api/v1/login` with an XML body.",
            "Use SNMPv3 credentials inside the URL query string.",
            "Connect over SSH port 830 using NETCONF `<hello>`.",
        ],
        [0],
        "Cisco Catalyst Center REST API requires `POST /dna/system/api/v1/auth/token` with HTTP Basic credentials; the returned token (valid 1 hour) is passed in header `X-Auth-Token`.",
        [
            "Correct — `POST /dna/system/api/v1/auth/token` returns the `X-Auth-Token` JWT.",
            "Incorrect — wrong endpoint, method, and encoding.",
            "Incorrect — Catalyst Center Intent API uses HTTPS/JWT, not SNMP.",
            "Incorrect — NETCONF TCP 830 is for network devices, not Catalyst Center's Northbound REST API.",
        ],
        "Cisco Catalyst Center Platform REST API Reference (300-435 ENAUTO)",
        provenance="OFFICIAL_SAMPLE", difficulty=2, tags=["300-435", "enauto", "catalyst-center"],
    ),
    _q(
        "CCNP_Q_074", "T3", "Automation", "300-435", "MCQ",
        "When authenticating programmatically to **Cisco Catalyst SD-WAN Manager (vManage)** REST API (`300-435 ENAUTO`) to execute `POST`/`PUT`/`DELETE` mutations, which TWO artifacts must the script obtain and include?",
        [
            "Session cookie `JSESSIONID` (from `POST /j_security_check`) AND anti-CSRF token `X-XSRF-TOKEN` (from `GET /dataservice/client/token`).",
            "Only a static API key in the URL query string.",
            "An SSH Ed25519 private key in the JSON body.",
            "A RADIUS CoA shared secret.",
        ],
        [0],
        "vManage REST API requires authenticating via `POST /j_security_check` to obtain the `JSESSIONID` cookie AND fetching the CSRF token from `GET /dataservice/client/token` to send in header `X-XSRF-TOKEN` on write calls.",
        [
            "Correct — `JSESSIONID` cookie + `X-XSRF-TOKEN` header are required for vManage write operations.",
            "Incorrect — vManage does not authenticate via URL static keys.",
            "Incorrect — SSH keys are not used in HTTP JSON bodies.",
            "Incorrect — RADIUS CoA is unrelated to vManage REST API.",
        ],
        "Cisco Catalyst SD-WAN vManage REST API Guide (300-435 ENAUTO)",
        trap="COMMUNITY KEY TRAP: Many scripts succeed on vManage `GET` calls with only `JSESSIONID`, then mysteriously fail on `POST`/`PUT` because they omitted `X-XSRF-TOKEN`!",
        provenance="PUBLIC_WEB_VERIFIED", difficulty=3, tags=["300-435", "enauto", "sd-wan", "vmanage"],
    ),
    _q(
        "CCNP_Q_075", "T3", "Automation", "300-435", "MCQ",
        "In **Cisco IOS-XE Guest Shell** (`300-435 ENAUTO`), which Python module lets an on-box Python script execute IOS-XE CLI commands directly without opening an external SSH session?",
        [
            "`cli` module (`cli.cli()`, `cli.configure()`, `cli.execute()`)",
            "`ncclient` exclusively",
            "`paramiko` over loopback0 only",
            "`boto3` SDK",
        ],
        [0],
        "IOS-XE Guest Shell (an LXC Linux container on Catalyst/C8k) includes Cisco's built-in `cli` Python module (`import cli`), allowing local on-box scripts and EEM triggers to run `cli.execute()` and `cli.configure()` natively.",
        [
            "Correct — the built-in `cli` module bridges Guest Shell directly to IOS-XE exec/config modes.",
            "Incorrect — `ncclient` is an external NETCONF client.",
            "Incorrect — `paramiko` uses SSH rather than the native on-box IPC module.",
            "Incorrect — `boto3` is the AWS SDK.",
        ],
        "Cisco IOS-XE Programmability Guide — Guest Shell & On-Box Python (300-435 ENAUTO)",
        provenance="OFFICIAL_SAMPLE", difficulty=3, tags=["300-435", "enauto", "guestshell", "python"],
    ),
    _q(
        "CCNP_Q_076", "T3", "Automation", "300-635", "MCQ",
        "When automating **Cisco ACI APIC** via its REST API (`300-635 DCNAUTO`), what URL endpoint authenticates the client and returns the `APIC-cookie` token?",
        [
            "`POST /api/aaaLogin.json`",
            "`GET /api/mo/uni.xml`",
            "`POST /dna/system/api/v1/auth/token`",
            "`PUT /restconf/data/aci-login`",
        ],
        [0],
        "Cisco APIC REST API authenticates via `POST /api/aaaLogin.json` (or `.xml`) containing `{\"aaaUser\":{\"attributes\":{\"name\":\"...\",\"pwd\":\"...\"}}}`, returning the `APIC-cookie` session token.",
        [
            "Correct — `POST /api/aaaLogin.json` issues `APIC-cookie`.",
            "Incorrect — `/api/mo/uni.xml` queries the root MIT object after login.",
            "Incorrect — `/dna/system/api/v1/auth/token` is Catalyst Center, not ACI APIC.",
            "Incorrect — APIC uses its native MIM REST API (`/api/mo/...`), not RESTCONF.",
        ],
        "Cisco APIC REST API Configuration Guide (300-635 DCNAUTO)",
        provenance="OFFICIAL_SAMPLE", difficulty=2, tags=["300-635", "dcnauto", "aci", "apic"],
    ),
    _q(
        "CCNP_Q_077", "T3", "Automation", "300-635", "MCQ",
        "On a Cisco Nexus 9000 switch (`300-635 DCNAUTO`), what is the difference between **NX-API CLI** and **NX-API REST**?",
        [
            "NX-API CLI wraps traditional NX-OS CLI commands in JSON-RPC/XML over HTTP(S), whereas NX-API REST directly manipulates the Nexus Data Management Engine (DME) object tree using Distinguished Names (DNs) similar to ACI.",
            "NX-API CLI only works on IOS-XE; NX-API REST only works on IOS-XR.",
            "NX-API CLI requires XML only, while NX-API REST uses SNMP OIDs.",
            "There is no difference; both use identical CLI payloads.",
        ],
        [0],
        "NX-OS offers both **NX-API CLI** (sending `show`/`conf` commands over HTTPS `/ins` returning structured JSON/XML) and **NX-API REST** (manipulating DME managed objects at `/api/mo/sys/...`, sharing the APIC object-model style).",
        [
            "Correct — NX-API CLI transports CLI commands; NX-API REST drives the DME object model.",
            "Incorrect — both are Nexus NX-OS interfaces.",
            "Incorrect — NX-API CLI supports JSON and XML; NX-API REST uses DME DNs, not SNMP OIDs.",
            "Incorrect — their endpoints and payload models are completely different.",
        ],
        "Cisco Nexus 9000 Series NX-OS Programmability Guide (300-635 DCNAUTO)",
        provenance="OFFICIAL_SAMPLE", difficulty=3, tags=["300-635", "dcnauto", "nx-api", "dme"],
    ),
    _q(
        "CCNP_Q_078", "T3", "Automation", "300-635", "MCQ",
        "When managing Cisco **UCS / Intersight** via REST API (`300-635 DCNAUTO`), how are API requests cryptographically authenticated without sending plaintext passwords?",
        [
            "HTTP Signature authentication using an Intersight API Key ID and a local RSA/ECDSA private key (or OAuth2 client credentials).",
            "HTTP Basic Auth over cleartext port 80.",
            "RADIUS PAP shared secret.",
            "Telnet login token.",
        ],
        [0],
        "Cisco Intersight API authenticates requests using **HTTP Signatures** signed with the client's API Key ID + private PEM key (or OAuth2), ensuring request integrity and zero password transmission.",
        [
            "Correct — Intersight uses cryptographic HTTP Signatures (API Key ID + private key) or OAuth2.",
            "Incorrect — Intersight requires HTTPS and does not allow cleartext Basic Auth.",
            "Incorrect — RADIUS PAP is not used for Intersight REST API.",
            "Incorrect — Telnet is unsupported.",
        ],
        "Cisco Intersight REST API Developer Guide (300-635 DCNAUTO)",
        provenance="BLUEPRINT_SCENARIO", difficulty=3, tags=["300-635", "dcnauto", "intersight"],
    ),

    # ===================== T4 SECURITY (First 6 of 22 Questions) =====================
    _q(
        "CCNP_Q_079", "T4", "Security", "350-701", "MCQ",
        "An enterprise security architect compares **TACACS+** and **RADIUS** for Cisco router CLI administration vs 802.1X Wi-Fi/wired user onboarding. Which comparison is technically accurate?",
        [
            "TACACS+ (TCP 49) encrypts the entire payload and separates Authentication, Authorization, and Accounting (best for Device Admin); RADIUS (UDP 1812/1813) encrypts only the user password and combines Auth+Authz (best for Network Access).",
            "RADIUS (TCP 49) encrypts the entire packet while TACACS+ (UDP 1812) encrypts only the password.",
            "Both TACACS+ and RADIUS run over TCP 49 and support per-command CLI authorization natively.",
            "TACACS+ is mandatory for IEEE 802.1X EAP-TLS wireless authentication.",
        ],
        [0],
        "TACACS+ (RFC 8907, TCP 49) encrypts the full body after the 12-byte header and enables granular per-command authorization for Device Admin. RADIUS (RFC 2865/2866, UDP 1812/1813) encrypts only the User-Password attribute and is the standard for 802.1X/MAB/VPN network access.",
        [
            "Correct — accurately distinguishes transport, encryption scope, and AAA separation.",
            "Incorrect — reverses protocols, ports, and encryption scopes.",
            "Incorrect — RADIUS runs over UDP 1812/1813 and lacks native per-CLI-command authorization.",
            "Incorrect — 802.1X EAP-TLS uses RADIUS, not TACACS+.",
        ],
        "RFC 8907 (TACACS+), RFC 2865 (RADIUS) & Cisco 350-701 SCOR Guide",
        trap="COMMUNITY KEY TRAP: Some study sheets claim 'RADIUS encrypts the entire packet over IPSec/TLS by default'. Standard RADIUS (UDP 1812) encrypts ONLY the password attribute unless RadSec (TCP 2083 TLS) is explicitly deployed!",
        provenance="PUBLIC_WEB_VERIFIED", difficulty=2, tags=["350-701", "scor", "tacacs", "radius"],
    ),
    _q(
        "CCNP_Q_080", "T4", "Security", "350-701", "MCQ",
        "Which Cisco switch port authentication host-mode allows **one Cisco IP Phone** in the voice VLAN and **one PC** in the data VLAN to authenticate independently on the same GigabitEthernet switchport?",
        [
            "`multi-domain`",
            "`multi-host`",
            "`single-host`",
            "`open-access`",
        ],
        [0],
        "`authentication host-mode multi-domain` permits exactly 1 authenticated MAC in the voice domain and 1 authenticated MAC in the data domain. `multi-host` is insecure because authenticating 1 MAC opens the port for unlimited MACs.",
        [
            "Correct — `multi-domain` enforces separate auth for 1 voice + 1 data MAC.",
            "Incorrect — `multi-host` lets unauthenticated piggybacking MACs pass once the first host authenticates.",
            "Incorrect — `single-host` allows only 1 MAC total, breaking IP Phone + PC setups.",
            "Incorrect — `open-access` is not a valid host-mode keyword (`authentication open` is Monitor Mode).",
        ],
        "Cisco IOS-XE IEEE 802.1X Configuration Guide (350-701 SCOR / 300-715 SISE)",
        trap="COMMUNITY KEY TRAP: Candidates frequently pick `multi-host` for 'Phone + PC'. `multi-host` is a major security hole; `multi-domain` (or `multi-auth` for multiple data VMs) is the correct secure choice!",
        provenance="PUBLIC_WEB_VERIFIED", difficulty=3, tags=["350-701", "802.1x", "multi-domain"],
    ),
    _q(
        "CCNP_Q_081", "T4", "Security", "350-701", "MCQ",
        "How does **Cisco Encrypted Traffic Analytics (ETA)** detect malware communicating inside TLS 1.2/1.3 sessions on Catalyst 9000 switches WITHOUT decrypting user payloads?",
        [
            "By exporting Enhanced NetFlow telemetry—Initial Data Packet (IDP) TLS handshake metadata plus Sequence of Packet Lengths and Times (SPLT)—to Secure Network Analytics ML classifiers.",
            "By forcing every endpoint to install a switch MITM root certificate.",
            "By blocking all TCP 443 traffic until downgraded to HTTP port 80.",
            "By decrypting AES-256-GCM in hardware using the switch's MAC address.",
        ],
        [0],
        "Cisco ETA extracts unencrypted TLS handshake metadata (SNI, cipher suites, certificate fields via IDP) and flow behavioral dynamics (SPLT: packet sizes and inter-arrival times) to spot C2 malware with high accuracy without breaking privacy/encryption.",
        [
            "Correct — ETA uses IDP + SPLT Enhanced NetFlow telemetry and ML.",
            "Incorrect — ETA specifically avoids MITM decryption.",
            "Incorrect — ETA never downgrades TLS to HTTP.",
            "Incorrect — AES-256-GCM cannot be decrypted without session keys.",
        ],
        "Cisco Encrypted Traffic Analytics (ETA) Whitepaper & 350-701 SCOR Guide",
        provenance="OFFICIAL_SAMPLE", difficulty=3, tags=["350-701", "scor", "eta", "netflow"],
    ),
    _q(
        "CCNP_Q_082", "T4", "Security", "350-701", "MCQ",
        "An enterprise deploys **Dynamic ARP Inspection (DAI)** on a Catalyst 9300 access switch to stop ARP spoofing. Why does DAI drop valid ARP replies on access ports if DHCP Snooping is not enabled?",
        [
            "DAI validates ARP packets against the DHCP Snooping Binding Database (and static ARP ACLs) on untrusted ports; without DHCP Snooping bindings, all untrusted ARP packets fail validation.",
            "DAI requires Spanning Tree PortFast to be disabled first.",
            "DAI only inspects IPv6 Neighbor Discovery packets.",
            "DAI trusts access ports by default and drops ARP on trunks.",
        ],
        [0],
        "DAI relies on the **DHCP Snooping Binding Table** (MAC↔IP↔VLAN↔Port) to verify ARP packets arriving on untrusted access ports. Static IP servers require an explicit `arp access-list` filter.",
        [
            "Correct — DAI needs the DHCP Snooping binding table (or static ARP ACLs) to validate untrusted ports.",
            "Incorrect — PortFast is independent of DAI.",
            "Incorrect — IPv6 uses RA Guard / ND Inspection, not ARP DAI.",
            "Incorrect — uplinks/trunks are marked `ip arp inspection trust`, while access ports are untrusted by default.",
        ],
        "Cisco IOS-XE Layer 2 Security Guide (DHCP Snooping & DAI)",
        provenance="OFFICIAL_SAMPLE", difficulty=2, tags=["350-701", "dai", "dhcp-snooping"],
    ),
    _q(
        "CCNP_Q_083", "T4", "Security", "350-701", "MCQ",
        "In **EAP-TEAP (RFC 7170)** deployed on Cisco ISE (`350-701 SCOR` / `300-715 SISE`), what unique authentication advantage does EAP-TEAP offer over legacy PEAP-MSCHAPv2?",
        [
            "EAP-Chaining inside a single TLS tunnel—simultaneously authenticating both the corporate machine certificate AND the logged-in user identity in one 802.1X exchange.",
            "It eliminates TLS encryption to save switch CPU.",
            "It removes the need for a Supplicant on Windows 11 endpoints.",
            "It runs over TACACS+ TCP port 49.",
        ],
        [0],
        "EAP-TEAP (Tunnel Extensible Authentication Protocol, RFC 7170) is the modern standards-based successor to EAP-FAST, enabling **EAP-Chaining** (machine + user auth in a single TLS tunnel) natively in Windows 10/11 and Cisco ISE.",
        [
            "Correct — EAP-TEAP supports native machine+user EAP-Chaining in one TLS tunnel.",
            "Incorrect — EAP-TEAP uses a strong outer TLS tunnel.",
            "Incorrect — 802.1X still requires a Supplicant.",
            "Incorrect — EAP-TEAP rides over RADIUS, not TACACS+.",
        ],
        "RFC 7170 (TEAP) & Cisco ISE 3.x EAP-TEAP Deployment Guide",
        provenance="OFFICIAL_SAMPLE", difficulty=3, tags=["350-701", "300-715", "eap-teap", "ise"],
    ),
    _q(
        "CCNP_Q_084", "T4", "Security", "350-701", "MCQ",
        "An enterprise deploys **MACsec (IEEE 802.1AE)** on WAN-facing Catalyst 9500 uplinks. Which OSI layer does MACsec protect, and what key-agreement protocol establishes its encryption keys?",
        [
            "Layer 2 (hop-by-hop Ethernet frame confidentiality & integrity via GCM-AES-256), negotiated by **MKA (MACsec Key Agreement)**.",
            "Layer 3 (end-to-end IP packets), negotiated by IKEv2.",
            "Layer 4 (TCP streams), negotiated by TLS 1.3.",
            "Layer 1 physical optics only, using LACP.",
        ],
        [0],
        "IEEE 802.1AE MACsec provides line-rate hop-by-hop **Layer 2** encryption and integrity (GCM-AES-128/256) using **MKA (IEEE 802.1X-2010)** to derive and rotate Secure Association Keys (SAKs).",
        [
            "Correct — L2 hop-by-hop encryption with MKA key agreement.",
            "Incorrect — L3 + IKEv2 describes IPsec.",
            "Incorrect — L4 + TLS describes HTTPS/DTLS.",
            "Incorrect — LACP is link aggregation, not cryptographic key agreement.",
        ],
        "IEEE 802.1AE (MACsec) & Cisco IOS-XE MACsec Encryption Guide",
        provenance="OFFICIAL_SAMPLE", difficulty=2, tags=["350-701", "macsec", "mka"],
    ),
]


QUESTIONS.extend([
    # ===================== T4 SECURITY (Remaining 16 of 22 Questions) =====================
    _q(
        "CCNP_Q_085", "T4", "Security", "300-710", "MCQ",
        "On a Cisco Secure Firewall Threat Defense (FTD) appliance (`300-710 SNCF`), what is the exact packet-inspection difference between a Prefilter Policy action of **Fastpath** and an Access Control Policy (ACP) action of **Trust**?",
        [
            "Prefilter `Fastpath` completely bypasses Snort 3 (zero IPS/Malware/URL/AppID), whereas ACP `Trust` still sends initial packets to Snort 3 for AppID/TLS classification before trusting the flow.",
            "ACP `Trust` bypasses Lina NAT and routing lookups completely.",
            "Prefilter `Fastpath` enables full Snort 3 deep packet inspection at higher priority.",
            "Both actions behave identically inside Snort 3.",
        ],
        [0],
        "FTD Prefilter executes inside **Lina** BEFORE Snort 3. Matching `Fastpath` immediately fast-paths packets in Lina hardware/software with ZERO Snort inspection. ACP `Trust` runs later after initial Snort AppID/URL/TLS checks.",
        [
            "Correct — Prefilter `Fastpath` skips Snort completely; ACP `Trust` allows initial Snort classification.",
            "Incorrect — NAT and routing still occur in Lina for ACP `Trust` flows.",
            "Incorrect — `Fastpath` skips Snort rather than enabling deep inspection.",
            "Incorrect — they run in different engines (Lina vs Snort) with distinct security exposure.",
        ],
        "Cisco Secure Firewall Management Center Configuration Guide (300-710 SNCF)",
        trap="COMMUNITY KEY TRAP: Many admins mistakenly choose `Fastpath` for 'high-throughput trusted SaaS' and accidentally disable Snort AppID/SSL/Malware detection completely!",
        provenance="PUBLIC_WEB_VERIFIED", difficulty=4, tags=["300-710", "sncf", "ftd", "snort3"],
    ),
    _q(
        "CCNP_Q_086", "T4", "Security", "300-710", "MCQ",
        "An FTD appliance managed by FMC has three NAT rules: a Section 1 Manual (Twice) NAT rule, a Section 2 Auto (Object) NAT rule, and a Section 3 After-Auto NAT rule. Which rule is evaluated first for an ingress packet?",
        [
            "Section 1 Manual (Twice) NAT is evaluated top-down first, followed by Section 2 Auto (Object) NAT (sorted by specificity), and finally Section 3 After-Auto NAT.",
            "Section 2 Auto (Object) NAT always takes precedence over Manual NAT.",
            "All three sections are sorted purely by longest prefix length regardless of section.",
            "Section 3 After-Auto NAT is evaluated first for VPN exemptions.",
        ],
        [0],
        "ASA/FTD Lina evaluates NAT strictly in 3 sections: **Section 1** (Manual/Twice NAT, top-down by line number — ideal for VPN NAT exemption), **Section 2** (Auto/Object NAT, sorted by static-before-dynamic and smallest subnet), and **Section 3** (After-Auto Manual NAT).",
        [
            "Correct — Section 1 (top-down) → Section 2 (specificity) → Section 3 (top-down).",
            "Incorrect — Section 1 Manual NAT always precedes Section 2 Auto NAT.",
            "Incorrect — specificity sorting applies only inside Section 2 Auto NAT.",
            "Incorrect — Section 3 runs last.",
        ],
        "Cisco Secure Firewall (ASA/FTD) NAT Order of Operations Guide (300-710 SNCF)",
        provenance="OFFICIAL_SAMPLE", difficulty=3, tags=["300-710", "sncf", "nat"],
    ),
    _q(
        "CCNP_Q_087", "T4", "Security", "300-710", "MCQ",
        "On a Cisco FTD cluster/HA pair running **Active/Standby High Availability** (`300-710 SNCF`), which traffic is replicated across the Stateful Failover Link?",
        [
            "Active TCP/UDP connection tables, NAT translations, ARP cache, and VPN SA states (excluding HTTP/ICMP short-lived state unless explicitly enabled).",
            "Only FMC management GUI credentials.",
            "Snort 3 raw PCAP logs only.",
            "Active-Active load-balanced user data packets.",
        ],
        [0],
        "FTD Active/Standby Stateful Failover replicates connection tables, NAT translations, dynamic routing/ARP state, and IPsec/RA-VPN session states over the Stateful link so failover preserves active flows.",
        [
            "Correct — stateful link syncs live connection, NAT, and VPN session tables.",
            "Incorrect — config sync rides the Failover LAN link; stateful link syncs live session tables.",
            "Incorrect — PCAPs are not replicated across stateful failover.",
            "Incorrect — FTD HA is Active/Standby (not Active/Active).",
        ],
        "Cisco Secure Firewall Threat Defense High Availability Guide (300-710 SNCF)",
        provenance="BLUEPRINT_SCENARIO", difficulty=2, tags=["300-710", "sncf", "ha"],
    ),
    _q(
        "CCNP_Q_088", "T4", "Security", "300-715", "MCQ",
        "In a distributed Cisco ISE deployment (`300-715 SISE`), which persona processes live RADIUS/TACACS+ authentications, performs profiling/posture, and issues **RADIUS CoA (RFC 5176)** packets to switches?",
        [
            "Policy Services Node (PSN)",
            "Policy Administration Node (PAN)",
            "Monitoring and Troubleshooting Node (MnT)",
            "pxGrid Node exclusively",
        ],
        [0],
        "The **PSN** is ISE's runtime workhorse—terminating RADIUS/TACACS+ traffic, evaluating Policy Sets, running profiling probes, and issuing RADIUS CoA changes. PAN manages policies/replication; MnT stores logs/reports; pxGrid shares context with external ecosystems.",
        [
            "Correct — PSN handles all live AAA, posture, profiling, and CoA execution.",
            "Incorrect — PAN handles administrative configuration and replication.",
            "Incorrect — MnT aggregates syslogs, live logs, and reports.",
            "Incorrect — pxGrid publishes/subscribes context to external security tools (FTD/XDR/SIEM).",
        ],
        "Cisco ISE 3.x Distributed Deployment & Personas Guide (300-715 SISE)",
        provenance="OFFICIAL_SAMPLE", difficulty=2, tags=["300-715", "sise", "ise-personas"],
    ),
    _q(
        "CCNP_Q_089", "T4", "Security", "300-715", "MCQ",
        "An endpoint connects to a Catalyst 9300 switch running Cisco ISE **Posture Assessment** (`300-715 SISE`). Initially the endpoint receives a Restricted Access URL-Redirect authorization profile. Once the AnyConnect/Secure Client Posture module verifies AV compliance, how does ISE grant full corporate network access without unplugging the cable?",
        [
            "The ISE PSN sends a **RADIUS Change of Authorization (CoA)** packet (UDP 1700/3799) to the switch triggering re-authentication and pushing the compliant dACL/SGT.",
            "The switch polls ISE via SNMP every 15 minutes.",
            "The endpoint reboots automatically via DHCP Option 82.",
            "The PAN opens an SSH session to manually rewrite the switchport VLAN.",
        ],
        [0],
        "RADIUS **CoA (RFC 5176)** lets ISE dynamically change an active session's authorization (re-auth, port-bounce, or push new dACL/SGT) the instant posture compliance status transitions from Unknown/Non-Compliant to Compliant.",
        [
            "Correct — RADIUS CoA dynamically updates the active switch session.",
            "Incorrect — ISE pushes state changes via CoA rather than SNMP polling.",
            "Incorrect — endpoints do not reboot via DHCP Option 82.",
            "Incorrect — PAN does not SSH into switches to rewrite ports.",
        ],
        "RFC 5176 (RADIUS CoA) & Cisco ISE Posture Configuration Guide (300-715 SISE)",
        provenance="OFFICIAL_SAMPLE", difficulty=3, tags=["300-715", "sise", "coa", "posture"],
    ),
    _q(
        "CCNP_Q_090", "T4", "Security", "300-715", "MULTI_SELECT",
        "Which TWO Cisco ISE profiling probes allow accurate device classification of headless IoT printers and IP phones WITHOUT requiring an endpoint agent? (Choose two.)",
        [
            "DHCP Probe (inspecting DHCP Option 55/60 via `ip helper-address` to ISE PSN)",
            "RADIUS Probe (inspecting Calling-Station-ID OUI and RADIUS attributes)",
            "BGP Route Reflector Probe",
            "OSPF Type-7 LSA Probe",
            "NTP Stratum-1 Atomic Clock Probe",
        ],
        [0, 1],
        "Cisco ISE profiles agentless endpoints using probes including **DHCP** (Option 55 Parameter Request List, Option 60 Vendor Class), **RADIUS** (MAC OUI, CDP/LLDP Device Sensor attributes), SNMP, HTTP User-Agent, and Nmap/Active Directory.",
        [
            "Correct — DHCP probe captures highly distinctive OS/device Option 55/60 fingerprints.",
            "Correct — RADIUS probe captures MAC OUI and Cisco Device Sensor CDP/LLDP/DHCP TLVs.",
            "Incorrect — BGP is not an ISE profiling probe.",
            "Incorrect — OSPF LSAs are unrelated to endpoint profiling.",
            "Incorrect — NTP is not an ISE profiling probe.",
        ],
        "Cisco ISE 3.x Profiling Services Design Guide (300-715 SISE)",
        provenance="BLUEPRINT_SCENARIO", difficulty=2, tags=["300-715", "sise", "profiling"],
    ),
    _q(
        "CCNP_Q_091", "T4", "Security", "300-715", "MCQ",
        "In Cisco TrustSec (`300-715 SISE`), how are **Scalable Group Tag (SGT)** to IP address mappings propagated from Cisco ISE across legacy network segments that do NOT support inline SGT Ethernet tagging (CMD header)?",
        [
            "SXP (SGT Exchange Protocol) over TCP port 64999.",
            "LDP over TCP port 646.",
            "LLDP over Layer 2 multicast.",
            "CAPWAP over UDP 5246.",
        ],
        [0],
        "**SXP (Security Group Tag Exchange Protocol, TCP 64999)** transports IP-to-SGT bindings across switches/routers/firewalls that lack hardware inline SGT tagging (Cisco Meta Data header).",
        [
            "Correct — SXP (TCP 64999) propagates IP-to-SGT mappings over non-inline hops.",
            "Incorrect — LDP distributes MPLS labels, not TrustSec SGTs.",
            "Incorrect — LLDP is link-local discovery only.",
            "Incorrect — CAPWAP manages wireless AP tunnels.",
        ],
        "Cisco TrustSec SXP Architecture Guide (300-715 SISE / 350-701 SCOR)",
        provenance="BLUEPRINT_SCENARIO", difficulty=3, tags=["300-715", "trustsec", "sxp", "sgt"],
    ),
    _q(
        "CCNP_Q_092", "T4", "Security", "300-720", "MCQ",
        "An email security administrator configuring **Cisco Secure Email (ESA / 300-720 SESA)** wants to prevent spoofed external senders from forging the company's domain in the `Header From:` field and receive aggregate XML compliance reports. Which trio of DNS-backed email authentication protocols achieves this?",
        [
            "SPF (authorizes sending IPs), DKIM (cryptographically signs headers/body), and DMARC (enforces `Header From` alignment + `p=reject`/`rua` reporting).",
            "SMTP AUTH, POP3S, and IMAP4S.",
            "DNSSEC, DoH, and mDNS.",
            "SNMPv3, Syslog, and NetFlow.",
        ],
        [0],
        "**SPF** validates envelope sender IP, **DKIM** validates cryptographic signature integrity, and **DMARC** ties SPF/DKIM alignment to the visible `Header From:` domain with enforcement (`p=quarantine|reject`) and `rua=` XML reporting.",
        [
            "Correct — SPF + DKIM + DMARC protect `Header From:` against domain spoofing and provide `rua` reports.",
            "Incorrect — these are mail submission/retrieval protocols, not anti-spoofing standards.",
            "Incorrect — DNS transport/signing protocols do not validate SMTP `Header From:` alignment.",
            "Incorrect — network monitoring protocols, not email authentication.",
        ],
        "RFC 7489 (DMARC) & Cisco Secure Email Gateway (ESA) User Guide (300-720 SESA)",
        provenance="OFFICIAL_SAMPLE", difficulty=2, tags=["300-720", "sesa", "dmarc", "spf", "dkim"],
    ),
    _q(
        "CCNP_Q_093", "T4", "Security", "300-720", "MCQ",
        "On a Cisco Secure Email Gateway (ESA, `300-720 SESA`), what is the sequential order of the **Mail Pipeline** for inbound messages?",
        [
            "Listeners (HAT/SBRS) → RAT (Recipient Access Table) → Work Queue (Anti-Spam, Anti-Virus, AMP/Graymail, Content Filters) → Delivery.",
            "Delivery → Anti-Virus → HAT → RAT.",
            "Content Filters → HAT → Outbreak Filters → Listeners.",
            "RAT → Listeners → DKIM Signing → HAT.",
        ],
        [0],
        "Cisco ESA processes incoming SMTP strictly via: **Listener** (Host Access Table / SenderBase Reputation) → **RAT** (validates local recipient domain) → **Work Queue** (Anti-Spam, Anti-Virus, AMP, Outbreak Filters, Content Filters) → **Delivery**.",
        [
            "Correct — matches Cisco ESA AsyncOS Email Pipeline order.",
            "Incorrect — HAT/RAT filter bad connections BEFORE the Work Queue and Delivery.",
            "Incorrect — Listeners and HAT run at TCP connection ingress, before Content Filters.",
            "Incorrect — Listener/HAT always precedes RAT.",
        ],
        "Cisco AsyncOS for Secure Email Gateway Configuration Guide (300-720 SESA)",
        provenance="BLUEPRINT_SCENARIO", difficulty=3, tags=["300-720", "sesa", "esa-pipeline"],
    ),
    _q(
        "CCNP_Q_094", "T4", "Security", "300-725", "MCQ",
        "When deploying **Cisco Secure Web Appliance (WSA / 300-725 SWSA)** in **Transparent Proxy** mode using WCCP on a Catalyst router, which statement is true compared to Explicit Proxy mode?",
        [
            "Client browsers need NO proxy PAC/IP configuration because the router redirects HTTP/HTTPS traffic to WSA via WCCP GRE/L2, whereas Explicit Proxy requires browser proxy settings (or WPAD/PAC).",
            "Transparent Proxy disables HTTPS TLS decryption completely.",
            "Explicit Proxy cannot authenticate users with Kerberos/NTLM.",
            "Transparent Proxy forces every endpoint to install a Cisco AnyConnect VPN client.",
        ],
        [0],
        "In **Transparent Proxy** mode, an upstream router/switch redirects TCP 80/443 to WSA via WCCP (GRE or L2) or PBR with zero browser proxy config. Explicit Proxy requires PAC/WPAD/GPO settings in the browser.",
        [
            "Correct — Transparent mode uses WCCP/PBR redirection without client browser proxy config.",
            "Incorrect — WSA supports HTTPS Decryption in both Transparent and Explicit modes.",
            "Incorrect — Explicit Proxy works seamlessly with Kerberos/NTLM auth.",
            "Incorrect — AnyConnect is not required for WCCP Transparent Proxy.",
        ],
        "Cisco Secure Web Appliance (WSA) AsyncOS Deployment Guide (300-725 SWSA)",
        provenance="OFFICIAL_SAMPLE", difficulty=2, tags=["300-725", "swsa", "wsa", "wccp"],
    ),
    _q(
        "CCNP_Q_095", "T4", "Security", "300-730", "MCQ",
        "Why does **IKEv2 (RFC 7296)** (`300-730 SVPN`) establish a Site-to-Site IPsec tunnel significantly faster and more reliably than IKEv1?",
        [
            "IKEv2 completes Phase 1 and the first Child IPsec SA in just **4 messages** (`IKE_SA_INIT` ×2 + `IKE_AUTH` ×2), supports native NAT-T/DPD/asymmetric auth, and eliminates IKEv1's 9-message Main+Quick Mode.",
            "IKEv2 uses TCP port 443 exclusively instead of UDP.",
            "IKEv2 disables Diffie-Hellman key exchange.",
            "IKEv2 transmits pre-shared keys in cleartext during message 1.",
        ],
        [0],
        "IKEv1 Main Mode (6 messages) + Quick Mode (3 messages) requires **9 messages** before sending IPsec traffic. IKEv2 establishes both the IKE SA and initial Child IPsec SA in **4 messages** (`IKE_SA_INIT` req/resp + `IKE_AUTH` req/resp).",
        [
            "Correct — 4 messages (`IKE_SA_INIT` + `IKE_AUTH`) with built-in NAT-T, liveness, and asymmetric auth.",
            "Incorrect — IKEv2 uses UDP 500 and UDP 4500 (NAT-T).",
            "Incorrect — Diffie-Hellman happens right inside `IKE_SA_INIT`.",
            "Incorrect — PSKs are never sent in cleartext; `IKE_AUTH` is already encrypted.",
        ],
        "RFC 7296 (IKEv2) & Cisco IOS-XE FlexVPN / SVPN 300-730 Guide",
        provenance="OFFICIAL_SAMPLE", difficulty=2, tags=["300-730", "svpn", "ikev2"],
    ),
    _q(
        "CCNP_Q_096", "T4", "Security", "300-730", "MCQ",
        "An enterprise running a private MPLS L3VPN WAN needs **any-to-any full-mesh IPsec encryption** including **native IP multicast** without building `N×(N-1)/2` point-to-point tunnels or encapsulating inside GRE. Which Cisco VPN technology (`300-730 SVPN`) solves this?",
        [
            "GETVPN (Group Encrypted Transport VPN) using GDOI (UDP 848) Key Servers and IP Header Preservation.",
            "Legacy Static Crypto Maps over Internet.",
            "SSL Clientless WebVPN.",
            "L2TPv3 pseudowires.",
        ],
        [0],
        "**GETVPN** is tunnel-less IPsec for private WANs (MPLS): Key Servers distribute shared KEK/TEK group keys via **GDOI (UDP 848)** to Group Members, preserving the original outer IP header so native MPLS routing and multicast work with zero tunnel overhead.",
        [
            "Correct — GETVPN uses GDOI (UDP 848) and IP Header Preservation for tunnel-less any-to-any MPLS encryption.",
            "Incorrect — static crypto maps scale poorly (`O(N^2)`) and break native multicast.",
            "Incorrect — WebVPN is browser remote access, not MPLS site-to-site.",
            "Incorrect — L2TPv3 does not provide native IPsec encryption.",
        ],
        "RFC 6407 (GDOI) & Cisco GETVPN Design Guide (300-730 SVPN)",
        provenance="OFFICIAL_SAMPLE", difficulty=3, tags=["300-730", "svpn", "getvpn", "gdoi"],
    ),
    _q(
        "CCNP_Q_097", "T4", "Security", "300-730", "MCQ",
        "When configuring **IKEv2** on IOS-XE (`300-730 SVPN`) with `encryption aes-gcm-256` inside `crypto ikev2 proposal`, why does the CLI reject adding `integrity sha512`?",
        [
            "AES-GCM is an Authenticated Encryption (AEAD) cipher that natively provides both encryption and integrity; only a Pseudo-Random Function (`prf`) and DH `group` are configured alongside it.",
            "IOS-XE does not support SHA-512 with IKEv2.",
            "AES-GCM requires MD5 integrity instead of SHA-512.",
            "Integrity must be configured on the physical interface instead.",
        ],
        [0],
        "Combined-mode AEAD ciphers (`aes-gcm-128`/`256`) perform confidentiality and message authentication in a single cryptographic pass, so RFC 7296 forbids specifying a separate `integrity` transform—you specify `prf` (e.g., `prf sha512`) and DH `group` only.",
        [
            "Correct — AEAD ciphers supply built-in integrity; configure `prf` + `group` only.",
            "Incorrect — IOS-XE supports `prf sha512` and `integrity sha512` (for non-AEAD ciphers like AES-CBC).",
            "Incorrect — MD5 is weak and forbidden with AEAD.",
            "Incorrect — IKEv2 transforms are always inside `crypto ikev2 proposal`.",
        ],
        "RFC 7296 & Cisco IOS-XE IKEv2 AEAD Configuration Guide (300-730 SVPN)",
        trap="COMMUNITY KEY TRAP: Many engineers memorize 'IKEv2 proposal always needs encryption + integrity + prf + group' and waste lab time wondering why IOS-XE refuses `integrity` with `aes-gcm-256`!",
        provenance="PUBLIC_WEB_VERIFIED", difficulty=4, tags=["300-730", "svpn", "ikev2", "aes-gcm"],
    ),
    _q(
        "CCNP_Q_098", "T4", "Security", "300-740", "MCQ",
        "In **Cisco Secure Access (SSE / 300-740 SCAZT)**, how does **Zero Trust Network Access (ZTNA)** improve security over a traditional full-tunnel Remote Access VPN?",
        [
            "ZTNA grants least-privilege, per-application access based on continuous user identity (MFA/Duo) and endpoint device posture without placing the remote device onto the internal corporate L3 subnet.",
            "ZTNA assigns every contractor a routable internal VLAN IP address with full subnet reachability.",
            "ZTNA disables TLS encryption for internal SaaS apps.",
            "ZTNA requires hairpinning all internet traffic through an HQ ASA firewall.",
        ],
        [0],
        "ZTNA enforces continuous verification (identity + MFA + posture) and brokers direct application-level connections (clientless or client-based), eliminating implicit L3 network trust and lateral movement.",
        [
            "Correct — per-app least-privilege access with continuous identity/posture verification.",
            "Incorrect — putting endpoints directly onto internal L3 subnets is the legacy VPN model ZTNA replaces.",
            "Incorrect — ZTNA mandates end-to-end TLS encryption.",
            "Incorrect — SSE/ZTNA terminates at global cloud PoPs, eliminating HQ hairpinning.",
        ],
        "Cisco 300-740 SCAZT Secure Cloud Access & Zero Trust Architecture Guide",
        provenance="OFFICIAL_SAMPLE", difficulty=2, tags=["300-740", "scazt", "ztna", "sse"],
    ),
    _q(
        "CCNP_Q_099", "T4", "Security", "300-740", "MCQ",
        "Under `300-740 SCAZT`, an organization wants to prevent employees from uploading confidential financial spreadsheets to unsanctioned personal cloud storage (Shadow IT) while still allowing sanctioned OneDrive access. Which SSE capability enforces granular SaaS tenant/action controls?",
        [
            "CASB (Cloud Access Security Broker) integrated with inline SWG & DLP",
            "BGP FlowSpec",
            "802.1X MAB",
            "SPAN port mirroring",
        ],
        [0],
        "A **CASB** (combined with inline SWG + DLP in Cisco Secure Access) discovers Shadow IT SaaS apps, inspects tenant restrictions, and enforces granular upload/download/sharing policies.",
        [
            "Correct — CASB + SWG + DLP control Shadow IT discovery and granular SaaS tenant actions.",
            "Incorrect — BGP FlowSpec mitigates volumetric L3/L4 DDoS, not SaaS uploads.",
            "Incorrect — MAB authenticates switchports by MAC address.",
            "Incorrect — SPAN passively copies frames without inline SaaS enforcement.",
        ],
        "Cisco 300-740 SCAZT Secure Access SSE Architecture Guide",
        provenance="BLUEPRINT_SCENARIO", difficulty=2, tags=["300-740", "scazt", "casb", "dlp"],
    ),
    _q(
        "CCNP_Q_100", "T4", "Security", "300-745", "MCQ",
        "When designing enterprise security infrastructure (`300-745 SDSI`) for east-west data center micro-segmentation across hybrid bare-metal, VMware, and Kubernetes workloads, what key advantage does **host-based / workload firewalling (Cisco Secure Workload / Tetration)** add beyond perimeter NGFWs?",
        [
            "It discovers real-time process-to-process application dependencies and enforces zero-trust allow-list policies directly inside every workload OS regardless of whether traffic ever crosses a perimeter firewall.",
            "It replaces all physical spine-leaf switches with software hubs.",
            "It eliminates the need for patch management.",
            "It disables encryption on internal east-west flows.",
        ],
        [0],
        "Perimeter firewalls never see intra-subnet east-west lateral movement. Host/workload micro-segmentation discovers live process dependencies and enforces granular allow-list enforcement directly on each workload across on-prem and multi-cloud.",
        [
            "Correct — provides process-level visibility and east-west zero-trust enforcement inside the workload.",
            "Incorrect — physical fabric switches remain essential.",
            "Incorrect — micro-segmentation complements, never replaces, vulnerability patching.",
            "Incorrect — encryption remains encouraged.",
        ],
        "Cisco 300-745 SDSI Designing Cisco Security Infrastructure Guide",
        provenance="BLUEPRINT_SCENARIO", difficulty=3, tags=["300-745", "sdsi", "micro-segmentation"],
    ),

    # ===================== T5 DATA CENTER (24 Questions, incl. DCAI 300-640) =====================
    _q(
        "CCNP_Q_101", "T5", "Data Center", "350-601", "MCQ",
        "On a Cisco Nexus 9000 vPC pair (`350-601 DCCOR`), what is the strict **vPC Loop Avoidance Rule** when a frame traverses the **vPC Peer-Link**?",
        [
            "A frame received over the vPC Peer-Link CANNOT be forwarded out ANY local vPC member port (unless the member port is an orphan port or the peer's leg of that vPC has failed).",
            "A frame received over the vPC Peer-Link is always flooded out every vPC member port.",
            "The vPC Peer-Link carries only UDP 3200 keepalives and drops all Ethernet data frames.",
            "STP blocks the vPC Peer-Link on the secondary switch.",
        ],
        [0],
        "Because downstream switches treat the vPC pair as a single EtherChannel, NX-OS enforces the vPC loop-avoidance rule in hardware: frames arriving over the Peer-Link are NEVER sent out a healthy vPC member port (preventing duplicate frames/loops). Orphan ports and failed-leg vPCs are the sole exceptions.",
        [
            "Correct — blocks Peer-Link → healthy vPC member forwarding to guarantee loop-free active-active L2.",
            "Incorrect — flooding out vPC member ports would cause instant duplicate frames and L2 loops.",
            "Incorrect — UDP 3200 rides the out-of-band Peer-Keepalive link; the Peer-Link carries CFS sync + orphan/failure data.",
            "Incorrect — the vPC Peer-Link is ALWAYS forwarding (never STP-blocked).",
        ],
        "Cisco Nexus 9000 Series NX-OS Interfaces Configuration Guide — vPC Architecture",
        trap="COMMUNITY KEY TRAP: Candidates frequently confuse the **Peer-Keepalive Link** (UDP 3200, no data) with the **Peer-Link** (high-speed trunk carrying CFS + orphan/failover data).",
        provenance="PUBLIC_WEB_VERIFIED", difficulty=3, tags=["350-601", "dccor", "vpc", "nx-os"],
    ),
    _q(
        "CCNP_Q_102", "T5", "Data Center", "350-601", "MCQ",
        "In a Nexus 9000 **VXLAN BGP EVPN** fabric (`350-601 DCCOR`), which EVPN Route Type advertises host MAC and MAC+IP (`/32`) bindings to eliminate flood-and-learn and enable **ARP Suppression**?",
        [
            "EVPN Route Type 2 (MAC/IP Advertisement Route)",
            "EVPN Route Type 1 (Ethernet Auto-Discovery Route)",
            "EVPN Route Type 3 (Inclusive Multicast Ethernet Tag Route)",
            "EVPN Route Type 5 (IP Prefix Route)",
        ],
        [0],
        "EVPN **Route Type 2** carries host MAC addresses (and optionally `/32` IPv4 or `/128` IPv6 addresses), allowing remote VTEPs to populate MAC/ARP suppression caches proactively via MP-BGP.",
        [
            "Correct — Route Type 2 advertises host MAC and MAC+IP bindings for L2/L3 forwarding and ARP suppression.",
            "Incorrect — Route Type 1 handles ESI mass-withdrawal and aliasing.",
            "Incorrect — Route Type 3 builds the BUM Ingress Replication VTEP list.",
            "Incorrect — Route Type 5 advertises external/inter-subnet IP prefixes (e.g., `/24`).",
        ],
        "RFC 8365 & Cisco Nexus 9000 VXLAN BGP EVPN Configuration Guide (350-601 DCCOR)",
        provenance="OFFICIAL_SAMPLE", difficulty=2, tags=["350-601", "dccor", "vxlan", "evpn"],
    ),
    _q(
        "CCNP_Q_103", "T5", "Data Center", "350-601", "MCQ",
        "Why MUST every leaf switch in a Nexus 9000 **VXLAN BGP EVPN Symmetric IRB** fabric configure an identical `fabric forwarding anycast-gateway-mac` address AND a dedicated **L3 VNI (`associate-vrf`)** per tenant VRF?",
        [
            "The identical Anycast Gateway MAC lets VMs vMotion between leaves without re-ARPing their default gateway, while the L3 VNI routes inter-subnet traffic symmetrically across the VXLAN underlay.",
            "To allow STP to elect a single Root Bridge across the spine layer.",
            "To avoid configuring BGP on the spine switches.",
            "To compress UDP 4789 VXLAN headers down to 8 bytes.",
        ],
        [0],
        "Distributed Anycast Gateway places the exact same SVI IP + virtual MAC on every leaf so moved VMs keep seamless L3 gateway reachability. Symmetric IRB routes from Source L2 VNI → Tenant L3 VNI → Destination L2 VNI, eliminating the need to instantiate every VLAN on every leaf.",
        [
            "Correct — Anycast MAC supports seamless VM mobility; L3 VNI enables scalable Symmetric IRB.",
            "Incorrect — VXLAN fabrics run an L3 routed ECMP underlay with no spine STP.",
            "Incorrect — spines still act as MP-BGP EVPN Route Reflectors.",
            "Incorrect — VXLAN encapsulation remains fixed (~50 bytes overhead).",
        ],
        "Cisco Nexus 9000 VXLAN EVPN Symmetric IRB Design Guide (350-601 DCCOR)",
        provenance="OFFICIAL_SAMPLE", difficulty=3, tags=["350-601", "dccor", "symmetric-irb", "anycast-gw"],
    ),
    _q(
        "CCNP_Q_104", "T5", "Data Center", "350-601", "MCQ",
        "In a Fibre Channel SAN (`350-601 DCCOR`), what is the exact sequential login order when a server HBA (N_Port) powers on and connects to a storage array target through a Cisco MDS switch (F_Port)?",
        [
            "1. `FLOGI` (to Fabric `0xFFFFFE`, obtains 24-bit FCID) → 2. `PLOGI` (to Name Server `0xFFFFFC` & target N_Port) → 3. `PRLI` (SCSI/NVMe upper-layer process login).",
            "1. `PRLI` → 2. `PLOGI` → 3. `FLOGI`.",
            "1. `PLOGI` → 2. `FLOGI` → 3. `FSPF`.",
            "1. `ARP` → 2. `FLOGI` → 3. `BGP`.",
        ],
        [0],
        "Fibre Channel login strictly follows: **FLOGI** (Fabric Login to `0xFFFFFE` to receive 24-bit FCID) → **PLOGI** (Port Login to Name Server `0xFFFFFC` to discover zoned targets, then PLOGI to target) → **PRLI** (Process Login to exchange SCSI/NVMe FCP parameters).",
        [
            "Correct — FLOGI → PLOGI → PRLI is the mandatory FC login sequence.",
            "Incorrect — reverses the sequence.",
            "Incorrect — FLOGI must obtain an FCID before PLOGI can occur; FSPF is the inter-switch routing protocol.",
            "Incorrect — Fibre Channel does not use ARP or BGP.",
        ],
        "ANSI T11 FC-FS & Cisco MDS 9000 NX-OS SAN Configuration Guide (350-601 DCCOR)",
        provenance="OFFICIAL_SAMPLE", difficulty=2, tags=["350-601", "san", "fibre-channel", "flogi"],
    ),
    _q(
        "CCNP_Q_105", "T5", "Data Center", "350-601", "MCQ",
        "An enterprise connects 40 Cisco UCS Fabric Interconnects to a core MDS 9710 SAN fabric without exhausting Fibre Channel Domain IDs. Which feature runs on the **UCS Fabric Interconnect (edge)** vs the **upstream MDS core switch**?",
        [
            "**NPV (N-Port Virtualization)** runs on the UCS Fabric Interconnect; **NPIV (N-Port ID Virtualization)** is enabled on the upstream MDS core switch.",
            "**NPIV** runs on the UCS Fabric Interconnect; **NPV** runs on the upstream MDS core switch.",
            "Both switches run NPV exclusively.",
            "Both switches disable zoning and use FSPF.",
        ],
        [0],
        "**NPV** runs on edge switches (like UCS FIs), eliminating local Domain ID consumption by presenting uplinks as proxy `NP_Ports`. The upstream core SAN switch MUST enable **NPIV** (`feature npiv`) so a single `F_Port` can issue multiple FCIDs to proxied HBAs.",
        [
            "Correct — Edge = NPV (no Domain ID); Core = NPIV (issues multiple FCIDs per F_Port).",
            "Incorrect — reverses edge vs core roles (classic DCCOR trap!).",
            "Incorrect — an NPV switch cannot attach directly to another NPV switch.",
            "Incorrect — zoning and FSPF are still required in the core SAN fabric.",
        ],
        "Cisco UCS & MDS 9000 NPV/NPIV Configuration Guide (350-601 DCCOR)",
        trap="COMMUNITY KEY TRAP: Reversing NPV and NPIV is one of the top DCCOR exam mistakes. Remember: **NPV** = Edge switch (Proxies logins, saves Domain IDs); **NPIV** = Core switch (`feature npiv`, issues multiple FCIDs)!",
        provenance="PUBLIC_WEB_VERIFIED", difficulty=3, tags=["350-601", "san", "npv", "npiv"],
    ),
    _q(
        "CCNP_Q_106", "T5", "Data Center", "350-601", "MCQ",
        "On Cisco Nexus switches (`350-601 DCCOR`), why is **NX-OS Checkpoint & Rollback** valuable during maintenance windows?",
        [
            "`checkpoint <name>` saves a point-in-time running-config snapshot so `rollback running-config checkpoint <name> atomic` atomically restores the switch if a change fails.",
            "It automatically backs up ESXi virtual machine disks.",
            "It upgrades NX-OS EPLD firmware without a reboot.",
            "It disables vPC consistency checks permanently.",
        ],
        [0],
        "NX-OS supports configuration checkpoints (`checkpoint PRE_MAINT`) and atomic rollbacks (`rollback running-config checkpoint PRE_MAINT atomic`), reverting multi-feature edits cleanly in one transaction.",
        [
            "Correct — `checkpoint` + `rollback running-config` provides atomic config recovery.",
            "Incorrect — NX-OS checkpoints save switch configs, not VMware disks.",
            "Incorrect — unrelated to firmware/EPLD upgrades.",
            "Incorrect — does not disable vPC consistency checks.",
        ],
        "Cisco Nexus 9000 System Management Configuration Guide (Rollback & Checkpoints)",
        provenance="BLUEPRINT_SCENARIO", difficulty=2, tags=["350-601", "nx-os", "rollback"],
    ),
    _q(
        "CCNP_Q_107", "T5", "Data Center", "300-610", "MCQ",
        "During a Data Center Design (`300-610 DCID`) review, an architect selects **Cisco OTV / VXLAN EVPN Multi-Site** over stretching raw L2 dark-fiber VLANs between two data centers. What is the primary architectural benefit of **VXLAN EVPN Multi-Site**?",
        [
            "Border Gateways (BGWs) terminate local VXLAN/control-plane domains, suppress cross-site BUM storms, maintain independent failure domains, and keep local Anycast Gateways active at each site.",
            "It merges both data centers into a single Spanning Tree root domain.",
            "It eliminates the need for IP routing between data centers.",
            "It forces all inter-DC traffic through a single active-standby link.",
        ],
        [0],
        "VXLAN EVPN Multi-Site uses **Border Gateways (BGWs)** to isolate local flooding/control-plane faults per site, optimize ingress/egress routing, and interconnect fabrics over a standard IP DCI without stretching STP.",
        [
            "Correct — BGWs isolate failure domains and BUM traffic while preserving scalable L2/L3 DCI.",
            "Incorrect — Multi-Site explicitly avoids stretching STP.",
            "Incorrect — Multi-Site runs over an L3 IP DCI network.",
            "Incorrect — Multi-Site supports active-active Anycast BGWs.",
        ],
        "Cisco VXLAN EVPN Multi-Site Architecture Whitepaper (300-610 DCID)",
        provenance="OFFICIAL_SAMPLE", difficulty=3, tags=["300-610", "dcid", "vxlan-multisite"],
    ),
    _q(
        "CCNP_Q_108", "T5", "Data Center", "300-615", "MCQ",
        "Two Nexus 9000 vPC peer leaves run VXLAN BGP EVPN (`300-615 DCIT`). Servers dual-homed via vPC experience intermittent 50% packet loss and rapid MAC flaps between `10.255.1.1` and `10.255.1.2` on remote leaves. What missing configuration causes this?",
        [
            "Both vPC peers must share an identical **secondary `/32` IP address** (Anycast VTEP IP) on their `nve1` source loopback interface.",
            "The vPC Peer-Keepalive link must be moved onto VLAN 1.",
            "VXLAN UDP port must be changed from 4789 to 4791.",
            "BGP Route Reflectors must be disabled on the spines.",
        ],
        [0],
        "When vPC peers act as VXLAN VTEPs, both switches MUST advertise the EXACT same **secondary IP address** on `loopback1` (the `nve1` source-interface). Without it, remote leaves see the vPC host MAC flipping between two distinct VTEP primary IPs.",
        [
            "Correct — vPC VTEPs require a shared secondary loopback IP (Anycast VTEP).",
            "Incorrect — Peer-Keepalive belongs out-of-band in `vrf management`.",
            "Incorrect — 4789 is VXLAN; 4791 is RoCEv2.",
            "Incorrect — Spine RRs are essential for EVPN scaling.",
        ],
        "Cisco Nexus 9000 VXLAN EVPN with vPC Troubleshooting Guide (300-615 DCIT)",
        trap="COMMUNITY KEY TRAP: Engineers configure unique primary loopbacks on each vPC VTEP and forget the shared **secondary `/32` IP**, causing severe remote-leaf MAC flapping!",
        provenance="PUBLIC_WEB_VERIFIED", difficulty=4, tags=["300-615", "dcit", "vpc", "vxlan"],
    ),
    _q(
        "CCNP_Q_109", "T5", "Data Center", "300-615", "MCQ",
        "On a Nexus 9000 vPC pair (`300-615 DCIT`), the **vPC Peer-Link** goes down while the **vPC Peer-Keepalive** link stays UP. What action does the **vPC Secondary** switch take to prevent split-brain black-holing?",
        [
            "The vPC Secondary immediately suspends all of its local vPC member ports and shuts down its SVIs (except non-vPC orphan ports unless `orphan-port suspend` is configured).",
            "Both switches stay fully active on all vPC member ports.",
            "The vPC Primary shuts down all of its vPC ports and hands control to Secondary.",
            "The switches immediately reboot both supervisors.",
        ],
        [0],
        "When Peer-Link fails and Keepalive confirms the Primary is still alive, the **vPC Secondary** suspends its vPC member ports and SVIs so all dual-homed traffic drains cleanly through the healthy Primary without split-brain drops.",
        [
            "Correct — Secondary suspends vPC ports/SVIs when Peer-Link dies and Primary is reachable via Keepalive.",
            "Incorrect — staying dual-active would black-hole L2/L3 traffic.",
            "Incorrect — Primary stays up; Secondary yields.",
            "Incorrect — no supervisor reboot occurs.",
        ],
        "Cisco Nexus 9000 vPC Best Practices & Failure Scenarios (300-615 DCIT)",
        trap="COMMUNITY KEY TRAP: Candidates often confuse what happens when Peer-Keepalive dies (nothing drops!) vs when Peer-Link dies while Keepalive stays up (Secondary suspends its vPC member ports & SVIs!).",
        provenance="OFFICIAL_SAMPLE", difficulty=3, tags=["300-615", "dcit", "vpc", "failover"],
    ),
    _q(
        "CCNP_Q_110", "T5", "Data Center", "300-620", "MCQ",
        "In **Cisco ACI** (`300-620 DCACI`), an administrator configures Web EPG and App EPG inside the same VRF (`enforced` mode) and same Bridge Domain, yet Web cannot ping App. Why?",
        [
            "Cisco ACI enforces a zero-trust whitelist model between different EPGs by default; a **Contract** (with ICMP/TCP filter) must be Provided by one EPG and Consumed by the other.",
            "Two EPGs can never share the same Bridge Domain.",
            "APIC blocks ICMP across all VRFs permanently.",
            "COOP disables ARP inside a Bridge Domain.",
        ],
        [0],
        "In Cisco ACI (`enforced` VRF, default), intra-EPG communication is allowed, but **inter-EPG** communication is **denied by default** even within the same Bridge Domain until an explicit Provider/Consumer **Contract** permits it.",
        [
            "Correct — inter-EPG traffic requires an explicit Contract in an enforced VRF.",
            "Incorrect — multiple EPGs routinely share a single Bridge Domain.",
            "Incorrect — ICMP works normally once permitted by a Contract filter.",
            "Incorrect — COOP tracks endpoints for spine proxy lookups; it does not block intra-BD ARP.",
        ],
        "Cisco ACI Fundamentals & Policy Model Guide (300-620 DCACI)",
        trap="COMMUNITY KEY TRAP: Network engineers assume hosts in the same subnet/Bridge Domain can always ping each other. In ACI, placing two hosts in DIFFERENT EPGs within the SAME subnet still blocks traffic without a Contract!",
        provenance="PUBLIC_WEB_VERIFIED", difficulty=3, tags=["300-620", "dcaci", "aci", "contracts"],
    ),
    _q(
        "CCNP_Q_111", "T5", "Data Center", "300-620", "MCQ",
        "In Cisco ACI (`300-620 DCACI`), which Access Policy object bridges a **Switch/Interface Policy Group** to a **Physical or VMM Domain** (and its VLAN Pool)?",
        [
            "AAEP (Attachable Access Entity Profile)",
            "Bridge Domain (BD)",
            "Application Profile (AP)",
            "L3Out External EPG",
        ],
        [0],
        "The ACI Access Policy chain is: `VLAN Pool` → `Domain (Phys/VMM/L3)` → **`AAEP`** → `Interface Policy Group` → `Interface Profile` → `Switch Profile`. The AAEP is the glue binding domains to physical/vPC ports.",
        [
            "Correct — AAEP binds Domains (and their VLAN pools) to Interface Policy Groups.",
            "Incorrect — BD is a tenant logical policy object, not an access policy bridge.",
            "Incorrect — Application Profile groups EPGs in tenant policy.",
            "Incorrect — L3Out handles external L3 peering.",
        ],
        "Cisco ACI Access Policies Configuration Guide (300-620 DCACI)",
        provenance="OFFICIAL_SAMPLE", difficulty=2, tags=["300-620", "dcaci", "aaep"],
    ),
    _q(
        "CCNP_Q_112", "T5", "Data Center", "300-620", "MCQ",
        "In Cisco ACI (`300-620 DCACI`), which control-plane protocol updates the **Spine Proxy Database** with every endpoint's MAC/IP-to-Leaf VTEP mapping?",
        [
            "COOP (Council of Oracle Protocol)",
            "LISP",
            "OSPFv3",
            "RSTP",
        ],
        [0],
        "ACI Leaf switches send endpoint MAC/IP announcements to Spine switches using **COOP (Council of Oracle Protocol)** so spines maintain a complete fabric-wide Hardware Proxy table for unknown unicast/L3 lookups.",
        [
            "Correct — COOP syncs Leaf endpoint tables to Spine proxy nodes.",
            "Incorrect — LISP is used in campus SD-Access, not ACI.",
            "Incorrect — ACI underlay runs IS-IS, not OSPFv3.",
            "Incorrect — ACI fabric does not run STP internally.",
        ],
        "Cisco ACI Fabric Architecture Whitepaper (300-620 DCACI)",
        provenance="OFFICIAL_SAMPLE", difficulty=2, tags=["300-620", "dcaci", "coop"],
    ),
    _q(
        "CCNP_Q_113", "T5", "Data Center", "300-630", "MCQ",
        "In **Cisco ACI Multi-Site** (`300-630 DCACIA`), which centralized orchestrator pushes stretched Tenant/VRF/EPG/Contract schemas across independent APIC clusters while each site retains autonomous IS-IS/COOP/MP-BGP control planes?",
        [
            "Nexus Dashboard Orchestrator (NDO, formerly MSO)",
            "Catalyst Center",
            "ISE PAN",
            "SD-WAN Validator (vBond)",
        ],
        [0],
        "**Nexus Dashboard Orchestrator (NDO)** centrally defines cross-site schemas and translates global pcTags/VNIs across autonomous APIC sites interconnected via Spine MP-BGP EVPN over an Inter-Site Network (ISN).",
        [
            "Correct — NDO orchestrates ACI Multi-Site schemas and cross-site policy translation.",
            "Incorrect — Catalyst Center manages enterprise campus/SD-Access.",
            "Incorrect — ISE PAN manages NAC policies.",
            "Incorrect — vBond is Catalyst SD-WAN orchestration.",
        ],
        "Cisco ACI Multi-Site Architecture Whitepaper (300-630 DCACIA)",
        provenance="OFFICIAL_SAMPLE", difficulty=2, tags=["300-630", "dcacia", "ndo", "multi-site"],
    ),
    _q(
        "CCNP_Q_114", "T5", "Data Center", "300-630", "MCQ",
        "In Cisco ACI Advanced (`300-630 DCACIA`), an architect inserts a stateful Active/Standby firewall between Web EPG and App EPG using **Policy-Based Redirect (PBR)** inside a Service Graph. Why is **Symmetric PBR** important when deploying multiple firewall nodes?",
        [
            "It hashes both forward and reverse traffic flows onto the EXACT same firewall node so stateful TCP inspection does not drop asymmetric return packets.",
            "It disables health tracking (`IP SLA`) on the firewall cluster.",
            "It converts the firewall into a Layer 2 hub.",
            "It forces all traffic to bypass the APIC contract entirely.",
        ],
        [0],
        "ACI **Symmetric PBR** computes a symmetric hash on `(SrcIP, DstIP, Proto, Ports)` so both client→server and server→client legs hit the exact same stateful firewall node, preventing asymmetric TCP drops.",
        [
            "Correct — guarantees forward and return flows hit the same stateful firewall node.",
            "Incorrect — PBR actively relies on IP SLA / BFD health tracking to bypass failed firewall nodes.",
            "Incorrect — firewalls remain L3/L4 stateful inspection nodes.",
            "Incorrect — Service Graphs are triggered directly by ACI Contracts.",
        ],
        "Cisco ACI Policy-Based Redirect (PBR) Design Guide (300-630 DCACIA)",
        provenance="BLUEPRINT_SCENARIO", difficulty=3, tags=["300-630", "dcacia", "pbr", "service-graph"],
    ),
    _q(
        "CCNP_Q_115", "T5", "Data Center", "300-640", "MCQ",
        "In **Cisco 300-640 DCAI** (GA February 2026 — Implementing AI Solutions on Cisco Data Center Infrastructure), which transport protocol and UDP port carry **RoCEv2** GPU collective training traffic across an L3 Ethernet Clos fabric?",
        [
            "RDMA over Converged Ethernet v2 over **IP/UDP port 4791**",
            "VXLAN over UDP port 4789",
            "FCoE over raw Layer 2 EtherType `0x8906`",
            "iSCSI over TCP port 3260",
        ],
        [0],
        "**RoCEv2** (InfiniBand Trade Association Annex A17) encapsulates InfiniBand RDMA transport headers inside standard IPv4/IPv6 + **UDP destination port 4791**, making lossless RDMA routable across L3 Spine-Leaf AI fabrics.",
        [
            "Correct — RoCEv2 rides over L3 IP + UDP port 4791.",
            "Incorrect — UDP 4789 is VXLAN.",
            "Incorrect — `0x8906` is L2-only FCoE (and legacy RoCEv1 used L2 `0x8915`, which is non-routable).",
            "Incorrect — TCP 3260 is iSCSI storage, not GPU RDMA.",
        ],
        "IBTA RoCEv2 Annex A17 & Cisco 300-640 DCAI AI/ML Ethernet Fabric Design Guide (Feb 2026)",
        trap="COMMUNITY KEY TRAP: Confusing RoCEv2 (UDP **4791**, L3 routable) with VXLAN (UDP **4789**) or non-routable L2 RoCEv1 (`0x8915`) is a frequent DCAI exam pitfall!",
        provenance="PUBLIC_WEB_VERIFIED", difficulty=3, tags=["300-640", "dcai", "rocev2", "delta-2026"],
    ),
    _q(
        "CCNP_Q_116", "T5", "Data Center", "300-640", "MCQ",
        "In a Nexus 9000 lossless RoCEv2 AI Fabric (`300-640 DCAI`), how MUST **WRED ECN marking thresholds** be tuned relative to **IEEE 802.1Qbb PFC XOFF thresholds**?",
        [
            "ECN `min/max` thresholds MUST be set **LOWER** than the PFC `XOFF` buffer threshold so DCQCN slows the GPU sender proactively before hop-by-hop PFC pauses are forced to trigger.",
            "PFC `XOFF` must trigger well BEFORE ECN marking so links pause immediately on minor bursts.",
            "ECN should be disabled completely whenever PFC is enabled.",
            "ECN drops packets randomly to force RoCEv2 go-back-N recovery.",
        ],
        [0],
        "In **DCQCN**, ECN is the primary proactive rate-control signal (receiver sends CNP to throttle sender); PFC is strictly the emergency safety net against micro-burst tail drops. Therefore `ECN min < ECN max < PFC XOFF` is mandatory.",
        [
            "Correct — ECN marks CE first to engage DCQCN CNP throttling before PFC XOFF pauses the link.",
            "Incorrect — triggering PFC before ECN bypasses DCQCN and induces head-of-line blocking / pause storms.",
            "Incorrect — running PFC without ECN causes severe pause propagation across the spine-leaf fabric.",
            "Incorrect — ECN **marks** CE (`11`) instead of dropping packets; dropping packets devastates RoCEv2 throughput.",
        ],
        "Cisco 300-640 DCAI Nexus 9000 RoCEv2 QoS, PFC & ECN Tuning Guide (2026)",
        trap="COMMUNITY KEY TRAP: Many engineers disable ECN thinking 'PFC already guarantees zero loss'. Without ECN firing BEFORE PFC XOFF, DCQCN never throttles GPU senders and pause storms cripple job completion time!",
        provenance="PUBLIC_WEB_VERIFIED", difficulty=4, tags=["300-640", "dcai", "pfc", "ecn", "dcqcn"],
    ),
    _q(
        "CCNP_Q_117", "T5", "Data Center", "300-640", "MCQ",
        "During an LLM distributed training run on a Cisco AI POD (`300-640 DCAI`), a congested Nexus 9000 leaf marks the IP header ECN bits to `11` (**CE — Congestion Experienced**) on a RoCEv2 packet. Under **DCQCN**, which component takes immediate action upon seeing CE?",
        [
            "The **destination (receiver) RoCEv2 NIC** generates a **Congestion Notification Packet (CNP)** back to the sender NIC to smoothly reduce its injection rate.",
            "The Nexus leaf switch drops the packet and sends an ICMP Source Quench.",
            "The APIC controller reboots the spine switch.",
            "The sender NIC increases its transmission rate by 2×.",
        ],
        [0],
        "DCQCN is a three-party closed loop: (1) Congested **Switch** marks IP ECN `11` (CE); (2) **Receiver NIC** sees CE and sends a **CNP** (RoCEv2 BTH opcode `0x81`, typically DSCP 48 / high priority) back to the sender; (3) **Sender NIC** reduces rate and gradually ramps back up.",
        [
            "Correct — Receiver NIC detects CE and transmits a CNP back to the Sender NIC.",
            "Incorrect — ECN marks rather than drops; ICMP Source Quench is deprecated.",
            "Incorrect — switches never reboot on ECN marking.",
            "Incorrect — Sender reduces, not increases, rate upon receiving a CNP.",
        ],
        "Cisco 300-640 DCAI — DCQCN Closed-Loop Congestion Control Guide",
        provenance="OFFICIAL_SAMPLE", difficulty=3, tags=["300-640", "dcai", "dcqcn", "cnp"],
    ),
    _q(
        "CCNP_Q_118", "T5", "Data Center", "300-640", "MCQ",
        "A faulty GPU server NIC in a 256-GPU AI fabric (`300-640 DCAI`) gets wedged and transmits an endless flood of IEEE 802.1Qbb **PFC PAUSE** frames on CoS 3, causing upstream spine links to stall and halting unrelated training jobs. Which Nexus NX-OS feature automatically isolates this **PFC deadlock / pause storm**?",
        [
            "**PFC Watchdog** (`priority-flow-control watch-dog-interval`), which detects a continuously paused queue beyond the watchdog timer and drops stalled frames on that port to break the deadlock.",
            "Spanning Tree BPDU Guard.",
            "DHCP Snooping.",
            "ARP Suppression.",
        ],
        [0],
        "**PFC Watchdog** monitors every lossless queue for abnormally sustained PAUSE conditions. Once the watchdog timer expires, NX-OS temporarily disables PFC response and drops stalled packets on the wedged queue so the pause storm cannot spread across the fabric.",
        [
            "Correct — PFC Watchdog breaks PFC pause storms and deadlocks automatically.",
            "Incorrect — BPDU Guard handles STP L2 BPDUs, not PFC pause storms.",
            "Incorrect — DHCP Snooping is unrelated to lossless RoCEv2 queues.",
            "Incorrect — ARP Suppression reduces ARP broadcasts, not PFC deadlocks.",
        ],
        "Cisco Nexus 9000 NX-OS Quality of Service Guide — PFC Watchdog (300-640 DCAI)",
        provenance="OFFICIAL_SAMPLE", difficulty=3, tags=["300-640", "dcai", "pfc-watchdog"],
    ),
    _q(
        "CCNP_Q_119", "T5", "Data Center", "300-640", "MCQ",
        "Why does Cisco's **300-640 DCAI** reference architecture recommend a **Rail-Optimized Clos topology** paired with **Dynamic Load Balancing (DLB)** for multi-node GPU training clusters?",
        [
            "Connecting GPU `k` of every server to Rail `k` leaf keeps intra-rail NCCL collectives single-hop, while DLB dynamically steers long-lived high-bandwidth **elephant flows** across spine uplinks to eliminate static 5-tuple ECMP hash polarization.",
            "It forces all 8 GPUs per server through a single 10 GbE uplink.",
            "It disables ECMP so only one spine switch carries traffic.",
            "It replaces Ethernet completely with Token Ring.",
        ],
        [0],
        "AI collective workloads (NCCL All-Reduce / All-to-All) produce low-entropy **elephant flows** that suffer severe hash collisions under static 5-tuple ECMP. Rail-optimized wiring keeps same-index GPU traffic 1-hop local, and **DLB / flowlet switching** balances spine congestion dynamically.",
        [
            "Correct — Rail-Optimized Clos + DLB solve single-hop collective locality and ECMP elephant-flow polarization.",
            "Incorrect — AI GPU nodes use dedicated 400G/800G NICs per GPU, never a single 10G uplink.",
            "Incorrect — AI fabrics maximize full multi-spine bisection bandwidth via DLB/ECMP.",
            "Incorrect — modern AI Ethernet fabrics run 400G/800G IEEE 802.3 Ethernet.",
        ],
        "Cisco 300-640 DCAI — AI/ML Rail-Optimized Fabric & Load Balancing Design Guide (2026)",
        provenance="OFFICIAL_SAMPLE", difficulty=3, tags=["300-640", "dcai", "rail-optimized", "dlb"],
    ),
    _q(
        "CCNP_Q_120", "T5", "Data Center", "300-640", "MCQ",
        "Why is end-to-end **Jumbo MTU (`9216` on Nexus switches, `9000` on GPU NICs)** critical in a `300-640 DCAI` RoCEv2 fabric?",
        [
            "RoCEv2 transfers 4096-byte (4 KB) RDMA payload messages; standard 1500-byte MTU forces fragmentation or drops RDMA performance dramatically by inflating header/packet-rate overhead.",
            "RoCEv2 cannot use IPv4 headers unless MTU is 9216.",
            "PFC frames are 8000 bytes long.",
            "Jumbo MTU eliminates the need for ECN.",
        ],
        [0],
        "InfiniBand/RoCEv2 optimal RDMA MTU is **4096 bytes** (plus IP/UDP/BTH/ICRC headers ≈ 4150 bytes). Standard 1500-byte Ethernet forces dropping down to 1024-byte RDMA payloads, quadrupling packet rate and hurting GPU collective efficiency.",
        [
            "Correct — supports full 4 KB RoCEv2 RDMA payload MTU without header/packet-rate penalty.",
            "Incorrect — RoCEv2 works over IPv4/IPv6 at lower MTUs, just with severe efficiency loss.",
            "Incorrect — IEEE 802.1Qbb PFC pause frames are tiny 64-byte L2 control frames.",
            "Incorrect — ECN/DCQCN is still required alongside jumbo frames.",
        ],
        "Cisco 300-640 DCAI Nexus 9000 AI Fabric Deployment Guide",
        provenance="BLUEPRINT_SCENARIO", difficulty=3, tags=["300-640", "dcai", "mtu", "rocev2"],
    ),
    _q(
        "CCNP_Q_121", "T5", "Data Center", "300-640", "MULTI_SELECT",
        "In a Cisco AI POD (`300-640 DCAI`), an architect separates the **GPU Backend Fabric** from the **Frontend Management/Storage Network**. Which TWO traffic types belong on the dedicated lossless **GPU Backend Fabric**? (Choose two.)",
        [
            "GPU-to-GPU NCCL All-Reduce / All-to-All collective gradients over RoCEv2",
            "High-speed GPUDirect Storage / RDMA checkpoint bursts (when converged on RDMA backend)",
            "SSH / IPMI out-of-band BMC management",
            "Corporate employee web browsing & DNS",
            "NTP & SNMP polling",
        ],
        [0, 1],
        "AI POD architectures strictly isolate the lossless 400G/800G **Backend Fabric** for GPU-to-GPU collective RoCEv2 training (and optional RDMA storage/checkpointing) away from noisy frontend management, IPMI, and corporate traffic.",
        [
            "Correct — GPU-to-GPU collective training traffic is the primary Backend Fabric workload.",
            "Correct — GPUDirect RDMA storage/checkpoint traffic leverages the lossless RDMA fabric.",
            "Incorrect — SSH/IPMI belongs on the Out-of-Band Management network.",
            "Incorrect — corporate user traffic never touches the GPU Backend Fabric.",
            "Incorrect — NTP/SNMP runs on the Management/Frontend network.",
        ],
        "Cisco AI POD Reference Architecture & 300-640 DCAI Blueprint (Feb 2026)",
        provenance="OFFICIAL_SAMPLE", difficulty=2, tags=["300-640", "dcai", "ai-pod"],
    ),
    _q(
        "CCNP_Q_122", "T5", "Data Center", "300-640", "MCQ",
        "Which Cisco management and assurance platform provides real-time **AI Fabric Telemetry** (`300-640 DCAI`)—correlating switch buffer microbursts, PFC pause counts, ECN CE markings, and optical Pre-FEC BER anomalies across Nexus 9000 AI switches?",
        [
            "Cisco Nexus Dashboard (NDFC + Nexus Dashboard Insights)",
            "Cisco Expressway-E",
            "Cisco Secure Email Gateway",
            "Cisco Prime Infrastructure 3.10",
        ],
        [0],
        "**Cisco Nexus Dashboard** (combining Nexus Dashboard Fabric Controller for Day-0/1 automation + **Nexus Dashboard Insights** for Day-2 hardware-telemetry flow/PFC/ECN/microburst/optical analytics) is Cisco's core AI Fabric operations platform.",
        [
            "Correct — Nexus Dashboard (NDFC + NDI) automates and assures Nexus AI Fabrics.",
            "Incorrect — Expressway-E is a Collaboration edge traversal server.",
            "Incorrect — ESA is Email Security.",
            "Incorrect — Prime Infrastructure is legacy campus NMS, not Nexus AI Fabric telemetry.",
        ],
        "Cisco Nexus Dashboard Insights for AI/ML Fabrics Guide (300-640 DCAI)",
        provenance="OFFICIAL_SAMPLE", difficulty=2, tags=["300-640", "dcai", "nexus-dashboard"],
    ),
    _q(
        "CCNP_Q_123", "T5", "Data Center", "350-601", "MCQ",
        "On a Cisco **UCS X-Series** platform managed by **Cisco Intersight** (`350-601 DCCOR`), what does a **Server Profile** abstract away from physical compute blades?",
        [
            "Server identity (UUID, MAC/WWN pools), vNIC/vHBA policies, BIOS tuning, and firmware versions—allowing stateless migration to a spare blade in minutes.",
            "Physical AC power cables only.",
            "Layer 3 BGP routing tables on the Internet edge.",
            "Wireless 6 GHz AFC channel assignments.",
        ],
        [0],
        "UCS **Server Profiles** decouple hardware identity (UUID, MACs, WWNN/WWPNs) and BIOS/vNIC/firmware policies from physical silicon so workloads re-associate onto a replacement blade cleanly.",
        [
            "Correct — delivers stateless compute abstraction and rapid hardware replacement.",
            "Incorrect — Server Profiles manage logical identity/policies, not physical AC cables.",
            "Incorrect — BGP edge routing is unrelated to UCS Server Profiles.",
            "Incorrect — 6 GHz AFC is wireless, not UCS compute.",
        ],
        "Cisco Intersight & UCS X-Series Architecture Guide (350-601 DCCOR)",
        provenance="OFFICIAL_SAMPLE", difficulty=2, tags=["350-601", "dccor", "ucs", "intersight"],
    ),
    _q(
        "CCNP_Q_124", "T5", "Data Center", "300-635", "MCQ",
        "A Data Center automation engineer (`300-635 DCNAUTO`) writes a Terraform configuration using the `CiscoDevNet/ndfc` provider to deploy VXLAN networks across 64 Nexus 9000 leaves. Why is driving **Nexus Dashboard Fabric Controller (NDFC)** APIs preferred over pushing raw SSH CLI to all 64 switches individually?",
        [
            "NDFC validates intent, allocates VNIs/loopbacks/RDs from central pools, calculates compliant diffs, and deploys atomically with continuous drift remediation.",
            "NDFC removes the need for Nexus switches to run NX-OS.",
            "NDFC only accepts Telnet port 23 connections.",
            "Terraform cannot call REST APIs.",
        ],
        [0],
        "Driving the controller (NDFC) via Terraform/Ansible treats the entire VXLAN fabric as a single intent-driven domain—handling resource pools, best-practice templates, and continuous configuration compliance.",
        [
            "Correct — centralized resource allocation, validation, and fabric-wide compliance.",
            "Incorrect — switches still run NX-OS managed by NDFC.",
            "Incorrect — NDFC uses secure HTTPS REST APIs.",
            "Incorrect — Terraform providers communicate natively over HTTPS REST APIs.",
        ],
        "Cisco Nexus Dashboard Fabric Controller (NDFC) Automation Guide (300-635 DCNAUTO)",
        provenance="BLUEPRINT_SCENARIO", difficulty=2, tags=["300-635", "dcnauto", "ndfc", "terraform"],
    ),

    # ===================== T6 SERVICE PROVIDER (16 Questions) =====================
    _q(
        "CCNP_Q_125", "T6", "Service Provider", "350-501", "MCQ",
        "An engineer configures an eBGP neighbor on a **Cisco IOS-XR** PE router (`350-501 SPCOR`). `show bgp ipv4 unicast summary` shows the session is `Established`, yet `0` routes are received and `0` routes are advertised despite valid networks on both sides. Why?",
        [
            "Cisco IOS-XR enforces RFC 8212 default-deny on all eBGP neighbors until explicit inbound AND outbound `route-policy` statements are attached.",
            "IOS-XR requires `no auto-summary` before any BGP prefix is exchanged.",
            "eBGP is unsupported in IOS-XR default VRF.",
            "The engineer forgot `write memory`.",
        ],
        [0],
        "Unlike IOS-XE/NX-OS, **IOS-XR** blocks 100% of inbound and outbound prefixes on eBGP peers by default until you explicitly apply `route-policy <name> in` and `route-policy <name> out` under the neighbor's address-family.",
        [
            "Correct — IOS-XR mandates explicit inbound/outbound RPL on every eBGP peer.",
            "Incorrect — IOS-XR does not perform legacy classful BGP auto-summary.",
            "Incorrect — eBGP runs natively in both global and VRF contexts on IOS-XR.",
            "Incorrect — IOS-XR uses `commit` (not `write memory`), and missing RPL—not saving—causes zero-prefix Established sessions.",
        ],
        "RFC 8212 & Cisco IOS-XR BGP Configuration Guide (350-501 SPCOR)",
        trap="COMMUNITY KEY TRAP: IOS-XE veterans see an `Established` eBGP session with `0` prefixes on IOS-XR and hunt for ACLs/filters, forgetting IOS-XR's mandatory explicit `route-policy` requirement!",
        provenance="PUBLIC_WEB_VERIFIED", difficulty=3, tags=["350-501", "spcor", "ios-xr", "rpl", "ebgp"],
    ),
    _q(
        "CCNP_Q_126", "T6", "Service Provider", "350-501", "MCQ",
        "In a Service Provider core running **IS-IS Segment Routing (SR-MPLS)** (`350-501 SPCOR`) with Cisco's default SRGB (`16000–23999`), PE-4 advertises `Loopback0` with `prefix-sid index 25`. What MPLS label do all core P routers program in their LFIB for PE-4?",
        [
            "Label `16025`",
            "Label `25`",
            "Label `23974`",
            "A random dynamic LDP label above `24000`",
        ],
        [0],
        "SR-MPLS computes the global label as `SRGB_base + Prefix-SID_index`. With Cisco's default SRGB `16000–23999` and `index 25`, every router computes `16000 + 25 = 16025`—eliminating LDP entirely!",
        [
            "Correct — `16000 + 25 = 16025` globally across the SR domain.",
            "Incorrect — `25` is the index, not the wire MPLS label (labels 0–15 are reserved).",
            "Incorrect — index is added to the base (`16000`), not subtracted from the top.",
            "Incorrect — dynamic per-hop labels are LDP's legacy behavior; SR-MPLS uses deterministic global SIDs.",
        ],
        "RFC 8660 (SR-MPLS) & Cisco IOS-XR Segment Routing Configuration Guide (350-501 SPCOR)",
        provenance="OFFICIAL_SAMPLE", difficulty=2, tags=["350-501", "spcor", "sr-mpls", "srgb"],
    ),
    _q(
        "CCNP_Q_127", "T6", "Service Provider", "350-501", "MCQ",
        "Why does **TI-LFA (Topology-Independent Loop-Free Alternate)** outperform classic LFA and Remote LFA in Service Provider Segment Routing networks (`350-501 SPCOR`)?",
        [
            "TI-LFA guarantees **100% topological coverage (<50 ms FRR)** along the exact **post-convergence shortest path** by pushing a short repair list of Segment Routing SIDs—avoiding post-convergence micro-loops and suboptimal backup links.",
            "TI-LFA requires building full-mesh RSVP-TE tunnels between every pair of routers.",
            "TI-LFA works only on OSPF Area 0 broadcast links.",
            "TI-LFA increases convergence time to 30 seconds for stability.",
        ],
        [0],
        "Classic LFA fails in ring/asymmetric topologies and may forward over congested non-optimal links until IGP converges. **TI-LFA** uses SR Prefix/Adjacency SIDs to steer packets immediately onto the **post-convergence path** in <50 ms for any topology.",
        [
            "Correct — 100% topology coverage + guaranteed post-convergence path in <50 ms.",
            "Incorrect — TI-LFA eliminates RSVP-TE state completely.",
            "Incorrect — TI-LFA runs on both IS-IS and OSPF across any topology.",
            "Incorrect — TI-LFA provides sub-50 ms Fast Reroute.",
        ],
        "IETF draft-ietf-rtgwg-segment-routing-ti-lfa & Cisco IOS-XR SR Configuration Guide",
        provenance="OFFICIAL_SAMPLE", difficulty=3, tags=["350-501", "spcor", "ti-lfa", "frr"],
    ),
    _q(
        "CCNP_Q_128", "T6", "Service Provider", "350-501", "MCQ",
        "An engineer enables `segment-routing mpls` under `router isis CORE` on IOS-XR (`350-501 SPCOR`), but IS-IS fails to advertise Prefix-SID TLVs. Which required IS-IS configuration command is missing?",
        [
            "`metric-style wide` under `address-family ipv4 unicast`",
            "`is-type level-1-only`",
            "`mpls ldp autoconfig`",
            "`passive-interface default`",
        ],
        [0],
        "Narrow IS-IS metrics (legacy RFC 1195) cannot carry extended Sub-TLVs such as Segment Routing Prefix-SID/Adj-SID or Traffic Engineering attributes. **`metric-style wide`** (RFC 5305) is strictly required.",
        [
            "Correct — `metric-style wide` enables Extended IS/IP Reachability TLVs required for SR-MPLS.",
            "Incorrect — SR works on Level-1, Level-2, and L1/L2.",
            "Incorrect — Segment Routing replaces LDP rather than requiring LDP autoconfig.",
            "Incorrect — making all interfaces passive breaks IS-IS adjacencies.",
        ],
        "RFC 8667 (IS-IS Extensions for Segment Routing) & Cisco IOS-XR IS-IS Guide",
        trap="COMMUNITY KEY TRAP: Forgetting `metric-style wide` in IS-IS is the #1 reason SR-MPLS / MPLS-TE TLVs silently fail to advertise in SPCOR/SPRI labs!",
        provenance="PUBLIC_WEB_VERIFIED", difficulty=3, tags=["350-501", "spcor", "isis", "metric-style-wide"],
    ),
    _q(
        "CCNP_Q_129", "T6", "Service Provider", "350-501", "MCQ",
        "In **SRv6 with Micro-SID (uSID)** (`350-501 SPCOR` / `300-540 SPCNI`), how does the network steer traffic through a 5-hop traffic-engineered path across an IPv6 core?",
        [
            "By encoding a sequence of compact 16-bit micro-SIDs inside a single 128-bit IPv6 Destination Address (and SRH only if >6 SIDs), shifting the next uSID into place at each hop with zero MPLS label stack.",
            "By encapsulating IPv6 packets inside 5 nested MPLS LDP headers.",
            "By deploying GRE tunnels between every pair of core routers.",
            "By rewriting TCP source ports on every router.",
        ],
        [0],
        "**SRv6 uSID** compresses up to six 16-bit micro-SID instructions inside one 128-bit IPv6 destination address (`Locator:uSID1:uSID2:...`), eliminating the MPLS data plane while staying natively routable over IPv6.",
        [
            "Correct — packs up to six 16-bit uSIDs into a single 128-bit IPv6 address with zero MPLS header.",
            "Incorrect — SRv6 eliminates MPLS completely.",
            "Incorrect — SRv6 requires no GRE tunnel mesh.",
            "Incorrect — SRv6 operates at the IPv6 network layer, not TCP ports.",
        ],
        "RFC 8986 (SRv6 Network Programming) & Cisco IOS-XR SRv6 uSID Guide",
        provenance="OFFICIAL_SAMPLE", difficulty=4, tags=["350-501", "srv6", "usid"],
    ),
    _q(
        "CCNP_Q_130", "T6", "Service Provider", "350-501", "MCQ",
        "An IOS-XR engineer edits a core router's BGP policy remotely over SSH and wants guaranteed automatic recovery if the commit breaks management connectivity. Which command applies the change with a 90-second automatic rollback timer?",
        [
            "`commit confirmed 90`",
            "`copy running-config startup-config timeout 90`",
            "`reload in 90`",
            "`rollback configuration last 90`",
        ],
        [0],
        "IOS-XR's native **`commit confirmed 90`** activates the target configuration and automatically rolls back to the prior commit state if a second confirming `commit` is not entered within 90 seconds—without rebooting the router!",
        [
            "Correct — `commit confirmed 90` auto-reverts cleanly in 90s unless confirmed.",
            "Incorrect — IOS-XR does not use `copy run start` to apply configs.",
            "Incorrect — `reload in` is an IOS-XE reboot hack, not IOS-XR's zero-downtime commit rollback.",
            "Incorrect — `rollback configuration last 90` would roll back the last 90 commits!",
        ],
        "Cisco IOS-XR System Management Command Reference (`commit confirmed`)",
        provenance="OFFICIAL_SAMPLE", difficulty=2, tags=["350-501", "ios-xr", "commit-confirmed"],
    ),
    _q(
        "CCNP_Q_131", "T6", "Service Provider", "350-501", "MCQ",
        "In **IS-IS** (`350-501 SPCOR`), given the NET address `49.0002.1921.6800.1005.00`, what do `49.0002`, `1921.6800.1005`, and `00` represent respectively?",
        [
            "Area ID (`49.0002`), 6-byte System ID (`1921.6800.1005`), and NSEL (`00`, always 00 for a router NET).",
            "AS Number, IPv6 Prefix, and Mask Length.",
            "VLAN ID, MAC Address, and CoS.",
            "SRGB Base, Prefix-SID, and VRF ID.",
        ],
        [0],
        "An IS-IS NET consists of: **AFI + Area ID** (`49` = private local AFI, `0002` = Area), a fixed **6-byte System ID** (must be unique per router), and a 1-byte **NSEL** (`00` for an ISO network entity title).",
        [
            "Correct — Area ID (`49.0002`), System ID (`1921.6800.1005`), NSEL (`00`).",
            "Incorrect — IS-IS NETs are CLNS addresses, not BGP/IPv6.",
            "Incorrect — unrelated to VLANs or CoS.",
            "Incorrect — unrelated to SRGB or VRFs.",
        ],
        "ISO/IEC 10589 & Cisco IOS-XR IS-IS Configuration Guide (350-501 SPCOR)",
        provenance="OFFICIAL_SAMPLE", difficulty=2, tags=["350-501", "isis", "net"],
    ),
    _q(
        "CCNP_Q_132", "T6", "Service Provider", "350-501", "MCQ",
        "What does **BGP FlowSpec (RFC 8955)** enable a Service Provider (`350-501 SPCOR` / `300-510 SPRI`) to push dynamically across edge peering routers during a volumetric UDP amplification DDoS attack?",
        [
            "Granular multi-tuple L3/L4 filter rules (src/dst IP, protocol, ports, packet length) with actions (drop, rate-limit, redirect-to-VRF scrubbing) distributed via MP-BGP.",
            "Full-mesh IPsec encryption keys between customer routers.",
            "Automatic OSPF area renumbering.",
            "Dynamic 6 GHz Wi-Fi channel changes.",
        ],
        [0],
        "Unlike coarse RTBH (which black-holes an entire victim `/32`), **BGP FlowSpec** advertises surgical L3/L4 match+action rules (e.g., drop/police UDP src port 123 > 500B to victim) across all edge routers via MP-BGP.",
        [
            "Correct — distributes surgical DDoS mitigation filters/policers/redirects via MP-BGP.",
            "Incorrect — FlowSpec is DDoS filtering, not IPsec key distribution.",
            "Incorrect — unrelated to OSPF.",
            "Incorrect — unrelated to Wi-Fi.",
        ],
        "RFC 8955 (BGP FlowSpec) & Cisco IOS-XR BGP FlowSpec Guide",
        provenance="OFFICIAL_SAMPLE", difficulty=3, tags=["350-501", "300-510", "bgp-flowspec", "ddos"],
    ),
    _q(
        "CCNP_Q_133", "T6", "Service Provider", "300-510", "MCQ",
        "In **BGP Prefix-Independent Convergence (BGP PIC Edge)** (`300-510 SPRI`), how does an egress PE achieve sub-second failover for 500,000 BGP prefixes when a primary CE link fails?",
        [
            "By building a hierarchical FIB where all 500,000 prefixes point to a shared next-hop pointer and pre-installing a backup path—updating ONE pointer on failure instead of rewriting 500,000 RIB/FIB entries.",
            "By reducing BGP keepalive timers to 1 millisecond.",
            "By advertising every prefix inside IS-IS Level-2.",
            "By disabling CEF hardware switching.",
        ],
        [0],
        "**BGP PIC** decouples convergence time from prefix scale using a hierarchical FIB indirection layer plus pre-computed backup paths (`additional-paths` / `backup-path`), achieving sub-second failover regardless of table size.",
        [
            "Correct — hierarchical FIB pointer update + pre-installed backup path gives prefix-independent convergence.",
            "Incorrect — BGP keepalive timers cannot rewrite 500k flat FIB entries in milliseconds.",
            "Incorrect — redistributing 500k BGP prefixes into IS-IS would crash the IGP.",
            "Incorrect — BGP PIC relies directly on hierarchical CEF/FIB.",
        ],
        "Cisco IOS-XR BGP PIC Edge & Core Architecture Guide (300-510 SPRI)",
        provenance="OFFICIAL_SAMPLE", difficulty=4, tags=["300-510", "spri", "bgp-pic"],
    ),
    _q(
        "CCNP_Q_134", "T6", "Service Provider", "300-510", "MCQ",
        "A Service Provider deploys **RPKI (Resource Public Key Infrastructure, RFC 6811)** Route Origin Validation (ROV) on its IOS-XR internet border routers (`300-510 SPRI`). What are the three RPKI validation states assigned to received eBGP prefixes?",
        [
            "`Valid` (matches ROA origin ASN & max-length), `Invalid` (conflicts with an existing ROA — drop!), and `NotFound` (no ROA covers the prefix).",
            "`Trusted`, `Untrusted`, and `Quarantined`.",
            "`Primary`, `Backup`, and `Feasible`.",
            "`Signed`, `Expired`, and `Revoked`.",
        ],
        [0],
        "Using RPKI-to-Router (RTR) protocol to fetch ROAs from a validator, IOS-XR marks prefixes `Valid`, `Invalid` (hijack/wrong origin ASN or too-specific length — dropped via RPL), or `NotFound` (no ROA published yet).",
        [
            "Correct — RFC 6811 defines exactly `Valid`, `Invalid`, and `NotFound`.",
            "Incorrect — not RFC 6811 RPKI ROV states.",
            "Incorrect — routing path terms, not RPKI states.",
            "Incorrect — certificate status terms, not BGP ROV states.",
        ],
        "RFC 6811 (BGP Prefix Origin Validation) & Cisco IOS-XR RPKI Guide (300-510 SPRI)",
        provenance="OFFICIAL_SAMPLE", difficulty=3, tags=["300-510", "spri", "rpki", "rov"],
    ),
    _q(
        "CCNP_Q_135", "T6", "Service Provider", "300-510", "MCQ",
        "Under **Segment Routing Traffic Engineering (SR-TE)** (`300-510 SPRI`), how does **Automated Steering (On-Demand Next-Hop / ODN)** steer BGP VPN traffic for a low-latency customer SLA onto an SR-TE policy automatically?",
        [
            "Egress PE tags BGP routes with a **BGP Color Extended Community** (e.g., `color:0:100`); ingress PE matches `(Color, Next-Hop)` to dynamically instantiate and steer traffic onto the corresponding low-latency SR-TE policy.",
            "Operators manually type static host routes for every customer prefix on every P router.",
            "OSPF sets the IP TTL to 100.",
            "LDP negotiates RSVP-TE bandwidth reservations hop-by-hop.",
        ],
        [0],
        "**SR-TE ODN + Automated Steering** matches a BGP **Color Extended Community** + BGP Next-Hop to dynamically spin up an SR-TE policy (computed via IGP Flex-Algo or SR-PCE) with zero per-prefix static configuration.",
        [
            "Correct — BGP Color Extended Community + Next-Hop triggers ODN SR-TE Automated Steering.",
            "Incorrect — SR-TE requires zero state on P routers and zero static per-prefix routes.",
            "Incorrect — TTL is unrelated to SR-TE steering.",
            "Incorrect — SR-TE replaces RSVP-TE and LDP.",
        ],
        "RFC 9256 (SR Policy Architecture) & Cisco IOS-XR SR-TE ODN Guide (300-510 SPRI)",
        provenance="OFFICIAL_SAMPLE", difficulty=4, tags=["300-510", "spri", "sr-te", "odn"],
    ),
    _q(
        "CCNP_Q_136", "T6", "Service Provider", "300-515", "MCQ",
        "In **MPLS L3VPN (RFC 4364)** (`300-515 SPVI`), two separate enterprise customers both use `10.1.1.0/24` internally. What is the exact distinct function of the **Route Distinguisher (RD)** vs the **Route Target (RT)**?",
        [
            "The 64-bit **RD** makes overlapping IPv4 prefixes unique as 96-bit VPNv4 routes in MP-BGP; the 64-bit **RT** extended community controls which VRFs export and import those VPNv4 routes.",
            "The **RT** makes overlapping IPv4 prefixes unique; the **RD** controls VRF import/export policy.",
            "Both RD and RT are pushed as MPLS labels in the data-plane header.",
            "RD is used only for IPv6, while RT is used only for IPv4.",
        ],
        [0],
        "Classic SPVI fundamental: **RD = Uniqueness** (creates `RD:IPv4` 96-bit VPNv4 NLRI), **RT = Policy/Topology** (controls VRF import/export for full-mesh, hub-and-spoke, or extranet sharing). Neither RD nor RT ever appears in the MPLS data-plane packet!",
        [
            "Correct — RD ensures prefix uniqueness; RT controls VRF import/export policy.",
            "Incorrect — swaps RD and RT functions (classic exam trap!).",
            "Incorrect — RD and RT exist strictly in the MP-BGP control plane, never in MPLS data-plane labels.",
            "Incorrect — both apply to VPNv4 and VPNv6.",
        ],
        "RFC 4364 (BGP/MPLS IP VPNs) & Cisco IOS-XR MPLS L3VPN Guide (300-515 SPVI)",
        trap="COMMUNITY KEY TRAP: Many candidates swap RD and RT or think the RD determines which VRFs share routes. Changing the RD alone does NOT share routes between VRFs—Route Target (RT) controls VRF import/export!",
        provenance="PUBLIC_WEB_VERIFIED", difficulty=3, tags=["300-515", "spvi", "mpls-l3vpn", "rd-rt"],
    ),
    _q(
        "CCNP_Q_137", "T6", "Service Provider", "300-515", "DRAG_DROP",
        "Match **Inter-AS MPLS L3VPN Options A, B, and C** (`300-515 SPVI`) to their exact ASBR architecture.",
        [
            "Option A: Back-to-Back VRF subinterfaces on ASBRs | Option B: Single-hop eBGP VPNv4 between ASBRs | Option C: Multihop eBGP VPNv4 between RRs + BGP-LU between ASBRs",
            "Option A: Multihop eBGP VPNv4 between RRs | Option B: Back-to-Back VRFs | Option C: Static GRE tunnels",
            "Option A: Single-hop eBGP VPNv4 | Option B: Multihop RR VPNv4 | Option C: Back-to-Back VRFs",
            "Option A: VXLAN only | Option B: SRv6 only | Option C: L2TPv3 only",
        ],
        [0],
        "Inter-AS MPLS L3VPN scaling progression: **Option A** = Back-to-Back VRF (most isolation, least scale); **Option B** = eBGP VPNv4 between ASBRs (no customer VRFs on ASBR); **Option C** = Multihop eBGP VPNv4 between RRs + BGP-LU on ASBRs (highest scale, 3-label stack).",
        [
            "Correct — exact RFC 4364 Section 10 Option A, B, and C definitions.",
            "Incorrect — swaps Option A and C.",
            "Incorrect — scrambles all three options.",
            "Incorrect — unrelated encapsulations.",
        ],
        "RFC 4364 Section 10 (Inter-AS MPLS VPN) & Cisco 300-515 SPVI Guide",
        provenance="OFFICIAL_SAMPLE", difficulty=3, tags=["300-515", "spvi", "inter-as", "drag-drop"],
    ),
    _q(
        "CCNP_Q_138", "T6", "Service Provider", "300-515", "MCQ",
        "In **EVPN-VPWS (RFC 8214)** (`300-515 SPVI`), why are Service Providers replacing legacy targeted-LDP L2VPN pseudowires (`xconnect`) with EVPN-VPWS?",
        [
            "EVPN-VPWS uses MP-BGP EVPN control plane (eliminating targeted LDP), supports All-Active multi-homing via Ethernet Segment Identifiers (ESIs), and integrates natively with Segment Routing.",
            "EVPN-VPWS requires full MAC-address learning on every core P router.",
            "EVPN-VPWS runs only over legacy ATM circuits.",
            "EVPN-VPWS disables BGP Route Reflectors.",
        ],
        [0],
        "**EVPN-VPWS** delivers point-to-point L2VPN services using BGP EVPN (Route Type 1 A-D per EVI) with **zero MAC learning**, All-Active ESI multihoming, and native SR-MPLS/SRv6 transport.",
        [
            "Correct — MP-BGP signaling + All-Active ESI multihoming + SR integration without targeted LDP.",
            "Incorrect — EVPN-VPWS is point-to-point and performs NO MAC learning at all.",
            "Incorrect — runs over modern MPLS/SR-MPLS/SRv6 IP cores.",
            "Incorrect — works seamlessly with BGP Route Reflectors.",
        ],
        "RFC 8214 (VPWS Support in EVPN) & Cisco IOS-XR L2VPN Guide (300-515 SPVI)",
        provenance="OFFICIAL_SAMPLE", difficulty=3, tags=["300-515", "spvi", "evpn-vpws"],
    ),
    _q(
        "CCNP_Q_139", "T6", "Service Provider", "300-540", "MCQ",
        "In **300-540 SPCNI** (Service Provider Cloud Network Infrastructure), what architectural shift does **Kubernetes CNI with SR-IOV / DPDK** provide for Cloud-Native Network Functions (CNFs) like virtualized 5G UPFs or vBNGs?",
        [
            "It bypasses the Linux kernel networking stack to give CNF pods direct hardware NIC VF / user-space packet-processing access for line-rate, low-jitter telco throughput.",
            "It replaces Kubernetes pods with legacy physical T1 cards.",
            "It forces all CNF packets through iptables NAT sequentially.",
            "It limits pod bandwidth to 100 Mbps.",
        ],
        [0],
        "Standard kernel bridge/iptables CNIs cannot sustain 100G+ telco packet rates. **Multus + SR-IOV + DPDK** give CNF containers direct NIC Virtual Functions (VFs) and poll-mode user-space drivers for deterministic carrier-grade forwarding.",
        [
            "Correct — kernel bypass via SR-IOV/DPDK unlocks deterministic line-rate CNF forwarding.",
            "Incorrect — CNFs run on modern x86/ARM cloud servers with smartNICs/high-speed NICs.",
            "Incorrect — bypassing kernel iptables is the exact goal.",
            "Incorrect — targets multi-100G throughput.",
        ],
        "Cisco 300-540 SPCNI Cloud-Native Telco Infrastructure Guide",
        provenance="BLUEPRINT_SCENARIO", difficulty=3, tags=["300-540", "spcni", "cnf", "sriov", "dpdk"],
    ),
    _q(
        "CCNP_Q_140", "T6", "Service Provider", "300-540", "MCQ",
        "Under `300-540 SPCNI`, why do carriers deploy **Cisco Crosswork Network Controller (CNC)** alongside IOS-XR SR-TE?",
        [
            "To provide closed-loop SDN transport automation, real-time SR-PCE path computation, intent-based L2/L3VPN service provisioning, and automated SLA congestion mitigation.",
            "To replace BGP on all internet peers.",
            "To host corporate Wi-Fi 6E guest portals.",
            "To compile C++ firmware images.",
        ],
        [0],
        "**Cisco Crosswork Network Controller (CNC)** unifies NSO service orchestration, SR-PCE path optimization, and streaming telemetry for closed-loop automated transport SLA assurance.",
        [
            "Correct — closed-loop transport automation, SR-PCE optimization, and VPN provisioning.",
            "Incorrect — CNC orchestrates BGP/SR-TE rather than replacing BGP.",
            "Incorrect — unrelated to Wi-Fi guest portals.",
            "Incorrect — unrelated to firmware compilation.",
        ],
        "Cisco Crosswork Network Controller Architecture Guide (300-540 SPCNI)",
        provenance="BLUEPRINT_SCENARIO", difficulty=2, tags=["300-540", "spcni", "crosswork", "sr-pce"],
    ),

    # ===================== T7 COLLABORATION v2.0 (14 Questions) =====================
    _q(
        "CCNP_Q_141", "T7", "Collaboration", "350-801", "MCQ",
        "Effective **February 3, 2026**, what major portfolio update took place for CCNP Collaboration (`350-801 CLCOR v2.0`)?",
        [
            "`350-801 CLCOR v2.0` launched alongside active concentrations `300-815 CLACC`, `300-820 CLHCT`, and Cloud Customer Experience (retiring Feb 2, 2026 `300-810 CLICA`, `300-825 CLCNF`, and `300-835 CLAUTO`).",
            "CCNP Collaboration was merged into CCNP Wireless.",
            "`300-810 CLICA` and `300-825 CLCNF` became the new core exams.",
            "SIP and Webex Calling were removed in favor of legacy MGCP and H.323.",
        ],
        [0],
        "On February 3, 2026, Cisco refreshed CCNP Collaboration to v2.0: `350-801 CLCOR v2.0` + `300-815 CLACC`, `300-820 CLHCT`, and Cloud Customer Experience, retiring legacy `CLICA`, `CLCNF`, and `CLAUTO`.",
        [
            "Correct — accurately reflects the Feb 3, 2026 Collaboration v2.0 portfolio.",
            "Incorrect — Collaboration remains standalone Track 7.",
            "Incorrect — `CLICA` and `CLCNF` retired on Feb 2, 2026.",
            "Incorrect — v2.0 expands Webex Calling/Hybrid Cloud and streamlines legacy MGCP/H.323.",
        ],
        "Cisco CCNP Collaboration v2.0 (`350-801 CLCOR v2.0`) Official Blueprint (Feb 3, 2026)",
        trap="COMMUNITY KEY TRAP: Outdated study guides still list `300-810 CLICA` and `300-825 CLCNF` as active tracks. Both retired Feb 2, 2026!",
        provenance="OFFICIAL_SAMPLE", difficulty=2, tags=["350-801", "clcor-v2", "delta-2026"],
    ),
    _q(
        "CCNP_Q_142", "T7", "Collaboration", "350-801", "MCQ",
        "In a **SIP Delayed Offer** call flow (RFC 3261) on Cisco CUCM/CUBE (`350-801 CLCOR v2.0`), which SIP messages carry the **SDP Offer** and **SDP Answer** respectively?",
        [
            "The initial `INVITE` has NO SDP; **`200 OK`** carries the SDP Offer, and **`ACK`** carries the SDP Answer.",
            "The initial `INVITE` carries the SDP Offer, and `200 OK` carries the SDP Answer.",
            "`100 Trying` carries the SDP Offer, and `BYE` carries the SDP Answer.",
            "Delayed Offer disables SDP and uses G.711 unconditionally.",
        ],
        [0],
        "In **Early Offer**, `INVITE` = Offer and `200 OK` = Answer. In **Delayed Offer**, `INVITE` has no SDP body; the UAS sends the SDP Offer inside **`200 OK`** (or `183` PRACK) and the UAC returns the SDP Answer inside **`ACK`**.",
        [
            "Correct — Delayed Offer sends SDP Offer in `200 OK` and SDP Answer in `ACK`.",
            "Incorrect — that describes SIP **Early Offer**.",
            "Incorrect — `100 Trying` and `BYE` never negotiate media SDP.",
            "Incorrect — Delayed Offer still negotiates codecs via SDP.",
        ],
        "RFC 3261 (SIP) & Cisco Unified Border Element (CUBE) Configuration Guide (350-801 CLCOR v2.0)",
        trap="COMMUNITY KEY TRAP: Confusing Early Offer (`INVITE`→`200 OK`) with Delayed Offer (`200 OK`→`ACK`) causes CUBE SIP trunk interoperability failures with ITSPs/Webex Calling!",
        provenance="PUBLIC_WEB_VERIFIED", difficulty=3, tags=["350-801", "sip", "sdp", "delayed-offer"],
    ),
    _q(
        "CCNP_Q_143", "T7", "Collaboration", "350-801", "MCQ",
        "A Webex Calling user places a call through a Cisco CUBE Local Gateway. The remote phone rings and answers (`200 OK` + `ACK` succeed), yet **neither party hears audio** (or only one-way audio occurs). Where should the Collaboration engineer focus troubleshooting?",
        [
            "Media path (RTP/SRTP UDP ports blocked by firewall, NAT mismatch in SDP `c=`/`m=` IP/ports, or CUBE media flow-around vs flow-through).",
            "DNS SRV record resolution for SIP signaling.",
            "SIP TCP 5061 TLS handshake certificate chain.",
            "CUCM digit-analysis partition ordering.",
        ],
        [0],
        "Because `INVITE` → `200 OK` → `ACK` succeeded, SIP signaling and call routing worked! No-way or one-way audio after answer points squarely to the **RTP/SRTP media plane** (UDP firewall drops, private IP inside SDP `c=IN IP4`, or asymmetric NAT).",
        [
            "Correct — post-connect no/one-way audio is a classic RTP/SRTP media or SDP NAT/firewall issue.",
            "Incorrect — if DNS SRV failed, `INVITE` would never reach the destination.",
            "Incorrect — if SIP-TLS failed, the call would never ring or reach `200 OK`.",
            "Incorrect — call routing already succeeded.",
        ],
        "Cisco CUBE Troubleshooting Guide — One-Way & No Audio (350-801 CLCOR v2.0)",
        provenance="OFFICIAL_SAMPLE", difficulty=3, tags=["350-801", "cube", "rtp", "one-way-audio"],
    ),
    _q(
        "CCNP_Q_144", "T7", "Collaboration", "350-801", "MCQ",
        "According to Cisco Collaboration QoS SRND (`350-801 CLCOR v2.0`), what are the exact recommended DSCP markings for **Voice RTP**, **Interactive Video**, and **SIP Call Signaling**?",
        [
            "Voice RTP = **EF (46)**; Interactive Video = **AF41 (34)**; Call Signaling = **CS3 (24)**.",
            "Voice RTP = CS3 (24); Interactive Video = EF (46); Call Signaling = AF41 (34).",
            "All three should be marked EF (46) in LLQ.",
            "Voice RTP = CS1 (8); Interactive Video = DF (0); Call Signaling = CS6 (48).",
        ],
        [0],
        "Cisco Enterprise QoS SRND specifies: Voice RTP → **EF (46)** in LLQ, Interactive Video → **AF41 (34)**, and SIP/Call Signaling → **CS3 (24)** in CBWFQ (never in LLQ).",
        [
            "Correct — EF (46), AF41 (34), and CS3 (24).",
            "Incorrect — scrambles the three DSCP classes.",
            "Incorrect — putting video and signaling into EF LLQ causes voice jitter and LLQ policer drops.",
            "Incorrect — CS1 is Scavenger (lowest priority) and CS6 is network routing control.",
        ],
        "RFC 4594 & Cisco Collaboration System 14/15 SRND QoS Guide (350-801 CLCOR v2.0)",
        provenance="OFFICIAL_SAMPLE", difficulty=2, tags=["350-801", "qos", "dscp", "voice"],
    ),
    _q(
        "CCNP_Q_145", "T7", "Collaboration", "350-801", "MCQ",
        "In **Cisco Expressway Mobile and Remote Access (MRA)** (`350-801 CLCOR v2.0`), how do Expressway-C (internal) and Expressway-E (DMZ) establish their **Unified Communications Traversal Zone** securely through the internal firewall?",
        [
            "Expressway-C initiates an **outbound** persistent TLS/SSH traversal tunnel toward Expressway-E in the DMZ, avoiding inbound firewall pinholes into the internal LAN.",
            "Expressway-E initiates unencrypted Telnet sessions into internal CUCM directly.",
            "Remote Webex clients connect directly to internal CUCM over UDP 5060.",
            "Expressway-C requires IPsec GETVPN to every employee smartphone.",
        ],
        [0],
        "MRA's security elegance lies in **outbound-only** traversal initiation from **Expressway-C → Expressway-E** (TCP 7001/7002 + media traversal), preventing untrusted internet hosts from initiating inbound connections into the corporate LAN.",
        [
            "Correct — Expressway-C initiates outbound traversal tunnels to Expressway-E in the DMZ.",
            "Incorrect — Expressway-E never initiates unauthenticated connections inward to CUCM.",
            "Incorrect — direct client-to-CUCM bypasses Expressway MRA.",
            "Incorrect — MRA operates clientless over HTTPS/TLS without requiring device IPsec VPN.",
        ],
        "Cisco Expressway Mobile and Remote Access (MRA) Deployment Guide (350-801 CLCOR v2.0)",
        provenance="OFFICIAL_SAMPLE", difficulty=3, tags=["350-801", "expressway", "mra"],
    ),
    _q(
        "CCNP_Q_146", "T7", "Collaboration", "350-801", "MCQ",
        "In **Cisco Unified Communications Manager (CUCM)** call routing (`350-801 CLCOR v2.0`), how do **Calling Search Spaces (CSS)** and **Partitions** enforce Class of Service (CoS) such as blocking international dialing from lobby phones?",
        [
            "A **CSS** assigned to the phone/line contains an ordered list of **Partitions** that the device is permitted to reach; omitting the `PT-INTL` partition from `CSS-LOBBY` blocks international calls.",
            "A Partition contains an ordered list of CSS entries.",
            "CSS applies only to inbound PSTN caller ID display.",
            "Partitions control IP routing protocols on IOS-XE routers.",
        ],
        [0],
        "In CUCM, **Partitions** group route patterns/DNs (targets), and a **Calling Search Space (CSS)** is an ordered list of Partitions assigned to a caller (who can call what). A device can ONLY reach patterns residing in a Partition listed in its CSS (or the `<None>` partition).",
        [
            "Correct — CSS = ordered list of reachable Partitions (classic lock-and-key model).",
            "Incorrect — reverses CSS and Partition containment.",
            "Incorrect — CSS governs outbound digit-analysis reachability.",
            "Incorrect — unrelated to IOS-XE routing protocols.",
        ],
        "Cisco CUCM System Configuration Guide — Partitions and CSS (350-801 CLCOR v2.0)",
        provenance="OFFICIAL_SAMPLE", difficulty=2, tags=["350-801", "cucm", "css", "partitions"],
    ),
    _q(
        "CCNP_Q_147", "T7", "Collaboration", "350-801", "MCQ",
        "Which Cisco IOS-XE CUBE feature allows rewriting non-standard SIP headers (such as modifying `From`, `P-Asserted-Identity`, or stripping proprietary SDP lines) to achieve interoperability with an ITSP or Webex Calling?",
        [
            "`voice class sip-profiles`",
            "`ip nat inside source static`",
            "`route-map SET-MED`",
            "`spanning-tree portfast`",
        ],
        [0],
        "IOS-XE CUBE **`voice class sip-profiles`** apply regex-based inbound/outbound normalization rules to SIP requests, responses, headers, and SDP bodies.",
        [
            "Correct — `voice class sip-profiles` normalizes SIP headers and SDP attributes on CUBE.",
            "Incorrect — IP NAT translates L3/L4 addresses, not SIP application headers.",
            "Incorrect — BGP route-maps do not inspect SIP headers.",
            "Incorrect — STP is L2 switching.",
        ],
        "Cisco IOS-XE CUBE SIP Profiles Configuration Guide (350-801 CLCOR v2.0)",
        provenance="BLUEPRINT_SCENARIO", difficulty=2, tags=["350-801", "cube", "sip-profiles"],
    ),
    _q(
        "CCNP_Q_148", "T7", "Collaboration", "300-815", "MCQ",
        "In **300-815 CLACC** (Advanced Call Control & Mobility), what happens when a CUCM SIP trunk configured with **Inbound Calling Search Space** receives a call where BOTH the **Device CSS** and the **Line CSS** contain overlapping partitions?",
        [
            "CUCM concatenates **Line CSS first, followed by Device CSS**; if an exact same-specificity match exists in both, the **Line CSS** partition wins (closest-match rule still prefers more specific patterns first).",
            "Device CSS always overrides Line CSS unconditionally.",
            "CUCM drops the call with SIP `404 Not Found` due to conflict.",
            "Line CSS is ignored on SIP phones.",
        ],
        [0],
        "CUCM combines `Line CSS + Device CSS` (Line first). Digit analysis always selects the **closest (most specific) pattern match** across the combined list first, using CSS order (Line before Device) only to break equal-specificity ties!",
        [
            "Correct — closest match wins first; Line CSS precedes Device CSS on equal-specificity ties.",
            "Incorrect — Line CSS takes precedence over Device CSS on ties.",
            "Incorrect — overlapping partitions do not cause `404` errors.",
            "Incorrect — Line CSS is the primary CoS anchor on SIP phones.",
        ],
        "Cisco CUCM Call Routing & Digit Analysis Guide (300-815 CLACC)",
        trap="COMMUNITY KEY TRAP: Candidates often believe a less-specific pattern (`9.!`) in Line CSS beats a more-specific pattern (`9.18005551212`) in Device CSS. Closest-match specificity ALWAYS wins first; Line-before-Device only breaks ties!",
        provenance="PUBLIC_WEB_VERIFIED", difficulty=4, tags=["300-815", "clacc", "cucm", "digit-analysis"],
    ),
    _q(
        "CCNP_Q_149", "T7", "Collaboration", "300-815", "MCQ",
        "In **300-815 CLACC**, how does **URI Dialing** route calls to `alice@partner.com` across multiple enterprise CUCM clusters without maintaining static numeric dial plans for every user?",
        [
            "Using **ILS (Intercluster Lookup Service)** to replicate SIP URIs/catalogs globally and **SIP Route Patterns** matching domain names (`partner.com`).",
            "Converting email addresses into 4-digit H.323 gatekeeper prefixes manually.",
            "Using DHCP Option 150 exclusively.",
            "Configuring static ARP entries on CUBE.",
        ],
        [0],
        "**ILS (Intercluster Lookup Service)** dynamically shares Global Dial Plan Replication (GDPR) catalogs (URIs, +E.164 numbers) between CUCM clusters, while **SIP Route Patterns** route external domain URIs out SIP trunks/Expressway.",
        [
            "Correct — ILS + SIP Route Patterns power scalable intercluster and B2B URI dialing.",
            "Incorrect — H.323 gatekeepers are legacy and cannot natively route SIP URIs.",
            "Incorrect — DHCP Option 150 supplies TFTP server IPs for phone boot.",
            "Incorrect — ARP is L2/L3 resolution, not SIP URI routing.",
        ],
        "Cisco CUCM ILS & URI Dialing Deployment Guide (300-815 CLACC)",
        provenance="OFFICIAL_SAMPLE", difficulty=3, tags=["300-815", "clacc", "ils", "uri-dialing"],
    ),
    _q(
        "CCNP_Q_150", "T7", "Collaboration", "300-815", "MCQ",
        "To enforce **Toll Fraud Prevention** on a Cisco IOS-XE CUBE (`300-815 CLACC`), which global configuration blocks unauthorized external IP addresses from initiating SIP calls through the gateway?",
        [
            "Enabling `ip address trusted authenticate` under `voice service voip` and listing only authorized CUCM/ITSP/Webex subnets in `ip address trusted list`.",
            "Disabling `allow-connections sip to sip`.",
            "Setting `dtmf-relay sip-kpml`.",
            "Lowering the SIP session timer to 10 seconds.",
        ],
        [0],
        "IOS-XE CUBE **IP Trust List** (`ip address trusted authenticate` + `ip address trusted list`) rejects SIP `INVITE` messages from any unrecognized source IP immediately, stopping unauthorized toll-fraud relaying.",
        [
            "Correct — `ip address trusted list` restricts SIP call setup to authorized peers only.",
            "Incorrect — disabling `sip to sip` breaks ALL legitimate SIP trunking!",
            "Incorrect — DTMF relay method does not stop toll fraud.",
            "Incorrect — session timers do not block unauthorized callers.",
        ],
        "Cisco IOS-XE CUBE Toll Fraud Prevention Guide (300-815 CLACC)",
        provenance="OFFICIAL_SAMPLE", difficulty=3, tags=["300-815", "clacc", "cube", "toll-fraud"],
    ),
    _q(
        "CCNP_Q_151", "T7", "Collaboration", "300-820", "MCQ",
        "In **300-820 CLHCT** (Cisco Collaboration Hybrid Cloud Technologies, v2.0 Feb 2026), what is the primary purpose of **Webex Video Mesh** nodes deployed on-premises?",
        [
            "Keeping local participants' audio/video media streams on the corporate LAN (cascading a single encrypted stream to Webex Cloud only when remote participants join) to save internet WAN bandwidth and cut latency.",
            "Replacing Cisco ISE for 802.1X authentication.",
            "Storing PSTN call detail billing records only.",
            "Providing legacy analog FXS fax ports.",
        ],
        [0],
        "**Webex Video Mesh** deploys on-prem media processing nodes integrated with Webex Cloud so local meeting participants stay on the LAN and only overflow/cascade over WAN to Webex Cloud when needed.",
        [
            "Correct — optimizes WAN bandwidth and local media latency while retaining cloud overflow.",
            "Incorrect — Video Mesh handles media, not 802.1X NAC.",
            "Incorrect — not a CDR billing database.",
            "Incorrect — Video Mesh is IP video media processing, not analog FXS.",
        ],
        "Cisco Webex Video Mesh Deployment Guide (300-820 CLHCT v2.0)",
        provenance="OFFICIAL_SAMPLE", difficulty=2, tags=["300-820", "clhct", "webex", "video-mesh"],
    ),
    _q(
        "CCNP_Q_152", "T7", "Collaboration", "300-820", "MCQ",
        "When migrating an enterprise from on-prem CUCM to **Webex Calling** (`300-820 CLHCT`), how does a **Local Gateway (LGW)** running on IOS-XE CUBE allow gradual per-site migration while preserving existing PSTN contracts?",
        [
            "CUBE terminates both existing carrier PSTN trunks and a mutual-TLS/registration SIP trunk to Webex Calling Cloud, routing inter-site calls seamlessly between legacy CUCM users and migrated Webex Calling users.",
            "LGW shuts down CUCM immediately before provisioning Webex.",
            "LGW forces all PSTN calls to traverse unencrypted HTTP port 80.",
            "LGW requires deploying Cisco ACI on every branch switch.",
        ],
        [0],
        "A **Webex Calling Local Gateway (CUBE)** bridges on-prem PSTN/CUCM with Webex Calling Cloud via SIP-TLS (`5061`) + SRTP, enabling phased hybrid coexistence and premises-based PSTN continuity.",
        [
            "Correct — bridges on-prem PSTN + CUCM with Webex Calling Cloud over SIP-TLS/SRTP.",
            "Incorrect — LGW specifically enables gradual zero-disruption coexistence.",
            "Incorrect — Webex Calling mandates TLS signaling and SRTP media.",
            "Incorrect — LGW runs on IOS-XE routers/C8000v, unrelated to ACI.",
        ],
        "Cisco Webex Calling Local Gateway Ordering & Deployment Guide (300-820 CLHCT v2.0)",
        provenance="OFFICIAL_SAMPLE", difficulty=3, tags=["300-820", "clhct", "webex-calling", "lgw"],
    ),
    _q(
        "CCNP_Q_153", "T7", "Collaboration", "300-820", "MCQ",
        "In **Webex Hybrid Directory / Control Hub** (`300-820 CLHCT`), which standards-based protocols synchronize enterprise users/groups from Microsoft Entra ID (Azure AD) or Okta and provide Single Sign-On (SSO)?",
        [
            "**SCIM 2.0** (automated user/group provisioning) and **SAML 2.0** (SSO authentication).",
            "SNMPv3 and TFTP.",
            "LDP and RSVP.",
            "POP3 and RADIUS MAB.",
        ],
        [0],
        "Webex Control Hub uses **SCIM 2.0** (RFC 7644) for real-time cloud identity lifecycle sync from IdPs like Entra ID/Okta and **SAML 2.0** for federated Single Sign-On.",
        [
            "Correct — SCIM 2.0 provisions identities; SAML 2.0 handles federated SSO.",
            "Incorrect — SNMP/TFTP are device management protocols.",
            "Incorrect — LDP/RSVP are MPLS protocols.",
            "Incorrect — POP3/MAB do not provide cloud SSO/provisioning.",
        ],
        "Cisco Webex Control Hub Directory Sync & SSO Guide (300-820 CLHCT v2.0)",
        provenance="OFFICIAL_SAMPLE", difficulty=2, tags=["300-820", "clhct", "scim", "saml"],
    ),
    _q(
        "CCNP_Q_154", "T7", "Collaboration", "CL-CCE", "MCQ",
        "In **Cisco Collaboration Cloud Customer Experience (Webex Contact Center)** (CCNP Collaboration v2.0, Feb 2026), how do **Flow Designer** and **AI Virtual Agents** improve omnichannel customer interactions?",
        [
            "Flow Designer visually orchestrates voice, chat, email, and SMS routing with CRM/REST API lookups and AI Virtual Agent self-service, seamlessly passing full conversation transcripts to human agents upon escalation.",
            "They restrict contact center agents strictly to analog POTS phone lines.",
            "They bypass SIP/SRTP encryption for call recordings.",
            "They disable queue skills-based routing.",
        ],
        [0],
        "Webex Contact Center **Flow Designer** builds omnichannel IVR/digital flows integrating cloud AI Virtual Agents (NLU/LLM self-service), CRM REST webhooks, skills-based routing, and warm context handoff to live agents.",
        [
            "Correct — orchestrates omnichannel flows, AI Virtual Agents, CRM lookups, and seamless agent handoff.",
            "Incorrect — Webex Contact Center is cloud-native omnichannel (voice/chat/email/SMS/social).",
            "Incorrect — encryption and PCI/compliance redaction remain enforced.",
            "Incorrect — skills-based and predictive routing are core features.",
        ],
        "Cisco Webex Contact Center Architecture & Flow Designer Guide (CCNP Collab v2.0, 2026)",
        provenance="BLUEPRINT_SCENARIO", difficulty=2, tags=["CL-CCE", "webex-cc", "ai-agent", "delta-2026"],
    ),

    # ===================== T8 CYBERSECURITY (14 Questions) =====================
    _q(
        "CCNP_Q_155", "T8", "Cybersecurity", "350-201", "MCQ",
        "Effective **February 3, 2026**, how did Cisco reposition the **CyberOps Professional** certification (`350-201 CBRCOR`)?",
        [
            "It was rebranded to **CCNP Cybersecurity** (`350-201 CBRCOR` core + `300-215 CBRFIR` Forensics/IR and `300-220 CBTHD` Threat Hunting/Defending) as Track 8 of the unified CCNP portfolio.",
            "It was permanently retired with no successor track.",
            "It was folded into `350-101 WLCOR`.",
            "Only `300-215 CBRFIR` remains active; `350-201` was retired.",
        ],
        [0],
        "On February 3, 2026, Cisco unified CyberOps Professional under the CCNP banner as **CCNP Cybersecurity** (`350-201 CBRCOR` + `300-215 CBRFIR` + `300-220 CBTHD`).",
        [
            "Correct — accurately reflects the Feb 3, 2026 CCNP Cybersecurity rebrand.",
            "Incorrect — it was elevated/rebranded into CCNP, not retired.",
            "Incorrect — `350-101 WLCOR` is CCNP Wireless.",
            "Incorrect — `350-201 CBRCOR` remains the active core exam.",
        ],
        "Cisco CCNP Cybersecurity (`350-201 CBRCOR`) Official Portfolio Update (Feb 3, 2026)",
        trap="COMMUNITY KEY TRAP: Outdated training catalogs still refer to 'CyberOps Professional' as separate from CCNP. Since Feb 3, 2026 it is officially **CCNP Cybersecurity**!",
        provenance="OFFICIAL_SAMPLE", difficulty=2, tags=["350-201", "cbrcor", "delta-2026"],
    ),
    _q(
        "CCNP_Q_156", "T8", "Cybersecurity", "350-201", "MCQ",
        "In **David Bianco's Pyramid of Pain** (`350-201 CBRCOR` / `300-220 CBTHD`), detecting and blocking which indicator level inflicts the **greatest operational cost** on a sophisticated APT adversary?",
        [
            "**TTPs (Tactics, Techniques, and Procedures)** at the apex of the pyramid.",
            "File Hash Values (MD5/SHA-256) at the base of the pyramid.",
            "External IP Addresses.",
            "Domain Names.",
        ],
        [0],
        "Adversaries trivially recompile binaries (changing hashes) or rotate cloud IPs/domains in seconds. Detecting **TTPs** (mapped to MITRE ATT&CK behavioral detections) forces attackers to rewrite core attack playbooks from scratch.",
        [
            "Correct — TTPs sit at the top ('Tough!') of the Pyramid of Pain.",
            "Incorrect — Hash values sit at the very bottom ('Trivial').",
            "Incorrect — IP addresses are 'Easy' for attackers to rotate.",
            "Incorrect — Domain names are 'Simple' to re-register or DGA-rotate.",
        ],
        "MITRE ATT&CK & Cisco 350-201 CBRCOR / 300-220 CBTHD Threat Detection Guide",
        provenance="OFFICIAL_SAMPLE", difficulty=2, tags=["350-201", "pyramid-of-pain", "ttps"],
    ),
    _q(
        "CCNP_Q_157", "T8", "Cybersecurity", "350-201", "MCQ",
        "Which pair of OASIS standards defines the **JSON data format** for structured Cyber Threat Intelligence (CTI) indicators/campaigns AND the **HTTPS REST transport API** used to share them across SOCs?",
        [
            "**STIX 2.1** (JSON threat data model) transported over **TAXII 2.1** (HTTPS REST API).",
            "**YARA** transported over **SNMPv3**.",
            "**Sigma** transported over **Syslog UDP 514**.",
            "**CVSS** transported over **NetFlow v9**.",
        ],
        [0],
        "**STIX 2.1** (Structured Threat Information Expression) standardizes JSON threat objects (Indicators, Threat Actors, Attack Patterns, Observables), and **TAXII 2.1** (Trusted Automated Exchange of Intelligence Information) transports STIX collections over HTTPS REST.",
        [
            "Correct — STIX 2.1 = JSON CTI schema; TAXII 2.1 = HTTPS REST transport.",
            "Incorrect — YARA matches malware byte/string patterns; SNMP is not a CTI transport.",
            "Incorrect — Sigma is a generic SIEM detection rule format.",
            "Incorrect — CVSS scores vulnerability severity.",
        ],
        "OASIS STIX 2.1 / TAXII 2.1 Standards & Cisco 350-201 CBRCOR Guide",
        provenance="OFFICIAL_SAMPLE", difficulty=2, tags=["350-201", "stix", "taxii", "cti"],
    ),
    _q(
        "CCNP_Q_158", "T8", "Cybersecurity", "350-201", "MCQ",
        "A SOC detection engineer (`350-201 CBRCOR`) needs to write one vendor-agnostic detection rule for suspicious PowerShell encoded commands (`-enc`) that can be compiled automatically into Splunk SPL, Elastic KQL, and Microsoft Sentinel queries. Which rule format is designed specifically for SIEM log detections?",
        [
            "**Sigma** (YAML-based generic SIEM log detection rules)",
            "**YARA** (file/memory binary byte-pattern matching)",
            "**Snort 3** (live network packet IPS signatures)",
            "**OpenAPI / Swagger** (REST API specification)",
        ],
        [0],
        "Know the **Detection Rule Triad**: **Sigma** = SIEM logs (cross-platform YAML compiled to SPL/KQL/Lucene); **YARA** = files/binaries/RAM dumps; **Snort/Suricata** = live network packets.",
        [
            "Correct — Sigma is the universal YAML standard for SIEM log detection engineering.",
            "Incorrect — YARA scans files and memory images, not SIEM log schemas.",
            "Incorrect — Snort inspects network traffic packets.",
            "Incorrect — OpenAPI documents REST APIs.",
        ],
        "SigmaHQ Specification & Cisco 350-201 CBRCOR Detection Engineering Guide",
        provenance="OFFICIAL_SAMPLE", difficulty=2, tags=["350-201", "sigma", "yara", "siem"],
    ),
    _q(
        "CCNP_Q_159", "T8", "Cybersecurity", "350-201", "MCQ",
        "In **Cisco XDR Automation (SOAR)** (`350-201 CBRCOR`), a critical alert confirms an employee workstation is beaconing to a known Cobalt Strike C2 IP. Which automated containment playbook stops lateral movement immediately WHILE preserving forensic RAM evidence?",
        [
            "Trigger **Cisco Secure Endpoint Host Isolation** (or **ISE ANC Quarantine CoA**) + block the C2 domain/IP on Umbrella/Secure Firewall + open an IR ticket with volatile-memory capture queued.",
            "Remotely execute `shutdown -h now` to immediately power off the workstation.",
            "Re-image the workstation's SSD automatically within 30 seconds.",
            "Delete all firewall logs for the past 24 hours to clear alert noise.",
        ],
        [0],
        "Network/Host Isolation (via Secure Endpoint or ISE ANC CoA) severs C2 and lateral movement instantly while keeping the OS powered on so DFIR analysts can capture live volatile RAM (fileless beacons, injected DLLs, decryption keys).",
        [
            "Correct — isolates C2/lateral movement immediately while preserving live volatile RAM.",
            "Incorrect — powering off destroys volatile memory (RAM) containing fileless malware and active sockets.",
            "Incorrect — wiping the disk destroys all forensic evidence before investigation.",
            "Incorrect — deleting logs destroys evidence and violates IR compliance.",
        ],
        "NIST SP 800-61r3, RFC 3227 & Cisco XDR Automation Playbook Guide (350-201 CBRCOR)",
        trap="COMMUNITY KEY TRAP: Many IT admins instinctively 'pull the power cord' or 're-image immediately'. In CBRCOR/CBRFIR forensics, network/host isolation BEFORE RAM acquisition is mandatory!",
        provenance="PUBLIC_WEB_VERIFIED", difficulty=3, tags=["350-201", "300-215", "xdr", "soar", "containment"],
    ),
    _q(
        "CCNP_Q_160", "T8", "Cybersecurity", "350-201", "MCQ",
        "In a **Zero Trust / Cyber Kill Chain** investigation (`350-201 CBRCOR`), an attacker uses `certutil.exe` and native `PowerShell` scripts already installed on Windows to move laterally across domain controllers without dropping custom `.exe` malware. What technique category is this?",
        [
            "**Living off the Land (LotL / LOLBins)**",
            "Buffer Overflow Stack Smashing",
            "DNS Zone Transfer (AXFR)",
            "BGP Route Hijacking",
        ],
        [0],
        "**Living off the Land (LotL)** abuses legitimate signed OS binaries (LOLBins like `powershell.exe`, `certutil.exe`, `wmic.exe`, `mshta.exe`) to evade signature-based AV—requiring behavioral EDR and Sigma process-tree hunting.",
        [
            "Correct — abusing native OS binaries (`certutil`, `PowerShell`) is Living off the Land (LotL).",
            "Incorrect — no memory corruption exploit is involved.",
            "Incorrect — AXFR is DNS reconnaissance.",
            "Incorrect — unrelated to BGP.",
        ],
        "MITRE ATT&CK & Cisco 350-201 CBRCOR / 300-220 CBTHD Guide",
        provenance="OFFICIAL_SAMPLE", difficulty=2, tags=["350-201", "lotl", "mitre-attack"],
    ),
    _q(
        "CCNP_Q_161", "T8", "Cybersecurity", "300-215", "DRAG_DROP",
        "According to **RFC 3227 (Order of Volatility)** (`300-215 CBRFIR`), select the correct collection sequence from **MOST volatile (collect 1st)** to **LEAST volatile (collect last)**.",
        [
            "1. CPU Registers/Cache → 2. Routing/ARP/Process Tables & Live RAM → 3. Temporary File Systems → 4. Local Disk Storage → 5. Remote Logs & Archival Media",
            "1. Local Disk Storage → 2. Live RAM → 3. Remote Logs → 4. CPU Registers",
            "1. Archival Backups → 2. Local Disk → 3. Temporary Files → 4. Live RAM",
            "1. Remote Syslog → 2. CPU Cache → 3. Disk Image → 4. Live RAM",
        ],
        [0],
        "RFC 3227 strictly prioritizes evidence most likely to vanish first: CPU registers/cache → routing/ARP/process state & live RAM → `/tmp` temporary FS → non-volatile disk → remote logs → physical/archival media.",
        [
            "Correct — follows RFC 3227 Order of Volatility exactly.",
            "Incorrect — imaging disk before RAM risks overwriting volatile memory pages.",
            "Incorrect — exact reverse of RFC 3227.",
            "Incorrect — remote logs are persistent and must not delay volatile RAM capture.",
        ],
        "RFC 3227 (Guidelines for Evidence Collection and Archiving) & Cisco 300-215 CBRFIR",
        provenance="OFFICIAL_SAMPLE", difficulty=2, tags=["300-215", "cbrfir", "rfc3227", "drag-drop"],
    ),
    _q(
        "CCNP_Q_162", "T8", "Cybersecurity", "300-215", "MCQ",
        "When acquiring a forensic disk image from a suspect Linux server (`300-215 CBRFIR`), which TWO controls prove in court that the evidence was NOT altered during acquisition or handling?",
        [
            "Using a **hardware write-blocker** (creating a bit-for-bit image) AND recording cryptographic **SHA-256 hashes** alongside a signed **Chain of Custody** log.",
            "Compressing files with `zip` and emailing them to the helpdesk.",
            "Opening the suspect drive read-write directly on the analyst's laptop to inspect timestamps.",
            "Formatting the original disk immediately after copying `/var/log`.",
        ],
        [0],
        "Forensic integrity relies on **write-blocking** (zero writes to original evidence), **cryptographic hashing (SHA-256)** verified before and after imaging, and unbroken **Chain of Custody** documentation.",
        [
            "Correct — write-blocker + SHA-256 verification + Chain of Custody prove legal admissibility.",
            "Incorrect — `zip` alters metadata and lacks formal chain-of-custody controls.",
            "Incorrect — mounting read-write alters MACB timestamps and taints evidence!",
            "Incorrect — destroying original evidence violates forensic standards.",
        ],
        "NIST SP 800-86 & Cisco 300-215 CBRFIR Forensic Analysis Guide",
        provenance="OFFICIAL_SAMPLE", difficulty=2, tags=["300-215", "cbrfir", "chain-of-custody", "hashing"],
    ),
    _q(
        "CCNP_Q_163", "T8", "Cybersecurity", "300-215", "MCQ",
        "During live Windows memory forensics with **Volatility 3** (`300-215 CBRFIR`), an analyst suspects a rootkit hid a malicious process from the active `EPROCESS` doubly-linked list (`windows.pslist`). Which Volatility plugin scans raw memory pools to uncover unlinked/hidden processes, and which detects injected executable RWX memory regions?",
        [
            "`windows.psscan` (uncovers unlinked processes) and `windows.malfind` (detects injected RWX memory/hollowed processes).",
            "`windows.netstat` and `windows.cmdscan` exclusively.",
            "`show ip route` and `show arp`.",
            "`tcpdump -i eth0`.",
        ],
        [0],
        "In Volatility 3, **`psscan`** carves pool tags across physical RAM to reveal DKOM-unlinked processes invisible to `pslist`, while **`malfind`** hunts anonymous `PAGE_EXECUTE_READWRITE` regions containing MZ headers or shellcode (process hollowing / reflective DLL injection).",
        [
            "Correct — `psscan` catches unlinked processes; `malfind` catches injected RWX payloads.",
            "Incorrect — `netstat`/`cmdscan` inspect sockets/history rather than unlinked processes and injected RWX regions.",
            "Incorrect — router CLI commands, not memory forensics.",
            "Incorrect — packet sniffer, not Volatility memory plugin.",
        ],
        "Volatility 3 Forensics Reference & Cisco 300-215 CBRFIR Guide",
        provenance="BLUEPRINT_SCENARIO", difficulty=4, tags=["300-215", "cbrfir", "volatility", "memory-forensics"],
    ),
    _q(
        "CCNP_Q_164", "T8", "Cybersecurity", "300-215", "MCQ",
        "While investigating a suspected Active Directory compromise (`300-215 CBRFIR`), which Windows Security Event IDs confirm an attacker performed **Pass-the-Hash / NTLM network logon** vs **Explicit Credential RunAs** vs **Kerberos TGS Ticket Request (Kerberoasting)**?",
        [
            "`4624` (Logon Type 3 Network), `4648` (Logon with Explicit Credentials), and `4769` (Kerberos Service Ticket TGS requested — watch for RC4 encryption `0x17`).",
            "`4625` only (every attack logs 4625).",
            "`1102` (Audit log cleared) for all three.",
            "`5140` (Network share) for all three.",
        ],
        [0],
        "Key Windows DFIR Event IDs: **`4624` Type 3** (Network logon / PtH), **`4648`** (explicit credential use / lateral runas), and **`4769`** with ticket encryption type **`0x17` (RC4-HMAC)** (classic Kerberoasting indicator).",
        [
            "Correct — 4624 (Type 3), 4648, and 4769 (0x17 RC4) are textbook AD compromise artifacts.",
            "Incorrect — 4625 logs failed logons, not successful lateral movement or Kerberoasting.",
            "Incorrect — 1102 indicates event log clearing (anti-forensics), not logon/TGS types.",
            "Incorrect — 5140 logs SMB share access.",
        ],
        "Microsoft Windows Security Auditing & Cisco 300-215 CBRFIR / 300-220 CBTHD Guide",
        provenance="PUBLIC_WEB_VERIFIED", difficulty=4, tags=["300-215", "cbrfir", "event-ids", "kerberoasting"],
    ),
    _q(
        "CCNP_Q_165", "T8", "Cybersecurity", "300-220", "MCQ",
        "In **300-220 CBTHD** (Threat Hunting and Defending), how does **proactive Threat Hunting** differ fundamentally from standard Tier-1 SIEM alert triage?",
        [
            "Threat Hunting starts with an **intelligence- or TTP-driven hypothesis** assuming breach (searching raw telemetry for stealthy adversaries that evaded existing automated alerts) and feeds newly discovered logic back into permanent detection rules.",
            "Threat Hunting waits passively for antivirus pop-ups before investigating.",
            "Threat Hunting only reviews annual compliance PDFs.",
            "Threat Hunting replaces all firewalls and EDR agents.",
        ],
        [0],
        "Proactive **Threat Hunting** is hypothesis-driven (rooted in MITRE ATT&CK TTPs, threat intel, or anomalies) operating under an *assume-breach* mindset, converting validated hunt findings into automated SIEM/EDR detections.",
        [
            "Correct — hypothesis-driven proactive search that matures into automated detections.",
            "Incorrect — waiting for alerts describes reactive Tier-1 triage, not hunting.",
            "Incorrect — compliance auditing is not threat hunting.",
            "Incorrect — hunting leverages telemetry FROM firewalls/EDR rather than replacing them.",
        ],
        "Cisco 300-220 CBTHD Threat Hunting Methodology & MITRE ATT&CK Guide",
        provenance="OFFICIAL_SAMPLE", difficulty=2, tags=["300-220", "cbthd", "threat-hunting"],
    ),
    _q(
        "CCNP_Q_166", "T8", "Cybersecurity", "300-220", "MCQ",
        "A threat hunter (`300-220 CBTHD`) analyzes NetFlow / Zeek DNS logs and discovers a single internal workstation sending thousands of long, high-entropy subdomain queries (`a9f4c2e8b1...d0.exfil-cdn.xyz`) every 60 seconds. What adversary technique is indicated?",
        [
            "**DNS Tunneling / Data Exfiltration or C2 over DNS (MITRE ATT&CK T1071.004 / T1048)**",
            "Normal NTP clock synchronization",
            "OSPF Type-2 Network LSA flooding",
            "Standard HTTPS TLS 1.3 resumption",
        ],
        [0],
        "Repeated high-entropy (base32/hex-encoded) long subdomain labels to a single uncommon domain at regular intervals are the classic hallmark of **DNS Tunneling** (C2 beaconing or covert data exfiltration bypassing HTTP proxies).",
        [
            "Correct — high-entropy long subdomains + periodic cadence signal DNS Tunneling / exfiltration.",
            "Incorrect — NTP uses UDP 123 without high-entropy DNS subdomains.",
            "Incorrect — OSPF uses IP proto 89, not DNS.",
            "Incorrect — TLS 1.3 resumption does not encode high-entropy data into DNS labels.",
        ],
        "MITRE ATT&CK T1071.004 & Cisco Umbrella / 300-220 CBTHD Network Threat Hunting Guide",
        provenance="OFFICIAL_SAMPLE", difficulty=2, tags=["300-220", "cbthd", "dns-tunneling", "zeek"],
    ),
    _q(
        "CCNP_Q_167", "T8", "Cybersecurity", "300-220", "MCQ",
        "When hunting for **C2 Beaconing** in proxy/NetFlow telemetry (`300-220 CBTHD`), why do modern adversaries add **randomized jitter** (e.g., 20% variance around a 300-second sleep interval), and how do hunters still catch it?",
        [
            "Jitter breaks naive fixed-interval spike detectors; hunters defeat jitter using statistical inter-arrival clustering (FFT/periodicity histograms), JA3/JA4 TLS fingerprinting, and persistent low-byte-ratio long-connection analysis.",
            "Jitter completely hides the destination IP from NetFlow.",
            "Jitter converts TCP traffic into raw ARP frames.",
            "Jitter makes beaconing impossible to detect in any log source.",
        ],
        [0],
        "Adversaries add sleep jitter to evade rigid `delta_t == 300s` rules. Hunters detect jittered beacons by analyzing **inter-arrival time distributions**, uniform small payload byte sizes, rare **JA3/JA4 TLS client fingerprints**, and uncommon SNI/ASN destinations.",
        [
            "Correct — inter-arrival distribution statistics + JA3/JA4 TLS fingerprints + byte-size uniformity expose jittered beacons.",
            "Incorrect — NetFlow still records every flow's destination IP, bytes, and timestamps.",
            "Incorrect — jitter only varies callback timing, not protocol layers.",
            "Incorrect — statistical hunting and TLS fingerprinting reliably detect jittered C2.",
        ],
        "Cisco Secure Network Analytics & 300-220 CBTHD Threat Hunting Guide",
        provenance="BLUEPRINT_SCENARIO", difficulty=3, tags=["300-220", "cbthd", "beaconing", "ja4"],
    ),
    _q(
        "CCNP_Q_168", "T8", "Cybersecurity", "300-220", "MCQ",
        "In the **Diamond Model of Intrusion Analysis** (`300-220 CBTHD` / `350-201 CBRCOR`), an analyst pivots from a newly discovered phishing domain (**Infrastructure**) to find older campaigns reusing the exact same Cobalt Strike loader (**Capability**) against regional banks (**Victim**). What is the fourth core vertex of the Diamond Model?",
        [
            "**Adversary**",
            "**Patch Level**",
            "**Firewall Rule**",
            "**VLAN ID**",
        ],
        [0],
        "The **Diamond Model** links four core vertices—**Adversary**, **Capability**, **Infrastructure**, and **Victim**—allowing threat hunters to pivot systematically across linked intrusion events to uncover entire campaigns.",
        [
            "Correct — the 4 Diamond Model vertices are Adversary, Capability, Infrastructure, and Victim.",
            "Incorrect — patch level is environmental context, not a Diamond vertex.",
            "Incorrect — firewall rules are defensive controls, not a Diamond vertex.",
            "Incorrect — VLAN ID is L2 segmentation.",
        ],
        "Caltagirone Diamond Model of Intrusion Analysis & Cisco 300-220 CBTHD Guide",
        provenance="OFFICIAL_SAMPLE", difficulty=2, tags=["300-220", "cbthd", "diamond-model"],
    ),
])


# Tuple schema: (domain_id, deck_name, card_type, front, back, hint, tags)
_RAW_FLASHCARDS: list[tuple[str, str, str, str, str, str, list[str]]] = [
    # ==================== DECK 1: ENCOR & ENARSI (100 cards) ====================
    ("T1", "ENCOR & ENARSI", "DEFINITION", "What changed in 350-401 ENCOR v1.2 on March 19, 2026?", "All enterprise wireless topics were removed from ENCOR v1.2 and migrated to the relaunched CCNP Wireless track (350-101 WLCOR v1.0).", "Enterprise vs Wireless split", ["350-401", "delta-2026"]),
    ("T1", "ENCOR & ENARSI", "PROTOCOL_PORT", "What IP protocol number and multicast addresses does OSPFv2 use?", "IP Protocol 89; multicast 224.0.0.5 (AllSPFRouters) and 224.0.0.6 (AllDRouters).", "89 / .5 / .6", ["350-401", "ospf"]),
    ("T1", "ENCOR & ENARSI", "PROTOCOL_PORT", "What IP protocol number and multicast addresses does EIGRP use?", "IP Protocol 88; multicast 224.0.0.10 (IPv4) and FF02::A (IPv6).", "88 / .10", ["350-401", "eigrp"]),
    ("T1", "ENCOR & ENARSI", "PROTOCOL_PORT", "What transport protocol and TCP port does BGP-4 use?", "TCP port 179 (higher IP usually initiates outbound ephemeral → 179).", "RFC 4271", ["350-401", "bgp"]),
    ("T1", "ENCOR & ENARSI", "SYMPTOM_CAUSE", "OSPF neighbor stuck cycling in EXSTART / EXCHANGE state", "IP MTU mismatch on the connecting interfaces (or blocked unicast/fragmented DBD packets). Fix by matching L3 MTU on both ends.", "DBD carries MTU", ["350-401", "ospf", "mtu"]),
    ("T1", "ENCOR & ENARSI", "SYMPTOM_CAUSE", "OSPF neighbor stuck in INIT state", "One-way Hello visibility (ACL blocking proto 89, unidirectional link, or unicast/multicast mismatch).", "Sees Hello without own RID", ["350-401", "ospf"]),
    ("T1", "ENCOR & ENARSI", "SYMPTOM_CAUSE", "OSPF neighbor stuck permanently in 2-WAY state on an Ethernet LAN", "Normal between two DROTHER routers on a broadcast segment! Only problematic if all routers have priority 0 so no DR/BDR is elected.", "DROTHER-to-DROTHER", ["350-401", "ospf"]),
    ("T1", "ENCOR & ENARSI", "CLOZE", "EIGRP Feasibility Condition strictly requires neighbor Advertised Distance (AD) to be {{strictly less than (<)}} local Feasible Distance (FD).", "strictly less than (<) — `AD == FD` fails and is NOT a Feasible Successor!", "RFC 7868", ["350-401", "eigrp"]),
    ("T1", "ENCOR & ENARSI", "CLOZE", "In BGP 13-step best-path selection, Step 1 is highest {{Weight}} (local only) and Step 2 is highest {{LOCAL_PREF}} (AS-wide, default 100).", "Weight (local, default 0/32768) and LOCAL_PREF (AS-wide, default 100).", "N-WLLA-OMNI", ["350-401", "bgp"]),
    ("T1", "ENCOR & ENARSI", "DEFINITION", "What are the 3 mandatory attributes that must match for two switches to join the same MSTP (802.1s) region?", "1. MST Region Name (case-sensitive), 2. Revision Number, and 3. Exact VLAN-to-Instance mapping table (MD5 digest).", "Name + Rev + Map", ["350-401", "mstp"]),
    ("T1", "ENCOR & ENARSI", "DEFINITION", "What are the 3 port states in RSTP (IEEE 802.1w)?", "Discarding (merges Disabled, Blocking, Listening), Learning, and Forwarding.", "802.1w states", ["350-401", "rstp"]),
    ("T1", "ENCOR & ENARSI", "DEFINITION", "What are the 4 port roles in RSTP (IEEE 802.1w)?", "Root Port, Designated Port, Alternate Port (backup to Root), and Backup Port (shared segment backup to Designated).", "R, D, A, B", ["350-401", "rstp"]),
    ("T1", "ENCOR & ENARSI", "SYNTAX", "IOS-XE command to enable global PortFast edge BPDU Guard on all access ports", "`spanning-tree portfast edge bpduguard default`", "Global STP guard", ["350-401", "stp"]),
    ("T1", "ENCOR & ENARSI", "SYNTAX", "IOS-XE command to auto-recover ports err-disabled by BPDU Guard", "`errdisable recovery cause bpduguard` (default 300s timer)", "Auto-recovery", ["350-401", "stp"]),
    ("T1", "ENCOR & ENARSI", "TRIGGER_WORD", "Trigger: Downstream switch sends superior BPDU → move port to `root-inconsistent` with auto-recovery", "STP **Root Guard** (`spanning-tree guard root` on Designated ports).", "Protects Root placement", ["350-401", "stp"]),
    ("T1", "ENCOR & ENARSI", "TRIGGER_WORD", "Trigger: Upstream Root/Alternate port stops receiving BPDUs → move to `loop-inconsistent`", "STP **Loop Guard** (`spanning-tree guard loop` or `spanning-tree loopguard default`).", "Stops unidirectional STP loops", ["350-401", "stp"]),
    ("T1", "ENCOR & ENARSI", "DEFINITION", "Difference between STP Loop Guard and UDLD Aggressive Mode", "Loop Guard detects missing L2 BPDUs on Root/Alternate ports; UDLD detects physical/L2 unidirectional fiber links by expecting echoed device/port IDs.", "BPDU vs L1/L2 echo", ["350-401", "stp", "udld"]),
    ("T1", "ENCOR & ENARSI", "DEFINITION", "LACP (802.3ad) valid EtherChannel mode combinations", "`active + active` or `active + passive` (NEVER `passive + passive`).", "Standard IEEE 802.3ad", ["350-401", "lacp"]),
    ("T1", "ENCOR & ENARSI", "DEFINITION", "PAgP (Cisco proprietary) valid EtherChannel mode combinations", "`desirable + desirable` or `desirable + auto` (NEVER `auto + auto`).", "Cisco proprietary", ["350-401", "pagp"]),
    ("T1", "ENCOR & ENARSI", "SYNTAX", "IOS-XE command to summarize OSPF inter-area routes at an ABR", "`area <area-id> range <prefix> <mask>` under `router ospf`.", "ABR summarization", ["350-401", "ospf"]),
    ("T1", "ENCOR & ENARSI", "SYNTAX", "IOS-XE command to summarize OSPF external routes at an ASBR", "`summary-address <prefix> <mask>` under `router ospf`.", "ASBR summarization", ["350-401", "ospf"]),
    ("T1", "ENCOR & ENARSI", "DEFINITION", "Which OSPF LSA types exist inside a Totally Stubby Area?", "Type 1 (Router), Type 2 (Network), and a single Type 3 default (`0.0.0.0/0`) LSA injected automatically by the ABR.", "No T3/T4/T5", ["350-401", "ospf"]),
    ("T1", "ENCOR & ENARSI", "DEFINITION", "Which OSPF LSA types exist inside a standard NSSA (`area X nssa`)?", "Type 1, Type 2, Type 3, and Type 7 (NSSA External). NO automatic default route unless `default-information-originate` or `no-summary` is added!", "NSSA = no auto default", ["300-410", "ospf"]),
    ("T1", "ENCOR & ENARSI", "DEFINITION", "In an OSPF NSSA with multiple ABRs, which ABR translates Type-7 LSAs into Type-5 LSAs?", "Only the NSSA ABR with the **highest OSPF Router ID** by default (RFC 3101).", "Highest RID ABR", ["300-410", "ospf"]),
    ("T1", "ENCOR & ENARSI", "CLOZE", "OSPF strict path-type preference order regardless of cost is {{O > O IA > O E1 > O E2 > O N1 > O N2}}.", "Intra-Area > Inter-Area > External E1 > External E2 > NSSA N1 > NSSA N2.", "RFC 2328", ["350-401", "ospf"]),
    ("T1", "ENCOR & ENARSI", "DEFINITION", "Difference between OSPF External Type E1 and Type E2 routes", "E2 (default) keeps constant external seed cost (default 20) regardless of internal path; E1 adds internal OSPF cost to the seed cost.", "E1 beats E2", ["350-401", "ospf"]),
    ("T1", "ENCOR & ENARSI", "SYNTAX", "IOS-XE command to set OSPF reference bandwidth to 100 Gbps", "`auto-cost reference-bandwidth 100000` (entered in Mbps).", "100 Gbps = 100000 Mbps", ["350-401", "ospf"]),
    ("T1", "ENCOR & ENARSI", "DEFINITION", "OSPF default Hello/Dead timers on Broadcast & P2P vs NBMA & P2MP networks", "Broadcast/Point-to-Point: **10s / 40s**. NBMA/Point-to-Multipoint: **30s / 120s**.", "10/40 vs 30/120", ["350-401", "ospf"]),
    ("T1", "ENCOR & ENARSI", "DEFINITION", "What are OSPFv3 LSA Types 8 and 9 (RFC 5340)?", "Type 8 = Link LSA (link-local address + local prefixes on link); Type 9 = Intra-Area Prefix LSA (decouples IPv6 prefixes from Router/Network topology LSAs).", "OSPFv3 IPv6", ["350-401", "ospfv3"]),
    ("T1", "ENCOR & ENARSI", "DEFINITION", "What is Cisco EIGRP's default Administrative Distance for Summary, Internal, and External routes?", "Summary = **5**, Internal = **90**, External = **170**.", "5 / 90 / 170", ["300-410", "eigrp"]),
    ("T1", "ENCOR & ENARSI", "DEFINITION", "Why does EIGRP Named Mode introduce 64-bit Wide Metrics?", "Classic 32-bit metrics saturate above 10 Gbps; Wide Metrics scale by `65536` and use picoseconds to differentiate 10G/40G/100G/400G links.", "65536 scale factor", ["300-410", "eigrp"]),
    ("T1", "ENCOR & ENARSI", "SYMPTOM_CAUSE", "EIGRP router logs `%DUAL-3-SIA` and resets a neighbor relationship", "A route went Active and the neighbor failed to answer a DUAL Query within 3 minutes (Active timer). Mitigate with EIGRP Stub + summarization.", "Stuck-In-Active", ["300-410", "eigrp"]),
    ("T1", "ENCOR & ENARSI", "SYNTAX", "IOS-XE command to configure an EIGRP branch router as a stub advertising connected and summary routes", "`eigrp stub connected summary`", "Stops Query propagation", ["300-410", "eigrp"]),
    ("T1", "ENCOR & ENARSI", "CLOZE", "EIGRP Hello and Hold timers {{do NOT}} need to match between neighbors, whereas {{K-values and AS number}} MUST match.", "Hello/Hold do NOT need to match; K-values and ASN MUST match!", "Common EIGRP trap", ["300-410", "eigrp"]),
    ("T1", "ENCOR & ENARSI", "DEFINITION", "What are the 4 BGP Well-Known Mandatory and Discretionary attributes?", "Mandatory: `ORIGIN`, `AS_PATH`, `NEXT_HOP`. Discretionary: `LOCAL_PREF`, `ATOMIC_AGGREGATE`.", "RFC 4271 categories", ["350-401", "bgp"]),
    ("T1", "ENCOR & ENARSI", "DEFINITION", "What category is BGP `MED` (MULTI_EXIT_DISC)?", "Optional Non-Transitive (lower wins; default compared only within same neighbor AS).", "RFC 4271", ["350-401", "bgp"]),
    ("T1", "ENCOR & ENARSI", "DEFINITION", "What category is BGP `COMMUNITY` (RFC 1997)?", "Optional Transitive (requires `neighbor X send-community` on IOS-XE to advertise).", "Standard/Extended", ["350-401", "bgp"]),
    ("T1", "ENCOR & ENARSI", "DEFINITION", "Meaning of BGP well-known communities `NO_EXPORT`, `NO_ADVERTISE`, and `LOCAL_AS`", "`NO_EXPORT`: do not advertise to eBGP peers; `NO_ADVERTISE`: do not advertise to ANY peer; `LOCAL_AS`: do not leave confederation sub-AS.", "RFC 1997", ["350-401", "bgp"]),
    ("T1", "ENCOR & ENARSI", "SYNTAX", "IOS-XE command to enable BGP peering between non-directly-connected eBGP loopbacks", "`neighbor <ip> ebgp-multihop <ttl>` and `neighbor <ip> update-source Loopback0`.", "Default eBGP TTL = 1", ["350-401", "bgp"]),
    ("T1", "ENCOR & ENARSI", "SYNTAX", "IOS-XE command to prevent an edge router's external eBGP NEXT_HOP from breaking iBGP reachability", "`neighbor <ibgp-peer> next-hop-self`", "iBGP next-hop rule", ["350-401", "bgp"]),
    ("T1", "ENCOR & ENARSI", "DEFINITION", "What two BGP attributes prevent routing loops in a Route Reflector topology (RFC 4456)?", "`ORIGINATOR_ID` (Router ID of route originator inside AS) and `CLUSTER_LIST` (list of Cluster IDs traversed).", "RR loop prevention", ["350-401", "bgp"]),
    ("T1", "ENCOR & ENARSI", "SYMPTOM_CAUSE", "BGP peer stays in `Active` state continuously", "TCP port 179 connection failing (no route to peer IP, ACL blocking TCP 179, missing `update-source Loopback0`, or missing `ebgp-multihop`).", "Active = TCP trying", ["350-401", "bgp"]),
    ("T1", "ENCOR & ENARSI", "SYMPTOM_CAUSE", "BGP peer stays in `Idle (Admin)` or `Idle (PfxCt)`", "`Idle (Admin)` = neighbor manually shut down; `Idle (PfxCt)` = neighbor exceeded configured `maximum-prefix` limit.", "PfxCt = max-prefix", ["300-410", "bgp"]),
    ("T1", "ENCOR & ENARSI", "SYNTAX", "IOS-XE command to force soft inbound BGP policy refresh without tearing down TCP 179", "`clear ip bgp <peer> soft in` (uses RFC 2918 Route Refresh capability).", "Zero-drop refresh", ["350-401", "bgp"]),
    ("T1", "ENCOR & ENARSI", "DEFINITION", "What is BGP `ORIGIN` code precedence?", "`i` (IGP via `network`) < `e` (legacy EGP) < `?` (Incomplete via `redistribute`). Lowest wins!", "i < e < ?", ["350-401", "bgp"]),
    ("T1", "ENCOR & ENARSI", "DEFINITION", "What does `aggregate-address 10.0.0.0 255.255.0.0 summary-only as-set` do in BGP?", "Advertises only the `/16` aggregate (suppressing specifics) while preserving an unordered `AS_SET` of component ASNs for loop prevention.", "AS_SET counts as 1 hop", ["300-410", "bgp"]),
    ("T1", "ENCOR & ENARSI", "DEFINITION", "Difference between HSRPv1 and HSRPv2 virtual MACs and multicast IPs", "HSRPv1: `0000.0c07.acXX` / `224.0.0.2` (0–255). HSRPv2: `0000.0c9f.fXXX` / `224.0.0.102` (0–4095).", "FHRP memorization", ["350-401", "hsrp"]),
    ("T1", "ENCOR & ENARSI", "DEFINITION", "VRRP (RFC 5798) IP protocol number, multicast IP, virtual MAC, and default preemption", "IP Proto **112**, multicast `224.0.0.18`, virtual MAC `0000.5e00.01XX`, **preemption ON by default** (unlike HSRP!).", "VRRP preempts by default", ["350-401", "vrrp"]),
    ("T1", "ENCOR & ENARSI", "DEFINITION", "How does Cisco GLBP achieve active-active first-hop gateway load balancing?", "One **AVG** (Active Virtual Gateway) responds to host ARP requests with up to 4 different **AVF** (Active Virtual Forwarder) virtual MACs (`0007.b400.XXYY`).", "AVG + up to 4 AVFs", ["350-401", "glbp"]),
    ("T1", "ENCOR & ENARSI", "PROTOCOL_PORT", "What IP protocol numbers are GRE, ESP, AH, PIM, and VRRP?", "GRE = `47`, ESP = `50`, AH = `51`, PIM = `103`, VRRP = `112`.", "IP header proto IDs", ["350-401", "protocols"]),
    ("T1", "ENCOR & ENARSI", "DEFINITION", "What is the role of the Rendezvous Point (RP) in PIM Sparse Mode?", "Meeting point between source First-Hop Routers (sending unicast PIM Register) and receiver Last-Hop Routers (sending `(*,G)` Joins).", "RFC 7761", ["350-401", "multicast"]),
    ("T1", "ENCOR & ENARSI", "DEFINITION", "What is Reverse Path Forwarding (RPF) in IP Multicast?", "A router accepts a multicast packet on an interface ONLY if the unicast routing table shows that exact ingress interface as the shortest path back to the Source (or RP).", "Prevents multicast loops", ["350-401", "multicast"]),
    ("T1", "ENCOR & ENARSI", "DEFINITION", "What multicast addresses are used by Cisco Auto-RP vs PIMv2?", "Auto-RP: `224.0.1.39` (Announce) and `224.0.1.40` (Discovery). PIMv2: `224.0.0.13`.", ".39/.40 vs .13", ["350-401", "multicast"]),
    ("T1", "ENCOR & ENARSI", "DEFINITION", "Difference between IGMPv2 and IGMPv3", "IGMPv3 adds **Source-Specific Multicast (SSM)** `(S,G)` include/exclude source filtering (`232.0.0.0/8`), eliminating the need for an RP.", "SSM = 232.0.0.0/8", ["350-401", "multicast"]),
    ("T1", "ENCOR & ENARSI", "DEFINITION", "Three planes of Cisco SD-Access Fabric", "Control Plane = **LISP** (EID→RLOC), Data Plane = **VXLAN-GPO** (VNI + SGT), Policy Plane = **Cisco TrustSec / ISE** (SGACLs).", "LISP + VXLAN + ISE", ["350-401", "sd-access"]),
    ("T1", "ENCOR & ENARSI", "DEFINITION", "Four device roles inside a Cisco SD-Access Fabric", "Control Plane Node (LISP HTDB), Edge Node (first-hop Anycast GW + 802.1X), Border Node (external L3 exit), and Intermediate Node (pure IP underlay).", "CP / Edge / Border / Interm", ["350-401", "sd-access"]),
    ("T1", "ENCOR & ENARSI", "DEFINITION", "Difference between SD-Access Macro-Segmentation and Micro-Segmentation", "Macro-Segmentation isolates routing tables via **Virtual Networks (VNs / VRFs / VNI)**; Micro-Segmentation enforces policy inside a VN via **SGTs + SGACLs**.", "VN vs SGT", ["350-401", "sd-access"]),
    ("T1", "ENCOR & ENARSI", "DEFINITION", "Four architectural planes of Cisco Catalyst SD-WAN (300-415 ENSDWI)", "Orchestration = **Validator (vBond)**; Management = **Manager (vManage)**; Control = **Controller (vSmart)**; Data = **WAN Edge (cEdge/vEdge)**.", "O-M-C-D", ["300-415", "sd-wan"]),
    ("T1", "ENCOR & ENARSI", "DEFINITION", "Three route types advertised by Catalyst SD-WAN OMP", "1. **OMP Routes** (vRoutes — service-side prefixes), 2. **TLOC Routes** (`System IP, Color, Encap` + IPsec keys), 3. **Service Routes** (FW/IPS service chaining).", "OMP/TLOC/Service", ["300-415", "sd-wan"]),
    ("T1", "ENCOR & ENARSI", "CLOZE", "In Cisco Catalyst SD-WAN, default OMP Administrative Distance is {{251}}, Transport VPN is {{VPN 0}}, and Management VPN is {{VPN 512}}.", "AD 251, VPN 0 (Transport), VPN 512 (Management).", "Critical SD-WAN numbers", ["300-415", "sd-wan"]),
    ("T1", "ENCOR & ENARSI", "DEFINITION", "What does BFD monitor inside Cisco Catalyst SD-WAN App-Aware Routing (AAR)?", "Continuously probes every IPsec data tunnel for **Packet Loss, Latency, and Jitter** (default 1s hello × 7 multiplier = 7s failover) to steer apps onto SLA-compliant transports.", "Loss / Latency / Jitter", ["300-415", "sd-wan"]),
    ("T1", "ENCOR & ENARSI", "DEFINITION", "Difference between SD-WAN Color `restrict` vs default (unrestricted) TLOC behavior", "By default, private/public colors try to build full-mesh tunnels to all other colors; adding `restrict` forces tunnels ONLY to matching identical colors (e.g., `mpls` to `mpls`).", "Controls tunnel mesh", ["300-415", "sd-wan"]),
    ("T1", "ENCOR & ENARSI", "DEFINITION", "Difference between DMVPN Phase 1, Phase 2, and Phase 3", "Phase 1: Hub-and-spoke only (P2P GRE on spokes). Phase 2: Spoke-to-spoke via preserved next-hop (NO hub summarization!). Phase 3: Spoke-to-spoke via NHRP Redirect + Shortcut (SUPPORTS hub summarization!).", "Phase 3 = Redirect/Shortcut", ["300-410", "dmvpn"]),
    ("T1", "ENCOR & ENARSI", "SYNTAX", "IOS-XE commands to enable DMVPN Phase 3 on Hub vs Spoke", "Hub: `ip nhrp redirect`. Spoke: `ip nhrp shortcut` (under `interface Tunnel0`).", "Hub redirects, Spoke shortcuts", ["300-410", "dmvpn"]),
    ("T1", "ENCOR & ENARSI", "DEFINITION", "What does `ip vrf forwarding` vs `vrf forwarding` do in IOS-XE VRF-Lite?", "`vrf definition <NAME>` + `vrf forwarding <NAME>` is the modern multi-AF (IPv4+IPv6) syntax; legacy `ip vrf` is IPv4-only. Note: assigning a VRF strips any existing interface IP!", "Re-apply IP after VRF!", ["300-410", "vrf"]),
    ("T1", "ENCOR & ENARSI", "SYMPTOM_CAUSE", "Redistributing EIGRP into OSPF on IOS-XE drops all `/24` subnets of `10.0.0.0/8`", "Missing `subnets` keyword in `redistribute eigrp 100 subnets`! Without `subnets`, OSPF redistributes classful networks only.", "Always add `subnets`", ["300-410", "ospf"]),
    ("T1", "ENCOR & ENARSI", "DEFINITION", "Why does mutual OSPF ↔ EIGRP redistribution at two ASBRs require route tagging and AD adjustment?", "EIGRP External AD (170) is higher than OSPF External AD (110), causing suboptimal loops unless routes are tagged/denied and `distance ospf external 175` is set.", "110 vs 170 trap", ["300-410", "redistribution"]),
    ("T1", "ENCOR & ENARSI", "SYNTAX", "IOS-XE command to apply Policy-Based Routing (PBR) to traffic originating FROM the router itself", "`ip local policy route-map <NAME>` (global config; transit traffic uses `ip policy route-map` on ingress interface).", "Local vs Transit PBR", ["300-410", "pbr"]),
    ("T1", "ENCOR & ENARSI", "DEFINITION", "Difference between uRPF Strict Mode and uRPF Loose Mode", "Strict (`reachable-via rx`): source must be in FIB AND best route must exit exact ingress interface. Loose (`reachable-via any`): source merely needs any non-Null0 FIB entry (safe for asymmetric multihomed WANs).", "Strict breaks asymmetry", ["300-410", "urpf"]),
    ("T1", "ENCOR & ENARSI", "DEFINITION", "What is Control Plane Policing (CoPP) on IOS-XE?", "Applies an MQC `service-policy input` to `control-plane` to rate-limit/protect the router's Route Processor CPU from DoS/floods while preserving BGP/OSPF/SSH.", "Protects RP CPU", ["300-410", "copp"]),
    ("T1", "ENCOR & ENARSI", "DEFINITION", "Difference between SPAN, RSPAN, and ERSPAN", "SPAN: local switch mirror. RSPAN: Layer 2 trunk mirror via dedicated `remote-span` VLAN. ERSPAN: Layer 3 GRE-encapsulated mirror across routed IP networks.", "Local / L2 VLAN / L3 GRE", ["350-401", "span"]),
    ("T1", "ENCOR & ENARSI", "SYNTAX", "IOS-XE command to verify CEF adjacency and next-hop rewrite for a destination prefix", "`show ip cef <prefix> detail` and `show adjacency detail`.", "Data-plane FIB check", ["350-401", "cef"]),
    ("T1", "ENCOR & ENARSI", "DEFINITION", "Difference between QoS Policing and QoS Shaping", "Policing drops/re-marks excess traffic immediately (ingress or egress, zero buffer delay). Shaping queues/buffers excess bursts smoothly (egress only, adds delay).", "Drop vs Buffer", ["350-401", "qos"]),
    ("T1", "ENCOR & ENARSI", "CLOZE", "In token-bucket QoS, Committed Time Interval `Tc = {{Bc / CIR}}` (e.g., 4 ms for voice shaping).", "Bc / CIR", "Token bucket formula", ["350-401", "qos"]),
    ("T1", "ENCOR & ENARSI", "DEFINITION", "What does WRED (Weighted Random Early Detection) prevent on congested links?", "TCP Global Synchronization (all TCP senders backing off simultaneously on tail-drop) by probabilistically dropping lower-priority packets (e.g., AFx3 before AFx1) as queue depth rises.", "DSCP-based WRED", ["350-401", "qos"]),
    ("T1", "ENCOR & ENARSI", "DEFINITION", "How does QoS LLQ (`priority`) protect CBWFQ classes during congestion?", "LLQ attaches an implicit policer active during congestion so strict-priority voice traffic cannot exceed its configured % and starve routing/data classes.", "Implicit LLQ policer", ["350-401", "qos"]),
    ("T1", "ENCOR & ENARSI", "DEFINITION", "Difference between IPv6 SLAAC (`M=0, O=0`), Stateless DHCPv6 (`M=0, O=1`), and Stateful DHCPv6 (`M=1`)", "`M=0,O=0`: SLAAC only; `M=0,O=1`: SLAAC address + DHCPv6 DNS/options; `M=1`: DHCPv6 assigns both IPv6 address and options.", "RA M & O flags", ["300-410", "ipv6"]),
    ("T1", "ENCOR & ENARSI", "DEFINITION", "What is IPv6 First-Hop Security RA Guard?", "Blocks rogue ICMPv6 Router Advertisement (Type 134) messages on untrusted access switchports to prevent MITM rogue-gateway attacks.", "IPv6 FHS", ["300-410", "ipv6"]),
    ("T1", "ENCOR & ENARSI", "DEFINITION", "What is the role of DHCP Option 82 (Relay Agent Information)?", "Inserted by DHCP Snooping switches / relay agents to tag Circuit-ID (port/VLAN) and Remote-ID (switch MAC) for policy/IP binding.", "Layer 2 DHCP security", ["300-410", "dhcp"]),
    ("T1", "ENCOR & ENARSI", "SYNTAX", "IOS-XE command to verify IP SLA probe status and tracked object state", "`show ip sla statistics` and `show track`.", "IP SLA + EEM/FHRP", ["350-401", "ip-sla"]),
    ("T1", "ENCOR & ENARSI", "DEFINITION", "What are the 3 AWS Direct Connect Virtual Interface (VIF) types in 300-440 ENCC?", "**Private VIF** (to single VPC VGW), **Transit VIF** (to Direct Connect Gateway → Transit Gateway), and **Public VIF** (to AWS public service endpoints).", "300-440 ENCC", ["300-440", "encc", "aws"]),
    ("T1", "ENCOR & ENARSI", "DEFINITION", "What are the 2 Azure ExpressRoute peering types in 300-440 ENCC?", "**Azure Private Peering** (to Azure VNets/vWAN) and **Microsoft Peering** (to Microsoft 365 / PaaS public endpoints).", "300-440 ENCC", ["300-440", "encc", "azure"]),
    ("T1", "ENCOR & ENARSI", "SYNTAX", "IOS-XE Tunnel commands to eliminate PMTUD black holes over 1400-byte Cloud IPsec VPNs", "`ip mtu 1400` and `ip tcp adjust-mss 1360` (`1400 - 40 = 1360`).", "Cloud VPN MTU/MSS", ["300-440", "encc"]),
    ("T1", "ENCOR & ENARSI", "DEFINITION", "What is Cisco SD-WAN Cloud OnRamp for MultiCloud (300-440 ENCC)?", "Automates deploying Catalyst 8000v edges inside AWS TGW, Azure vWAN, and GCP NCC to extend SD-WAN segmentation and AAR seamlessly into cloud workloads.", "Multi-cloud SD-WAN", ["300-440", "encc"]),
    ("T1", "ENCOR & ENARSI", "DEFINITION", "What are the 3 Cisco ThousandEyes agent types in 300-445 ENNA?", "**Cloud Agents** (global ISP PoPs), **Enterprise Agents** (on-prem/branch/Catalyst 9300 App Hosting), and **Endpoint Agents** (user laptops).", "300-445 ENNA", ["300-445", "enna"]),
    ("T1", "ENCOR & ENARSI", "CLOZE", "In IOS-XE Model-Driven Telemetry (`telemetry ietf subscription`), `update-policy periodic` is specified in {{centiseconds}} (`1000` = 10 seconds).", "centiseconds (1/100th sec)", "MDT trap", ["300-445", "enna", "mdt"]),
    ("T1", "ENCOR & ENARSI", "DEFINITION", "What is Cisco ThousandEyes BGP Route Visualization (300-445 ENNA)?", "Correlates global BGP route collectors to detect prefix hijacks, AS-path changes, route leaks, and RPKI failures affecting reachability.", "BGP visibility", ["300-445", "enna"]),
    ("T1", "ENCOR & ENARSI", "DEFINITION", "What is BFD (Bidirectional Forwarding Detection, RFC 5880)?", "Lightweight hardware-offloaded sub-second failure detection protocol (e.g., 50 ms × 3 = 150 ms) that notifies OSPF/EIGRP/BGP/static routes instantly on link/path loss.", "Sub-second failover", ["350-401", "bfd"]),
    ("T1", "ENCOR & ENARSI", "DEFINITION", "What is the purpose of OSPF `prefix-suppression`?", "Suppresses transit subnet IP prefixes from Type-1/Type-2 LSAs while keeping loopbacks reachable—shrinking RIB/FIB size and hiding transit links from attacks.", "300-420 ENSLD", ["300-420", "ospf"]),
    ("T1", "ENCOR & ENARSI", "DEFINITION", "What is EIGRP Over-the-Top (OTT)?", "Allows EIGRP to peer across a service provider WAN (L3) via LISP encapsulation on CE routers without involving the provider in EIGRP.", "300-410 ENARSI", ["300-410", "eigrp"]),
    ("T1", "ENCOR & ENARSI", "SYNTAX", "IOS-XE command to configure Flexible NetFlow record, exporter, and monitor", "`flow record`, `flow exporter`, `flow monitor`, then apply `ip flow monitor <NAME> input` on interface.", "FNF 3-step config", ["350-401", "netflow"]),
    ("T1", "ENCOR & ENARSI", "DEFINITION", "Difference between SNMPv2c and SNMPv3 `authPriv`", "SNMPv2c sends cleartext community strings; SNMPv3 `authPriv` enforces per-user cryptographic authentication (SHA-2) AND payload encryption (AES-128/256).", "SNMPv3 security", ["350-401", "snmp"]),
    ("T1", "ENCOR & ENARSI", "DEFINITION", "Syslog severity levels 0 through 7 mnemonic", "0 Emergency, 1 Alert, 2 Critical, 3 Error, 4 Warning, 5 Notice, 6 Informational, 7 Debug (**E**very **A**wesome **C**isco **E**ngineer **W**ill **N**eed **I**cecream **D**aily).", "0 = most severe", ["350-401", "syslog"]),
    ("T1", "ENCOR & ENARSI", "DEFINITION", "What is NTP Stratum 0, Stratum 1, and Stratum 16?", "Stratum 0 = atomic/GPS reference clock; Stratum 1 = primary NTP server directly attached to Stratum 0; Stratum 16 = unsynchronized/unreachable (max valid is 15).", "UDP 123", ["350-401", "ntp"]),
    ("T1", "ENCOR & ENARSI", "DEFINITION", "What is the purpose of Cisco StackWise Virtual Dual-Active Detection (DAD)?", "Detects SVL link failure so both chassis don't forward simultaneously as active (split-brain), moving the former active chassis into recovery mode.", "Catalyst 9500/9600", ["350-401", "svl"]),
    ("T1", "ENCOR & ENARSI", "DEFINITION", "What is Graceful Restart (NSF — Nonstop Forwarding) in IOS-XE?", "Keeps CEF data-plane forwarding active using stale RIB/FIB entries during a Route Processor SSO switchover while OSPF/BGP/EIGRP neighbors re-sync control plane.", "Zero-drop RP failover", ["350-401", "nsf"]),
    ("T1", "ENCOR & ENARSI", "DEFINITION", "How does BGP `allowas-in` differ from `as-override` in MPLS/Hub-Spoke topologies?", "`allowas-in` (on CE) permits receiving prefixes containing its own ASN; `as-override` (on PE) replaces the customer's ASN in `AS_PATH` with the provider's ASN before sending to remote CE sites.", "CE vs PE setting", ["300-410", "bgp"]),
    ("T1", "ENCOR & ENARSI", "DEFINITION", "What does BGP `soft-reconfiguration inbound` cost compared to Route Refresh (RFC 2918)?", "`soft-reconfiguration inbound` stores a separate full unfiltered `Adj-RIB-In` copy in router RAM per peer; modern Route Refresh re-requests updates dynamically with zero extra RAM.", "RAM overhead", ["300-410", "bgp"]),
    ("T1", "ENCOR & ENARSI", "DEFINITION", "Which active concentration exams belong to 2026 CCNP Enterprise (Track 1)?", "`300-410 ENARSI`, `300-415 ENSDWI`, `300-420 ENSLD`, `300-435 ENAUTO`, `300-440 ENCC`, `300-445 ENNA` (wireless ENWLSD/ENWLSI moved to CCNP Wireless).", "6 active Enterprise concentrations", ["350-401", "delta-2026"]),
    ("T1", "ENCOR & ENARSI", "DEFINITION", "How many CE credits recertify any CCNP certification every 3 years?", "80 CE credits (or 1 Core exam, or 2 Concentration exams, or 1 Concentration + 40 CE credits).", "Cisco CE policy", ["350-401", "recert"]),

    # ==================== DECK 2: WLCOR & Wireless (80 cards) ====================
    ("T2", "WLCOR & Wireless", "DEFINITION", "When did Cisco relaunch standalone CCNP Wireless (`350-101 WLCOR v1.0`) and what are its 2 concentrations?", "Relaunched **March 19, 2026**: Core `350-101 WLCOR v1.0` + `300-110 WLSD` (Design) and `300-120 WLSI` (Implementation).", "Replaced ENWLSD/ENWLSI", ["350-101", "delta-2026"]),
    ("T2", "WLCOR & Wireless", "CLOZE", "WLCOR v1.0 blueprint weights: RF {{15%}}, 802.11 {{10%}}, Implementation {{10%}}, Operations {{20%}}, Client Connectivity {{20%}}, Monitoring {{15%}}, Automation & AI {{10%}}.", "15 / 10 / 10 / 20 / 20 / 15 / 10 = 100%.", "7 WLCOR domains", ["350-101", "delta-2026"]),
    ("T2", "WLCOR & Wireless", "DEFINITION", "RF Rule of 3s and 10s (dBm ↔ mW)", "`0 dBm = 1 mW`; `+3 dB` = ×2 power; `-3 dB` = ÷2 power; `+10 dB` = ×10 power; `-10 dB` = ÷10 power.", "20 dBm = 100 mW", ["350-101", "rf"]),
    ("T2", "WLCOR & Wireless", "DEFINITION", "EIRP calculation formula", "`EIRP (dBm) = Tx Power (dBm) - Cable/Connector Loss (dB) + Antenna Gain (dBi)`.", "Subtract loss, add gain", ["350-101", "rf"]),
    ("T2", "WLCOR & Wireless", "DEFINITION", "Free Space Path Loss (FSPL) impact when distance doubles or frequency doubles", "Doubling distance increases path loss by **+6 dB**; doubling frequency (e.g., 2.4 → 5 GHz) also increases FSPL by **~+6 dB**.", "Inverse-square law", ["350-101", "rf"]),
    ("T2", "WLCOR & Wireless", "DEFINITION", "What is Signal-to-Noise Ratio (SNR) and Cisco's Voice over WLAN target?", "`SNR (dB) = RSSI (dBm) - Noise Floor (dBm)`. Voice SLA requires `RSSI >= -67 dBm`, `SNR >= 25 dB`, `15–20%` cell overlap.", "-67 dBm / 25 dB SNR", ["350-101", "rf"]),
    ("T2", "WLCOR & Wireless", "DEFINITION", "Minimum First Fresnel Zone clearance for outdoor PtP wireless bridges", "At least **60%** of the first Fresnel zone must remain unobstructed to avoid multipath phase cancellation.", "60% rule", ["300-110", "rf"]),
    ("T2", "WLCOR & Wireless", "DEFINITION", "Difference between `dBi` and `dBd` antenna gain units", "`dBi` is referenced to an isotropic radiator; `dBd` is referenced to a half-wave dipole. Conversion: `dBi = dBd + 2.14`.", "+2.14 dB offset", ["350-101", "rf"]),
    ("T2", "WLCOR & Wireless", "DEFINITION", "Why does Antenna Gain increase range without creating new RF energy?", "Passive antennas focus radiated power into a narrower beamwidth (like a flashlight reflector), increasing gain in one direction while shrinking coverage in others.", "Passive focusing", ["350-101", "rf"]),
    ("T2", "WLCOR & Wireless", "DEFINITION", "Difference between Co-Channel Interference (CCI) and Adjacent Channel Interference (ACI)", "CCI (same channel): clients politely share airtime via CSMA/CA (contention). ACI (partially overlapping channels like 2.4 GHz Ch 2 & 3): unintelligible RF noise causing collisions and retransmissions—much worse!", "ACI > CCI damage", ["350-101", "rf"]),
    ("T2", "WLCOR & Wireless", "DEFINITION", "Non-overlapping 20 MHz channels on 2.4 GHz (US/FCC)", "Only **3** non-overlapping 20 MHz channels: **1, 6, and 11**.", "Never use 40 MHz on 2.4 GHz!", ["350-101", "2.4ghz"]),
    ("T2", "WLCOR & Wireless", "DEFINITION", "How many non-overlapping 20 MHz channels exist in US 5 GHz vs US 6 GHz?", "US 5 GHz: **25** (UNII-1/2/2e/3); US 6 GHz: **59** (1200 MHz spectrum: 5925–7125 MHz).", "25 vs 59 channels", ["350-101", "6ghz"]),
    ("T2", "WLCOR & Wireless", "DEFINITION", "What are 6 GHz Preferred Scanning Channels (PSCs)?", "15 channels spaced every 80 MHz (`5 + 16n`: 5, 21, 37, 53, 69, ..., 229) that cut 6 GHz active discovery scan latency by 4×.", "Start at 5, add 16", ["350-101", "6ghz"]),
    ("T2", "WLCOR & Wireless", "DEFINITION", "What is a Reduced Neighbor Report (RNR) in Wi-Fi 6E/7?", "Information element broadcast in 2.4 GHz and 5 GHz beacons telling dual/tri-band clients the exact 6 GHz channel/BSSID of co-located APs for Out-of-Band discovery.", "OOB 6 GHz discovery", ["350-101", "6ghz"]),
    ("T2", "WLCOR & Wireless", "DEFINITION", "Three 6 GHz regulatory power classes: LPI, SP, and VLP", "**LPI** (Low Power Indoor, no AFC), **SP** (Standard Power, outdoor/high-EIRP up to 36 dBm, **requires AFC**), **VLP** (Very Low Power portable/wearables).", "SP requires AFC", ["350-101", "6ghz", "afc"]),
    ("T2", "WLCOR & Wireless", "ACRONYM", "What is AFC (Automated Frequency Coordination) on 6 GHz?", "Cloud geolocation database queried by 6 GHz Standard Power APs to obtain permitted channels and max EIRP without interfering with licensed fixed microwave links.", "Mandatory for 6 GHz SP", ["350-101", "afc"]),
    ("T2", "WLCOR & Wireless", "CLOZE", "On the 6 GHz band, Open and WPA2 are {{strictly prohibited}}; every 6 GHz SSID MUST use {{WPA3 (SAE/Enterprise) or OWE}} with {{PMF (802.11w) Required}}.", "prohibited / WPA3 or OWE / PMF mandatory.", "Mandatory 6 GHz rule", ["350-101", "6ghz", "wpa3"]),
    ("T2", "WLCOR & Wireless", "ACRONYM", "What is OWE (Opportunistic Wireless Encryption / Enhanced Open)?", "RFC 8110 Diffie-Hellman per-client individualized encryption for open guest Wi-Fi (no password needed, zero cleartext sniffing) — required for open 6 GHz guest SSIDs.", "Encrypted Open Wi-Fi", ["350-101", "owe"]),
    ("T2", "WLCOR & Wireless", "DEFINITION", "How does WPA3-Personal (SAE — Simultaneous Authentication of Equals) defeat WPA2-PSK offline dictionary attacks?", "SAE uses the Dragonfly zero-knowledge password-authenticated key exchange so sniffing a 4-way handshake gives attackers zero material to crack offline, plus Forward Secrecy.", "Dragonfly handshake", ["350-101", "wpa3"]),
    ("T2", "WLCOR & Wireless", "DEFINITION", "Four headline features of Wi-Fi 7 (IEEE 802.11be / EHT)", "1. **320 MHz channels**, 2. **4096-QAM**, 3. **Multi-Link Operation (MLO)**, 4. **Multi-RU Preamble Puncturing**.", "802.11be EHT", ["350-101", "wifi7"]),
    ("T2", "WLCOR & Wireless", "DEFINITION", "What does Wi-Fi 7 Multi-Link Operation (MLO) do?", "Allows a Wi-Fi 7 client (MLD) to bond/transmit simultaneously across 5 GHz + 6 GHz (or 2.4 GHz) links for multi-gigabit aggregation, lower latency, and instant failover.", "STR / NSTR MLO", ["350-101", "wifi7", "mlo"]),
    ("T2", "WLCOR & Wireless", "DEFINITION", "What does Wi-Fi 7 Multi-RU Preamble Puncturing solve?", "Notches out a narrow 20/40 MHz interfered slice inside a wide 80/160/320 MHz channel so the remaining clean sub-channels keep operating instead of collapsing to 20 MHz.", "Avoids width collapse", ["350-101", "wifi7"]),
    ("T2", "WLCOR & Wireless", "DEFINITION", "Key Wi-Fi 6 (IEEE 802.11ax / HE) efficiency features", "**OFDMA** (Resource Units for multi-user UL+DL), **1024-QAM**, **BSS Coloring** (Spatial Reuse), **Target Wake Time (TWT)** for IoT battery life, and UL+DL MU-MIMO.", "802.11ax HE", ["350-101", "wifi6"]),
    ("T2", "WLCOR & Wireless", "DEFINITION", "What is Target Wake Time (TWT) in 802.11ax/be?", "Negotiated sleep/wake schedule between AP and IoT/mobile clients that reduces contention and extends battery life dramatically.", "IoT power saving", ["350-101", "twt"]),
    ("T2", "WLCOR & Wireless", "DEFINITION", "Three 802.11 frame types", "**Management** (Beacons, Probes, Auth, Assoc), **Control** (RTS/CTS, ACK, Block ACK, PS-Poll), and **Data** (user payloads).", "Mgmt / Ctrl / Data", ["350-101", "802.11"]),
    ("T2", "WLCOR & Wireless", "DEFINITION", "What is NAV (Network Allocation Vector) in 802.11 CSMA/CA?", "Virtual Carrier Sense countdown timer populated from the Duration/ID field in 802.11 headers telling other stations how long the medium is reserved.", "Virtual Carrier Sense", ["350-101", "802.11"]),
    ("T2", "WLCOR & Wireless", "PROTOCOL_PORT", "CAPWAP Control vs Data UDP ports and default encryption", "Control = **UDP 5246** (DTLS encrypted by default); Data = **UDP 5247** (unencrypted by default unless Data DTLS enabled).", "5246 Crypted, 5247 Clear", ["350-101", "capwap"]),
    ("T2", "WLCOR & Wireless", "DEFINITION", "Catalyst 9800 AP discovery methods (order/options)", "Local L2 broadcast, previously known WLC list, **DHCP Option 43**, **DNS `CISCO-CAPWAP-CONTROLLER.<domain>`**, and static priming.", "Opt 43 / DNS", ["350-101", "capwap"]),
    ("T2", "WLCOR & Wireless", "DEFINITION", "Catalyst 9800 Three-Tag Configuration Architecture", "**Policy Tag** (WLAN ↔ Policy Profile), **Site Tag** (AP Join + Flex Profile + `local-site`), **RF Tag** (2.4/5/6 GHz RF Profiles).", "P-S-R Tags", ["350-101", "c9800"]),
    ("T2", "WLCOR & Wireless", "SYNTAX", "Catalyst 9800 command inside a Site Tag that switches APs from Local Mode to FlexConnect Mode", "`no local-site` under `wireless tag site <NAME>`.", "Critical 9800 gotcha", ["350-101", "c9800", "flexconnect"]),
    ("T2", "WLCOR & Wireless", "SYNTAX", "Catalyst 9800 Policy Profile commands to enable FlexConnect local switching and local DHCP", "`no central switching` and `no central dhcp` under `wireless profile policy <NAME>`.", "Local switching", ["300-120", "c9800", "flexconnect"]),
    ("T2", "WLCOR & Wireless", "DEFINITION", "What is a FlexConnect Group's maximum recommended AP limit on Catalyst 9800?", "Up to 100 APs per FlexConnect Group (enabling local PMK caching & fast roaming across APs at the same branch).", "Site-level roaming", ["300-120", "flexconnect"]),
    ("T2", "WLCOR & Wireless", "DEFINITION", "IEEE 802.11r (Fast BSS Transition — FT)", "Pre-computes PMK-R0/PMK-R1 key hierarchy so roaming 802.1X clients skip full RADIUS re-auth and complete handoff in <50 ms (Over-the-Air or Over-the-DS).", "r = Rapid auth", ["350-101", "roaming"]),
    ("T2", "WLCOR & Wireless", "DEFINITION", "IEEE 802.11k (Radio Resource Measurement)", "AP sends a Neighbor Report listing adjacent AP channels so clients scan targeted channels instead of wasting airtime probing all channels.", "k = Know neighbors", ["350-101", "roaming"]),
    ("T2", "WLCOR & Wireless", "DEFINITION", "IEEE 802.11v (BSS Transition Management — BTM)", "Allows the AP/WLC to proactively steer sticky or overloaded clients to a better neighboring AP via BTM Request frames.", "v = Vector steer", ["350-101", "roaming"]),
    ("T2", "WLCOR & Wireless", "DEFINITION", "IEEE 802.11w (Protected Management Frames — PMF)", "Protects unicast/broadcast Deauthentication and Disassociation management frames against spoofing/DoS attacks; mandatory on WPA3 and 6 GHz.", "w = Watch mgmt frames", ["350-101", "pmf"]),
    ("T2", "WLCOR & Wireless", "DEFINITION", "Difference between Layer 2 and Layer 3 Inter-Controller Roaming", "L2 Roam: same client VLAN/subnet on both WLCs, client forwards locally. L3 Roam: different subnets—client keeps IP and Foreign WLC tunnels traffic back to Anchor WLC.", "Anchor / Foreign", ["350-101", "mobility"]),
    ("T2", "WLCOR & Wireless", "PROTOCOL_PORT", "Catalyst 9800 Mobility Control and Data ports (New Mobility / CAPWAP)", "UDP **16666** (Mobility Control, DTLS encrypted) and UDP **16667** (Mobility Data tunnel).", "16666 / 16667", ["350-101", "mobility"]),
    ("T2", "WLCOR & Wireless", "DEFINITION", "DFS Channel Availability Check (CAC) vs Non-Occupancy Period (NOP) timers on 5 GHz", "Standard DFS CAC = **60 sec**; Weather Radar (Ch 120–128) CAC = **10 min (600s)**; Non-Occupancy Period after radar hit = **30 min**.", "60s / 10m / 30m", ["350-101", "dfs"]),
    ("T2", "WLCOR & Wireless", "DEFINITION", "What is Cisco Zero Wait DFS?", "Uses a dedicated auxiliary/scanning radio to pre-complete the 60s/10m DFS CAC in the background before switching the serving radio, eliminating radar-evasion downtime.", "Zero-downtime DFS", ["350-101", "dfs"]),
    ("T2", "WLCOR & Wireless", "DEFINITION", "What are the 4 components of Cisco RRM (Radio Resource Management)?", "1. **DCA** (Dynamic Channel Assignment), 2. **TPC** (Transmit Power Control), 3. **CHD** (Coverage Hole Detection), 4. **FRA** (Flexible Radio Assignment).", "DCA/TPC/CHD/FRA", ["350-101", "rrm"]),
    ("T2", "WLCOR & Wireless", "DEFINITION", "What is RxSOP (Receiver Start of Packet Detection Threshold)?", "Raises the minimum RSSI threshold at which an AP begins demodulating frames (e.g., -79 dBm), effectively shrinking cell size in dense stadiums to cut CCI.", "High-density tuning", ["300-110", "rxsop"]),
    ("T2", "WLCOR & Wireless", "DEFINITION", "What is Cisco CleanAir?", "Hardware-accelerated spectrum intelligence integrated into Catalyst AP silicon that detects, classifies, locates, and mitigates non-Wi-Fi RF interferers (microwaves, Bluetooth, jammers) via EDRRM.", "Non-Wi-Fi interference", ["350-101", "cleanair"]),
    ("T2", "WLCOR & Wireless", "DEFINITION", "What is Flexible Radio Assignment (FRA) on tri-band Catalyst APs?", "Dynamically assigns dual-purpose radios as 2.4 GHz, 5 GHz (Dual-5G Macro/Micro), 6 GHz, or Monitor/Sensor role based on real-time client density.", "Dual-5G / Sensor", ["350-101", "fra"]),
    ("T2", "WLCOR & Wireless", "DEFINITION", "What does Catalyst Center AI-Enhanced RRM add to Catalyst 9800?", "Cloud ML analyzes 14-day busy-hour telemetry to tune channel width/power/DCA non-disruptively with continuous KPI validation.", "WLCOR 10% AI domain", ["350-101", "ai-rrm"]),
    ("T2", "WLCOR & Wireless", "DEFINITION", "What is Cisco Catalyst 9800 ISSU (In-Service Software Upgrade)?", "Upgrades an HA SSO pair one controller at a time + rolling AP image pre-download/staggered reloads for zero-downtime wireless maintenance.", "HA SSO + Rolling AP", ["300-120", "issu"]),
    ("T2", "WLCOR & Wireless", "DEFINITION", "Difference between Catalyst 9800 HA SSO and N+1 Redundancy", "HA SSO: Active/Hot-Standby pair syncing AP CAPWAP + client RUN state (<1s failover). N+1: Backup WLC where APs must re-establish CAPWAP and clients reconnect (~30–60s).", "SSO preserves sessions", ["300-120", "ha"]),
    ("T2", "WLCOR & Wireless", "SYNTAX", "Catalyst 9800 Radioactive Tracing command for a single client MAC", "`debug wireless mac <aaaa.bbbb.cccc> monitor` or `show logging profile wireless filter mac <mac> to-file ...`", "Safe per-client debug", ["300-120", "c9800"]),
    ("T2", "WLCOR & Wireless", "DEFINITION", "What is WMM (Wi-Fi Multimedia / 802.11e) 4 Access Categories?", "Voice (`AC_VO`, UP 6–7), Video (`AC_VI`, UP 4–5), Best Effort (`AC_BE`, UP 0/3), Background (`AC_BK`, UP 1–2).", "Wireless QoS EDCA", ["350-101", "qos"]),
    ("T2", "WLCOR & Wireless", "DEFINITION", "What is Cisco FastLane / FastLane+ for Apple iOS & Wi-Fi 6?", "Optimizes QoS DSCP-to-UP trust, adaptive 802.11r, and OFDMA scheduling between Cisco Catalyst APs and enterprise iOS/macOS devices.", "QoS + Adaptive FT", ["350-101", "qos"]),
    ("T2", "WLCOR & Wireless", "DEFINITION", "Difference between Fabric-Enabled Wireless (SD-Access) and FlexConnect", "SD-Access Fabric APs terminate user data directly into the Fabric Edge switch's VXLAN-GPO overlay (SGT + VN) while CAPWAP Control goes to the 9800 WLC.", "VXLAN at Fabric Edge", ["350-101", "sd-access"]),
    ("T2", "WLCOR & Wireless", "DEFINITION", "What is a Rogue AP vs an Interfering AP vs a Friendly AP?", "Rogue AP: unauthorized AP connected to YOUR wired corporate network (detected via RLDP/Switchport Tracing); Interfering: neighbor's AP not on your wire; Friendly: known allowed AP.", "On-wire = Rogue!", ["350-101", "security"]),
    ("T2", "WLCOR & Wireless", "DEFINITION", "How does Cisco aWIPS / Rogue Containment mitigate a Rogue AP, and what legal caution applies?", "Sends spoofed Deauth frames over the air; legal caution (FCC) prohibits containing neighboring businesses' Interfering APs—only contain confirmed on-wire Rogues!", "Never contain neighbors!", ["350-101", "security"]),
    ("T2", "WLCOR & Wireless", "DEFINITION", "What is Cisco Spaces (formerly DNA Spaces) used for in Wireless Location?", "Cloud indoor location platform consuming AP RSSI/BLE/UWB/802.11mc FTM telemetry for asset tracking, occupancy analytics, and OpenRoaming.", "Location & BLE/UWB", ["300-110", "location"]),
    ("T2", "WLCOR & Wireless", "DEFINITION", "What is IEEE 802.11mc / 802.11az Fine Timing Measurement (FTM)?", "Measures exact Round-Trip Time (RTT) of RF frames between client and APs to achieve ~1–2 meter indoor positioning accuracy (far better than RSSI trilateration).", "Time-of-flight location", ["300-110", "location"]),
    ("T2", "WLCOR & Wireless", "DEFINITION", "What is Passpoint / Hotspot 2.0 (802.11u) & OpenRoaming?", "Uses ANQP (Access Network Query Protocol) pre-association discovery so devices auto-connect securely via WPA2/WPA3-Enterprise across federated roaming venues without captive portals.", "Seamless federated Wi-Fi", ["350-101", "passpoint"]),
    ("T2", "WLCOR & Wireless", "DEFINITION", "Difference between Predictive, Passive, Active, and AP-on-a-Stick (APoS) surveys", "Predictive: software floorplan model; APoS: single live AP validating real wall attenuation pre-install; Passive: listens to RF/RSSI/SNR; Active: associates to validate roaming/throughput.", "300-110 WLSD", ["300-110", "survey"]),
    ("T2", "WLCOR & Wireless", "DEFINITION", "What is the Sticky Client problem and two fixes?", "A mobile client clings to a distant weak AP (`-80 dBm`) instead of roaming. Fix with higher minimum mandatory data rates (12/24 Mbps), 802.11k/v BTM steering, and Optimized Roaming.", "Shrink cell + 11k/v", ["350-101", "roaming"]),
    ("T2", "WLCOR & Wireless", "DEFINITION", "Why should legacy 802.11b rates (1, 2, 5.5, 11 Mbps) be disabled on 2.4 GHz enterprise WLANs?", "Management beacons transmit at the lowest mandatory rate; 1 Mbps beacons consume huge airtime (Beacon Overhead) and create oversized cells.", "Cut airtime waste", ["300-110", "rf"]),
    ("T2", "WLCOR & Wireless", "DEFINITION", "What PoE standard is needed to run full-power tri-band Wi-Fi 6E/7 Catalyst 9166/CW9176 APs?", "**IEEE 802.3bt (UPOE / PoE++ — 60W Type 3)**; running on 802.3at (30W) may throttle spatial streams or disable USB/6 GHz power.", "802.3bt 60W", ["300-110", "poe"]),
    ("T2", "WLCOR & Wireless", "DEFINITION", "What is Cisco Multigigabit Ethernet (mGig / IEEE 802.3bz) for Wi-Fi 6E/7 APs?", "Delivers **2.5 Gbps / 5 Gbps** (and 10 Gbps) over existing Cat5e/Cat6 cabling so Wi-Fi 6E/7 APs aren't bottlenecked by 1 Gbps switchports.", "2.5G / 5G over Cat5e/6", ["300-110", "mgig"]),
    ("T2", "WLCOR & Wireless", "DEFINITION", "What is the Catalyst 9800 Embedded Wireless Controller (EWC) on Catalyst 9300/AP?", "Lightweight IOS-XE WLC running directly on a Catalyst 9300 switch or Catalyst 9100 AP for small branches without a dedicated hardware appliance.", "Branch EWC", ["300-120", "ewc"]),
    ("T2", "WLCOR & Wireless", "DEFINITION", "What is a Cisco Wireless Mesh RAP vs MAP?", "**RAP (Root AP)** has a wired Ethernet uplink to the LAN/WLC; **MAP (Mesh AP)** connects wirelessly via AWPP backhaul to a parent MAP/RAP.", "Outdoor Mesh", ["300-120", "mesh"]),
    ("T2", "WLCOR & Wireless", "DEFINITION", "What is Daisy-Chain / Bridge Mode on Catalyst APs?", "Connects wired Ethernet segments across an outdoor wireless RF bridge link (Point-to-Point or Point-to-Multipoint).", "PtP / PtMP", ["300-120", "mesh"]),
    ("T2", "WLCOR & Wireless", "SYMPTOM_CAUSE", "AP fails to join Catalyst 9800 WLC logging `%CAPWAP-3-DTLS_CLOSED_ERR` or certificate validation failure", "NTP/system clock skew between WLC and AP (expired/future MIC/SUDI cert check) or missing/mismatched Country Code.", "Always check WLC NTP clock!", ["300-120", "capwap"]),
    ("T2", "WLCOR & Wireless", "SYMPTOM_CAUSE", "Clients connect to 5 GHz SSID cleanly, but 6 GHz SSID does not appear on Wi-Fi 6E laptops", "Either WPA2/Open is configured on the WLAN (6 GHz forbids WPA2/Open), PMF is not set to Mandatory, or the AP is underpowered on 802.3af/at PoE.", "Check WPA3 + PMF + PoE", ["350-101", "6ghz"]),
    ("T2", "WLCOR & Wireless", "SYNTAX", "Catalyst 9800 show command to check AP Tag assignments (Policy, Site, RF)", "`show ap tag summary`", "Verify AP tags", ["350-101", "c9800"]),
    ("T2", "WLCOR & Wireless", "SYNTAX", "Catalyst 9800 show command to inspect connected wireless clients and their states", "`show wireless client summary` and `show wireless client mac-address <mac> detail`", "Client state check", ["350-101", "c9800"]),
    ("T2", "WLCOR & Wireless", "SYNTAX", "Catalyst 9800 show command to check 6 GHz AP radio channels and Tx power", "`show ap dot11 6ghz summary`", "6 GHz radio status", ["350-101", "c9800"]),
    ("T2", "WLCOR & Wireless", "DEFINITION", "What is Cisco Anchor / Guest DMZ Wireless Architecture?", "Foreign internal WLCs tunnel guest SSID traffic via EoIP/CAPWAP Mobility directly to a DMZ **Guest Anchor WLC** so guest traffic never touches internal corporate routing.", "DMZ Guest isolation", ["300-120", "guest"]),
    ("T2", "WLCOR & Wireless", "DEFINITION", "Difference between Central Web Auth (CWA) and Local Web Auth (LWA) on Catalyst 9800", "CWA redirects guest browsers to an external **Cisco ISE** portal via RADIUS URL-Redirect + CoA; LWA serves the captive portal directly from the WLC.", "CWA uses ISE + CoA", ["300-120", "guest"]),
    ("T2", "WLCOR & Wireless", "DEFINITION", "What is Multicast-to-Unicast (VideoStream) on Catalyst 9800?", "Converts fragile low-rate multicast streams into reliable, acknowledged high-MCS unicast frames per subscribed client, preserving voice/video quality.", "Reliable WLAN multicast", ["350-101", "multicast"]),
    ("T2", "WLCOR & Wireless", "DEFINITION", "What is Band Select / Client Steering?", "Delays 2.4 GHz probe responses briefly so dual-band clients prefer the cleaner 5 GHz (and 6 GHz via RNR) bands automatically.", "Offloads 2.4 GHz", ["350-101", "rf"]),
    ("T2", "WLCOR & Wireless", "DEFINITION", "What is AP Profiling / Auto-Tagging (Policy Tag Filter) on Catalyst 9800?", "Uses regex rules matching AP names (`^BLDG1-FL2-.*`) or Location/CDP filters to automatically assign Policy, Site, and RF tags upon AP join without manual per-AP tagging.", "Zero-touch 9800 tagging", ["300-120", "c9800"]),
    ("T2", "WLCOR & Wireless", "DEFINITION", "What is Cisco Meraki Cloud-Managed Wireless architecture (covered in WLCOR 2026)?", "APs connect out-of-band over HTTPS/TLS (port 443 / UDP 7351) to Meraki Cloud Dashboard; all user data stays locally switched on the LAN even if cloud connectivity drops.", "Out-of-band cloud mgmt", ["350-101", "meraki"]),
    ("T2", "WLCOR & Wireless", "DEFINITION", "What is Cisco Catalyst 9166 / CW9176 Dual-Persona (IOS-XE / Meraki) capability?", "Single Cisco Wireless hardware AP SKU that can run either on-premises Catalyst 9800 IOS-XE mode OR cloud-managed Meraki Dashboard mode via persona conversion.", "Unified Cisco Wireless", ["350-101", "meraki", "c9800"]),
    ("T2", "WLCOR & Wireless", "DEFINITION", "What is Cisco Wireless Assurance Intelligent Capture (iCAP) in Catalyst Center?", "Streams live AP-side 802.11 management/onboarding packet captures, RF spectrum data, and client anomaly stats directly to Catalyst Center without sending engineers on-site.", "Remote packet capture", ["350-101", "assurance"]),
    ("T2", "WLCOR & Wireless", "DEFINITION", "What is MAC Address Randomization impact on enterprise Wi-Fi?", "Modern iOS/Android/Windows clients rotate random MACs per SSID, breaking MAB/static MAC policies—solved by migrating to **802.1X EAP-TLS/TEAP** or **OpenRoaming**.", "Use 802.1X over MAB", ["350-101", "security"]),
    ("T2", "WLCOR & Wireless", "DEFINITION", "What is the role of an Omnidirectional vs Patch/Sector vs Yagi/Parabolic antenna?", "Omni: 360° horizontal donut (open offices); Patch/Sector: directional 60–120° (hallways/stadiums); Yagi/Dish: high-gain narrow beam (long outdoor PtP bridges).", "Antenna patterns", ["300-110", "antenna"]),
    ("T2", "WLCOR & Wireless", "DEFINITION", "How does MIMO Spatial Multiplexing (`4×4:4`) boost Wi-Fi throughput?", "Exploits multipath reflections using multiple transmit/receive antennas to send independent parallel data streams simultaneously on the same channel.", "Tx × Rx : Spatial Streams", ["350-101", "mimo"]),

    # ==================== DECK 3: AUTOCOR & DevNet IaC (80 cards) ====================
    ("T3", "AUTOCOR & DevNet IaC", "DEFINITION", "What changed in CCNP Automation (`350-901 AUTOCOR v2.0`) on February 3, 2026?", "DevNet Professional rebranded to **CCNP Automation**; `AUTOCOR v2.0` replaced `DEVCOR v1.1`, adding **20% AI in Network Automation**, with active concentrations `300-435 ENAUTO` and `300-635 DCNAUTO`.", "Feb 3, 2026 launch", ["350-901", "delta-2026"]),
    ("T3", "AUTOCOR & DevNet IaC", "DEFINITION", "Which legacy DevNet/Automation concentration exams retired on February 2, 2026?", "`300-910 DEVOPS`, `300-915 DEVIOT`, `300-920 DEVWBX`, `300-835 CLAUTO`, `300-535 SPAUTO`, and `300-735 SAUTO`.", "EOL Migration Note", ["350-901", "delta-2026"]),
    ("T3", "AUTOCOR & DevNet IaC", "PROTOCOL_PORT", "NETCONF (RFC 6241) transport, port, and data encoding", "**SSH over TCP 830**, strictly **XML** encoding.", "XML-only / TCP 830", ["350-901", "netconf"]),
    ("T3", "AUTOCOR & DevNet IaC", "PROTOCOL_PORT", "RESTCONF (RFC 8040) transport, port, and data encodings", "**HTTPS over TCP 443**, supports **BOTH JSON AND XML** (`application/yang-data+json` and `+xml`).", "NOT JSON-only!", ["350-901", "restconf"]),
    ("T3", "AUTOCOR & DevNet IaC", "PROTOCOL_PORT", "gNMI (OpenConfig) transport, default ports, and binary encoding", "**HTTP/2 gRPC over TLS** (commonly TCP 9339 / 57400) with **Protocol Buffers (Protobuf)** encoding.", "Streaming telemetry", ["350-901", "gnmi"]),
    ("T3", "AUTOCOR & DevNet IaC", "SYMPTOM_CAUSE", "IOS-XE RESTCONF returns `HTTP 415 Unsupported Media Type`", "Client sent `Content-Type: application/json` instead of RFC 8040's required `application/yang-data+json` (or `+xml`).", "RFC 8040 MIME header", ["350-901", "restconf"]),
    ("T3", "AUTOCOR & DevNet IaC", "DEFINITION", "RESTCONF HTTP `PUT` vs `PATCH` vs `POST`", "`POST` = create new resource or invoke YANG RPC; `PUT` = create or **completely replace** resource (wipes omitted leaves!); `PATCH` = partial non-destructive merge.", "PATCH is safer!", ["350-901", "restconf"]),
    ("T3", "AUTOCOR & DevNet IaC", "DEFINITION", "NETCONF Datastores (`candidate`, `running`, `startup`) & Confirmed Commit", "NETCONF lets you `<lock>` `candidate`, `<edit-config>`, `<validate>`, and run `<commit><confirmed/><confirm-timeout>120</confirm-timeout></commit>` for automatic rollback.", "Atomic transactions", ["350-901", "netconf"]),
    ("T3", "AUTOCOR & DevNet IaC", "DEFINITION", "Three YANG (RFC 7950) model sources", "**Native** (`Cisco-IOS-XE-native`), **IETF** (`ietf-interfaces`), and **OpenConfig** (`openconfig-interfaces`, vendor-neutral).", "Native / IETF / OpenConfig", ["350-901", "yang"]),
    ("T3", "AUTOCOR & DevNet IaC", "DEFINITION", "In YANG (RFC 7950), difference between `config true` and `config false`", "`config true` = writable configuration data; `config false` = read-only operational state/telemetry.", "RW vs RO", ["350-901", "yang"]),
    ("T3", "AUTOCOR & DevNet IaC", "SYNTAX", "Command-line tool to visualize a YANG module tree structure", "`pyang -f tree <module>.yang`", "Inspect YANG tree", ["350-901", "yang"]),
    ("T3", "AUTOCOR & DevNet IaC", "DEFINITION", "HTTP status codes `200`, `201`, `204`, `401`, `403`, `409`, `429`", "200 OK, 201 Created, 204 No Content (success), 401 Unauthenticated, 403 Forbidden (RBAC), 409 Conflict, 429 Too Many Requests.", "API status codes", ["350-901", "http"]),
    ("T3", "AUTOCOR & DevNet IaC", "DEFINITION", "How should an automation client handle `HTTP 429 Too Many Requests`?", "Read the `Retry-After` response header and sleep accordingly using **truncated exponential backoff with jitter**.", "API resilience", ["350-901", "http"]),
    ("T3", "AUTOCOR & DevNet IaC", "DEFINITION", "What is Idempotency in Network Automation (Ansible/Terraform)?", "Running the same playbook or apply 1 time or 100 times converges the target device to the exact same desired state without duplicate lines or unintended side effects.", "Core IaC principle", ["350-901", "iac"]),
    ("T3", "AUTOCOR & DevNet IaC", "DEFINITION", "Ansible resource module `state: merged` vs `replaced` vs `overridden` vs `deleted`", "`merged`: add/update listed; `replaced`: replace listed instances only; `overridden`: replace listed AND delete ALL unlisted instances; `deleted`: remove listed.", "Watch `overridden`!", ["350-901", "ansible"]),
    ("T3", "AUTOCOR & DevNet IaC", "SYNTAX", "Ansible CLI flags to preview changes safely without modifying live switches", "`ansible-playbook site.yml --check --diff`", "Dry-run + diff", ["350-901", "ansible"]),
    ("T3", "AUTOCOR & DevNet IaC", "DEFINITION", "Difference between Ansible `ansible.netcommon.network_cli` and `httpapi` connections", "`network_cli` runs over SSH CLI (IOS-XE/NX-OS/IOS-XR); `httpapi` communicates over HTTPS REST APIs (NX-API, APIC, FMC, Meraki).", "SSH vs HTTPS API", ["350-901", "ansible"]),
    ("T3", "AUTOCOR & DevNet IaC", "DEFINITION", "How do Ansible Vault and HashiCorp Vault protect credentials in GitOps repos?", "Encrypt secrets at rest (`ansible-vault encrypt`) or inject short-lived dynamic secrets at runtime so zero plaintext passwords ever enter Git.", "Zero plaintext in Git", ["350-901", "secrets"]),
    ("T3", "AUTOCOR & DevNet IaC", "DEFINITION", "Core Terraform declarative workflow commands", "`terraform init` (providers/backend) → `terraform plan` (dry-run DAG diff) → `terraform apply` (execute) → `terraform destroy`.", "Init-Plan-Apply", ["350-901", "terraform"]),
    ("T3", "AUTOCOR & DevNet IaC", "SYNTAX", "Terraform command to inspect out-of-band manual CLI configuration drift without modifying infrastructure", "`terraform plan -refresh-only`", "Safe drift check", ["350-901", "terraform"]),
    ("T3", "AUTOCOR & DevNet IaC", "DEFINITION", "Why must `terraform.tfstate` be stored in an encrypted remote backend with state locking?", "State files contain plaintext secrets/resource IDs and get corrupted by concurrent team runs; remote locking (S3 lockfile/GCS/Consul) serializes applies safely.", "Remote state locking", ["350-901", "terraform"]),
    ("T3", "AUTOCOR & DevNet IaC", "DEFINITION", "Difference between Ansible and Terraform for Cisco infrastructure", "Ansible is agentless, stateless, and strong at day-2 procedural/device-config automation; Terraform is declarative, stateful (`tfstate`), and strong at lifecycle CRUD + drift detection on APIs/cloud/ACI/NDFC.", "Procedural vs Stateful CRUD", ["350-901", "iac"]),
    ("T3", "AUTOCOR & DevNet IaC", "DEFINITION", "What is Cisco pyATS / Genie used for in CI/CD?", "Structured multi-vendor CLI/YANG parsing (`genie parse`), operational state snapshotting (`genie learn`), and automated pre/post-change regression testing (`genie diff`).", "Automated network testing", ["350-901", "pyats"]),
    ("T3", "AUTOCOR & DevNet IaC", "DEFINITION", "What is Batfish in network CI/CD pre-flight validation?", "Offline static network analysis tool that builds routing/ACL/BGP control-plane models from device configs to prove reachability and compliance BEFORE pushing to production.", "Pre-deployment modeling", ["350-901", "cicd"]),
    ("T3", "AUTOCOR & DevNet IaC", "DEFINITION", "What is Nornir compared to Ansible?", "Pure-Python multithreaded network automation framework (`nornir-netmiko`, `nornir-napalm`, `nornir-scrapli`) giving full Python debugging/speed without YAML DSL limits.", "Pythonic automation", ["350-901", "python"]),
    ("T3", "AUTOCOR & DevNet IaC", "SYNTAX", "Python Netmiko parameter that automatically parses CLI output into structured JSON dicts", "`conn.send_command('show ip bgp summary', use_textfsm=True)` (powered by `ntc-templates`).", "Structured parsing", ["300-435", "netmiko"]),
    ("T3", "AUTOCOR & DevNet IaC", "ACRONYM", "What is RAG (Retrieval-Augmented Generation) in AUTOCOR v2.0 AI NetOps?", "Retrieving authoritative internal golden configs, YANG schemas, and Cisco RFC/CLI docs into an LLM's context window to ground generated configs and minimize hallucinations.", "20% AI in Automation", ["350-901", "ai-automation", "delta-2026"]),
    ("T3", "AUTOCOR & DevNet IaC", "DEFINITION", "Why is Human-in-the-Loop (HITL) + CI/CD pre-flight validation mandatory for LLM-generated network configs?", "LLMs are probabilistic and can hallucinate CLI syntax or mask bits; GitOps PR + Batfish/pyATS + HITL approval guarantees deterministic safety before touching live networks.", "AI NetOps guardrail", ["350-901", "ai-automation", "delta-2026"]),
    ("T3", "AUTOCOR & DevNet IaC", "DEFINITION", "How does AIOps unsupervised anomaly detection improve over static SNMP thresholds?", "ML models learn diurnal traffic baselines per interface/BGP peer and flag subtle anomalies (microbursts, gradual optical Rx power decay) before hard thresholds breach.", "20% AI in Automation", ["350-901", "ai-automation", "delta-2026"]),
    ("T3", "AUTOCOR & DevNet IaC", "DEFINITION", "What is Least-Privilege Tool Scoping (MCP / Function Calling) for Agentic NetOps?", "Exposing strictly read-only telemetry tools (`get_bgp`, `get_logs`) to autonomous diagnostic AI agents while gating mutating tools behind RBAC, schema validation, and explicit approval.", "Safe agentic NetOps", ["350-901", "ai-automation", "delta-2026"]),
    ("T3", "AUTOCOR & DevNet IaC", "DEFINITION", "What is Prompt Injection risk in AI-assisted SOC/NetOps agents?", "Malicious strings embedded in Syslog, BGP descriptions, or HTTP User-Agents tricking an LLM agent into executing unauthorized tools; mitigate with input sanitization and strict tool authorization.", "AI security", ["350-901", "ai-automation", "delta-2026"]),
    ("T3", "AUTOCOR & DevNet IaC", "DEFINITION", "What are OAuth 2.0 Grant Types: Authorization Code (with PKCE) vs Client Credentials?", "Auth Code + PKCE: interactive human user login via browser; Client Credentials: non-interactive machine-to-machine backend/automation scripts.", "OAuth 2.0 flows", ["350-901", "oauth"]),
    ("T3", "AUTOCOR & DevNet IaC", "DEFINITION", "Three dot-separated Base64URL parts of a JWT (JSON Web Token)", "`Header.Payload.Signature` (Header = alg/typ; Payload = claims like `sub`/`exp`/`scope`; Signature = HMAC/RSA/ECDSA verification).", "RFC 7519", ["350-901", "jwt"]),
    ("T3", "AUTOCOR & DevNet IaC", "DEFINITION", "Difference between Synchronous REST polling and Asynchronous Webhooks", "Polling repeatedly queries an API for changes (wastes quota); Webhooks push an HTTPS `POST` notification to your listener the instant an event happens (verify HMAC signature!).", "Event-driven APIs", ["350-901", "webhooks"]),
    ("T3", "AUTOCOR & DevNet IaC", "DEFINITION", "What is GraphQL vs REST API?", "REST exposes fixed resource endpoints (can over-fetch/under-fetch); GraphQL uses a single `/graphql` endpoint where the client queries the exact nested fields it wants.", "Flexible API queries", ["350-901", "api"]),
    ("T3", "AUTOCOR & DevNet IaC", "DEFINITION", "What is gRPC vs REST?", "gRPC uses HTTP/2 multiplexing, strict `.proto` Protocol Buffers contracts, and bidirectional streaming—ideal for high-throughput microservices and telemetry (gNMI).", "Binary HTTP/2 RPC", ["350-901", "grpc"]),
    ("T3", "AUTOCOR & DevNet IaC", "DEFINITION", "What is Twelve-Factor App Principle III (Config)?", "Store environment-specific configuration and credentials in **environment variables**, strictly separated from version-controlled application code.", "Cloud-native design", ["350-901", "12factor"]),
    ("T3", "AUTOCOR & DevNet IaC", "DEFINITION", "Docker Dockerfile build-cache optimization rule", "Copy `requirements.txt` / `package.json` and install dependencies BEFORE `COPY . /app` so source-code edits reuse the cached dependency layer.", "Layer caching", ["350-901", "docker"]),
    ("T3", "AUTOCOR & DevNet IaC", "DEFINITION", "Kubernetes `Deployment` vs `Service` vs `Ingress`", "`Deployment` manages stateless replicated Pods; `Service` exposes a stable ClusterIP/NodePort/LoadBalancer; `Ingress` provides L7 HTTP/HTTPS host/path routing and TLS termination.", "K8s primitives", ["350-901", "k8s"]),
    ("T3", "AUTOCOR & DevNet IaC", "DEFINITION", "Kubernetes `Liveness Probe` vs `Readiness Probe`", "Liveness Probe restarts a hung container when it fails; Readiness Probe removes a Pod from Service endpoints temporarily without restarting it.", "K8s health checks", ["350-901", "k8s"]),
    ("T3", "AUTOCOR & DevNet IaC", "DEFINITION", "What is Blue-Green vs Canary deployment strategy in CI/CD?", "Blue-Green maintains two identical full environments and flips traffic atomically for instant rollback; Canary routes a small % (e.g., 5%) of live traffic to the new release before full rollout.", "Safe release strategies", ["350-901", "cicd"]),
    ("T3", "AUTOCOR & DevNet IaC", "SYNTAX", "Git commands to inspect history, create a feature branch, and undo a public commit safely", "`git log --oneline`, `git switch -c feat/bgp`, and `git revert <sha>` (creates an inverse commit without rewriting shared history, unlike `git reset --hard`).", "Never rewrite shared main", ["350-901", "git"]),
    ("T3", "AUTOCOR & DevNet IaC", "DEFINITION", "What is Cisco Catalyst Center REST API token endpoint and header?", "`POST /dna/system/api/v1/auth/token` (Basic Auth) → returns JWT used in header `X-Auth-Token`.", "300-435 ENAUTO", ["300-435", "catalyst-center"]),
    ("T3", "AUTOCOR & DevNet IaC", "DEFINITION", "What two auth tokens are needed for Cisco SD-WAN vManage REST API writes?", "`JSESSIONID` cookie (`POST /j_security_check`) AND `X-XSRF-TOKEN` header (`GET /dataservice/client/token`).", "300-435 ENAUTO", ["300-435", "vmanage"]),
    ("T3", "AUTOCOR & DevNet IaC", "DEFINITION", "What header authenticates Cisco Meraki Dashboard REST API v1?", "`Authorization: Bearer <API_KEY>` (or legacy `X-Cisco-Meraki-API-Key: <API_KEY>`); rate limit = 10 calls/sec per org.", "300-435 ENAUTO", ["300-435", "meraki"]),
    ("T3", "AUTOCOR & DevNet IaC", "DEFINITION", "What is IOS-XE Guest Shell and its built-in Python CLI module?", "On-box LXC Linux container (`iox` + `guestshell enable`) hosting Python with Cisco's native `cli` module (`cli.execute()`, `cli.configure()`).", "300-435 ENAUTO", ["300-435", "guestshell"]),
    ("T3", "AUTOCOR & DevNet IaC", "DEFINITION", "What is Cisco IOS-XE Zero-Touch Provisioning (ZTP) / PnP?", "Fresh unconfigured switch boots, gets DHCP Option 67 bootfile URL (Python script), downloads it into Guest Shell, and auto-configures itself identically.", "Day-0 automation", ["300-435", "ztp"]),
    ("T3", "AUTOCOR & DevNet IaC", "DEFINITION", "Cisco APIC REST API authentication endpoint and cookie name", "`POST /api/aaaLogin.json` → returns `APIC-cookie` (refresh via `/api/aaaRefresh.json`).", "300-635 DCNAUTO", ["300-635", "apic"]),
    ("T3", "AUTOCOR & DevNet IaC", "DEFINITION", "In Cisco APIC REST API, what do `/api/mo/<dn>.json` vs `/api/class/<class>.json` query?", "`/api/mo/<dn>` queries a specific object by Distinguished Name (`uni/tn-PROD`); `/api/class/<class>` queries all instances of a class (`fvTenant`).", "MIT query types", ["300-635", "apic"]),
    ("T3", "AUTOCOR & DevNet IaC", "DEFINITION", "What APIC query parameters fetch child objects or filter results?", "`rsp-subtree=children|full` (returns child MOs) and `query-target-filter=eq(fvTenant.name,\"PROD\")`.", "APIC query modifiers", ["300-635", "apic"]),
    ("T3", "AUTOCOR & DevNet IaC", "DEFINITION", "Difference between Nexus NX-API CLI and NX-API REST", "NX-API CLI runs CLI commands over HTTPS (`/ins`, JSON-RPC/XML); NX-API REST manipulates Nexus DME objects (`/api/mo/sys/...`) using ACI-style Distinguished Names.", "300-635 DCNAUTO", ["300-635", "nx-api"]),
    ("T3", "AUTOCOR & DevNet IaC", "SYNTAX", "NX-OS command to enable NX-API and inspect DME paths", "`feature nxapi` (and `nxapi https port 443` / `no nxapi http`).", "Disable cleartext HTTP!", ["300-635", "nx-api"]),
    ("T3", "AUTOCOR & DevNet IaC", "DEFINITION", "How does Cisco Intersight REST API authenticate automation clients?", "Cryptographic **HTTP Signature** using API Key ID + local RSA/ECDSA private PEM key (or OAuth2 client credentials).", "300-635 DCNAUTO", ["300-635", "intersight"]),
    ("T3", "AUTOCOR & DevNet IaC", "DEFINITION", "What is Cisco Nexus Dashboard Fabric Controller (NDFC) REST API used for?", "Automating Day-0/1/2 VXLAN EVPN fabrics, POAP switch onboarding, network/VRF overlays, and drift compliance across Nexus switches.", "300-635 DCNAUTO", ["300-635", "ndfc"]),
    ("T3", "AUTOCOR & DevNet IaC", "DEFINITION", "What is Cisco NX-OS POAP (PowerOn Auto Provisioning)?", "Zero-touch Nexus switch boot workflow using DHCP options to fetch a Python provisioning script, OS image, and switch config automatically.", "Nexus Day-0 ZTP", ["300-635", "poap"]),
    ("T3", "AUTOCOR & DevNet IaC", "DEFINITION", "What is Cisco NSO (Network Services Orchestrator) FastMap?", "Model-driven multi-vendor orchestrator using YANG service models and FastMap diff calculation to compute atomic network-wide CDB transactions and rollbacks.", "Multi-vendor YANG orch", ["350-901", "nso"]),
    ("T3", "AUTOCOR & DevNet IaC", "DEFINITION", "What is Jinja2 templating used for in Cisco automation?", "Rendering repeatable IOS-XE/NX-OS/IOS-XR configs or JSON payloads dynamically from structured YAML/NetBox source-of-truth variables (`{{ var }}`, `{% for %}`).", "Template rendering", ["350-901", "jinja2"]),
    ("T3", "AUTOCOR & DevNet IaC", "DEFINITION", "What is a Network Source of Truth (SoT) like NetBox / Nautobot?", "Centralized authoritative database of IPAM, VLANs, ASNs, circuits, and cabling that drives Ansible/Terraform/AI pipelines so configs are generated from intent rather than device scraping.", "Intent-driven NetOps", ["350-901", "sot"]),
    ("T3", "AUTOCOR & DevNet IaC", "DEFINITION", "What is OpenTelemetry (OTel) in modern network/application observability?", "Vendor-neutral standard unifying **Traces**, **Metrics**, and **Logs** across distributed automation microservices and AI agents.", "Traces / Metrics / Logs", ["350-901", "otel"]),
    ("T3", "AUTOCOR & DevNet IaC", "DEFINITION", "What is Dial-Out vs Dial-In Model-Driven Telemetry (MDT)?", "**Dial-Out**: router initiates gRPC push to collector (most common in Cisco IOS-XE/XR); **Dial-In**: collector connects via gNMI/gRPC to subscribe on the router.", "Push vs Subscribe", ["350-901", "mdt"]),
    ("T3", "AUTOCOR & DevNet IaC", "DEFINITION", "What is `on-change` vs `periodic` YANG-Push telemetry subscription?", "`periodic`: pushes counters on fixed cadence; `on-change`: pushes immediately ONLY when state changes (e.g., BGP neighbor down or link flap), cutting bandwidth.", "Event-driven telemetry", ["350-901", "mdt"]),
    ("T3", "AUTOCOR & DevNet IaC", "DEFINITION", "What is the purpose of Python `venv` + pinned `requirements.txt` / lockfiles?", "Isolates project library versions (`ncclient`, `netmiko`, `pydantic`) so CI/CD builds remain 100% reproducible without breaking host Python packages.", "Reproducible builds", ["350-901", "python"]),
    ("T3", "AUTOCOR & DevNet IaC", "DEFINITION", "What is `pytest` with mocking (`unittest.mock`) in network automation CI?", "Tests Python automation logic, REST payload builders, and error handlers (e.g., HTTP 429/500) instantaneously in CI without needing live physical routers.", "Unit testing", ["350-901", "pytest"]),
    ("T3", "AUTOCOR & DevNet IaC", "DEFINITION", "What is **Cisco Modeling Labs (CML)** used for in NetOps CI/CD?", "Virtualizing authentic IOS-XE, NX-OS, IOS-XR, and FTD topologies inside CI runners to run full digital-twin integration tests before production push.", "Digital twin lab", ["350-901", "cml"]),
    ("T3", "AUTOCOR & DevNet IaC", "DEFINITION", "What is OWASP API Security Top 10 `BOLA` (Broken Object Level Authorization)?", "An API fails to verify that the authenticated user owns/is authorized for the specific resource ID (`/api/tenants/999`), letting users access other tenants' data.", "API1:2023", ["350-901", "api-security"]),
    ("T3", "AUTOCOR & DevNet IaC", "DEFINITION", "Why must REST API pagination (`Link` header / `offset` / `cursor`) be handled in Meraki/Catalyst Center scripts?", "Large inventories return paginated slices (e.g., 500 items/page); failing to follow `next` links silently truncates your device audit!", "Follow `Link` / cursor", ["350-901", "api"]),
    ("T3", "AUTOCOR & DevNet IaC", "DEFINITION", "What is the difference between `XML`, `JSON`, and `YAML`?", "XML uses verbose `<tag>` hierarchy + XPath/namespaces (NETCONF); JSON uses compact key-value/arrays (RESTCONF/REST); YAML is human-readable indentation superset of JSON (Ansible/K8s).", "Data serialization", ["350-901", "formats"]),
    ("T3", "AUTOCOR & DevNet IaC", "DEFINITION", "What is an `XPath` filter in NETCONF/MDT?", "Path expression selecting exact XML/YANG tree nodes (e.g., `/interfaces-ios-xe-oper:interfaces/interface[name='Gi1']/statistics`).", "Tree query syntax", ["350-901", "xpath"]),
    ("T3", "AUTOCOR & DevNet IaC", "DEFINITION", "What is `jq` in Linux/CI NetOps pipelines?", "Command-line JSON processor for filtering, transforming, and validating RESTCONF/API JSON outputs inside Bash/CI scripts.", "CLI JSON filter", ["350-901", "json"]),
    ("T3", "AUTOCOR & DevNet IaC", "DEFINITION", "What is mutual TLS (mTLS) in API & microservice security?", "Both server AND client present verified X.509 certificates during TLS handshake—providing cryptographic workload identity without static API keys.", "Two-way TLS", ["350-901", "mtls"]),
    ("T3", "AUTOCOR & DevNet IaC", "DEFINITION", "What is ChatOps in Cisco Webex + Automation?", "Integrating Webex bots/Adaptive Cards with CI/CD pipelines so engineers approve PRs, trigger read-only pyATS checks, and receive incident alerts directly in Webex spaces.", "Collaborative NetOps", ["350-901", "chatops"]),
    ("T3", "AUTOCOR & DevNet IaC", "DEFINITION", "What is Cisco `ncclient`?", "Standard Python client library for automating devices over NETCONF (SSH TCP 830) with XML filters, datastore locks, and confirmed commits.", "Python NETCONF lib", ["350-901", "netconf"]),
    ("T3", "AUTOCOR & DevNet IaC", "DEFINITION", "What is `Pydantic` / JSON Schema validation in AI NetOps pipelines?", "Enforces strict typed schemas on LLM-generated JSON/YAML outputs (valid IP CIDRs, VLAN 1–4094, allowed enum states) before passing them to Ansible/RESTCONF.", "Deterministic AI output", ["350-901", "ai-automation", "delta-2026"]),
    ("T3", "AUTOCOR & DevNet IaC", "DEFINITION", "What is **GitOps** for networking?", "Using Git as the single declarative source of truth where every network change flows through Pull Requests, automated CI checks, peer review, and automated reconciliation.", "PR-driven networking", ["350-901", "gitops"]),
    ("T3", "AUTOCOR & DevNet IaC", "DEFINITION", "What is Terraform `terraform import`?", "Brings existing manually configured infrastructure (e.g., an existing ACI Tenant) under Terraform state management without destroying/recreating it.", "Brownfield IaC", ["350-901", "terraform"]),
    ("T3", "AUTOCOR & DevNet IaC", "DEFINITION", "What is Terraform `depends_on` vs implicit dependencies?", "Implicit dependencies happen automatically when Resource B references `ResourceA.id`; explicit `depends_on` is used only for hidden ordering dependencies.", "Terraform DAG", ["350-901", "terraform"]),
    ("T3", "AUTOCOR & DevNet IaC", "DEFINITION", "What is Ansible `gather_facts: false` in network playbooks?", "Skips running Linux SSH Python fact-gathering (which fails on IOS-XE/NX-OS boxes); use `cisco.ios.ios_facts` explicitly when device facts are needed.", "Network playbook speed", ["350-901", "ansible"]),
    ("T3", "AUTOCOR & DevNet IaC", "DEFINITION", "What is Ansible `delegate_to: localhost` used for?", "Executes a task (such as calling a REST API, writing a CSV report, or running pyATS) on the Ansible controller node instead of the remote Cisco switch.", "Local controller task", ["350-901", "ansible"]),
    ("T3", "AUTOCOR & DevNet IaC", "DEFINITION", "What is `Content-Type: application/yang-patch+json` (RFC 8072)?", "YANG Patch media type extending RESTCONF `PATCH` to execute multiple ordered atomic edit operations (`create`, `merge`, `delete`) inside one HTTP request.", "RFC 8072 YANG Patch", ["350-901", "restconf"]),
    ("T3", "AUTOCOR & DevNet IaC", "DEFINITION", "What are the 2 active CCNP Automation concentration exams in 2026?", "`300-435 ENAUTO` (Enterprise Automation) and `300-635 DCNAUTO` (Data Center Automation).", "2026 Track 3 active", ["350-901", "delta-2026"]),

    # ==================== DECK 4: SCOR & Security (80 cards) ====================
    ("T4", "SCOR & Security", "PROTOCOL_PORT", "TACACS+ vs RADIUS transport protocols and ports", "TACACS+: **TCP 49** (encrypts full payload, separates A-A-A). RADIUS: **UDP 1812/1813** (encrypts password only, combines Auth+Authz).", "Device Admin vs NAC", ["350-701", "aaa"]),
    ("T4", "SCOR & Security", "PROTOCOL_PORT", "RADIUS CoA (RFC 5176) and RadSec (TLS RADIUS) ports", "RADIUS CoA: **UDP 1700** (Cisco default) / **UDP 3799** (RFC 5176). RadSec: **TCP 2083** (TLS-encrypted RADIUS).", "1700/3799 & 2083", ["300-715", "radius"]),
    ("T4", "SCOR & Security", "PROTOCOL_PORT", "IPsec IKE, NAT-T, GETVPN GDOI, and TrustSec SXP ports", "IKE = **UDP 500**; NAT-T = **UDP 4500**; GETVPN GDOI = **UDP 848**; TrustSec SXP = **TCP 64999**.", "Security port map", ["350-701", "ports"]),
    ("T4", "SCOR & Security", "DEFINITION", "Three roles in IEEE 802.1X network access control", "**Supplicant** (endpoint), **Authenticator** (switch/WLC speaking EAPoL + RADIUS), and **Authentication Server** (Cisco ISE).", "EAPoL → RADIUS", ["350-701", "802.1x"]),
    ("T4", "SCOR & Security", "DEFINITION", "Four 802.1X switchport host modes", "`single-host` (1 MAC), `multi-host` (1 auth opens port — INSECURE!), `multi-domain` (1 voice + 1 data MAC), `multi-auth` (N data + 1 voice, each authed).", "Use multi-domain / multi-auth", ["300-715", "802.1x"]),
    ("T4", "SCOR & Security", "DEFINITION", "Three Cisco IBNS 2.0 802.1X phased deployment modes", "1. **Monitor Mode** (`authentication open` — logs only), 2. **Low-Impact Mode** (pre-auth ACL permits DHCP/DNS/AD), 3. **Closed Mode** (EAPoL only until authed).", "Monitor → Low-Impact → Closed", ["300-715", "802.1x"]),
    ("T4", "SCOR & Security", "DEFINITION", "Compare EAP-TLS, PEAP-MSCHAPv2, and EAP-TEAP (RFC 7170)", "EAP-TLS: mutual X.509 certs (strongest); PEAP: server cert + inner password; **EAP-TEAP**: modern TLS tunnel supporting **machine + user EAP-Chaining**.", "EAP-TEAP = chaining", ["300-715", "eap"]),
    ("T4", "SCOR & Security", "DEFINITION", "Four Cisco ISE distributed deployment personas", "**PAN** (Policy Admin), **MnT** (Monitoring/Logs), **PSN** (Policy Services — RADIUS/TACACS+/CoA/Posture), **pxGrid** (context broker).", "P-M-P-P", ["300-715", "ise"]),
    ("T4", "SCOR & Security", "DEFINITION", "What is Cisco ISE `pxGrid` (Platform Exchange Grid)?", "Pub/sub context-sharing bus letting ISE stream user identity, IP-to-SGT mappings, posture, and Adaptive Network Control (ANC) quarantine actions to FTD, XDR, and third-party SIEMs.", "Ecosystem context bus", ["300-715", "pxgrid"]),
    ("T4", "SCOR & Security", "DEFINITION", "What is MAB (MAC Authentication Bypass)?", "Fallback authentication for headless devices (printers/cameras) that lack an 802.1X supplicant; switch sends the device MAC as RADIUS username/password to ISE for profiling/authorization.", "Pair with Profiling!", ["300-715", "mab"]),
    ("T4", "SCOR & Security", "DEFINITION", "Difference between a Downloadable ACL (dACL) and a TrustSec SGACL", "dACL is an IP-based ACL dynamically pushed per port via RADIUS (consumes switch TCAM); SGACL enforces SGT-to-SGT matrix policy independently of IP addresses.", "IP-based vs Tag-based", ["300-715", "trustsec"]),
    ("T4", "SCOR & Security", "DEFINITION", "What is Cisco TrustSec SXP (TCP 64999)?", "Propagates IP-to-SGT bindings across network devices that cannot carry inline Ethernet CMD SGT tags.", "Non-inline SGT bridge", ["300-715", "trustsec"]),
    ("T4", "SCOR & Security", "DEFINITION", "What is MACsec (IEEE 802.1AE) + MKA?", "Hardware line-rate Layer 2 hop-by-hop Ethernet encryption (GCM-AES-128/256) with keys negotiated by MKA (MACsec Key Agreement).", "L2 hop-by-hop crypto", ["350-701", "macsec"]),
    ("T4", "SCOR & Security", "DEFINITION", "How does Cisco Encrypted Traffic Analytics (ETA) detect malware without TLS decryption?", "Analyzes Enhanced NetFlow **IDP** (Initial Data Packet TLS handshake fields) and **SPLT** (Sequence of Packet Lengths and Times) via Secure Network Analytics ML.", "IDP + SPLT", ["350-701", "eta"]),
    ("T4", "SCOR & Security", "DEFINITION", "FTD (300-710 SNCF) packet pipeline: Lina vs Snort 3", "**Lina** handles L2–L4 stateful firewall, Security Intelligence, Prefilter, NAT, Routing, VPN; **Snort 3** handles TLS Decryption, AppID, IPS, Malware (AMP), and URL Filtering.", "Lina → Snort 3 → Lina", ["300-710", "ftd"]),
    ("T4", "SCOR & Security", "DEFINITION", "FTD Prefilter `Fastpath` vs ACP `Trust` action", "Prefilter `Fastpath` completely bypasses Snort 3 (zero IPS/AppID/URL/Malware); ACP `Trust` still allows initial Snort AppID/TLS classification before trusting.", "Fastpath = zero Snort", ["300-710", "ftd"]),
    ("T4", "SCOR & Security", "DEFINITION", "ASA/FTD NAT evaluation order (3 sections)", "Section 1: **Manual (Twice) NAT** (top-down) → Section 2: **Auto (Object) NAT** (static before dynamic, smallest subnet first) → Section 3: **After-Auto Manual NAT**.", "1 → 2 → 3", ["300-710", "nat"]),
    ("T4", "SCOR & Security", "SYNTAX", "FTD/ASA CLI command to trace a simulated packet end-to-end through NAT, ACL, Route, and Snort 3", "`packet-tracer input <if> tcp <src-ip> <src-port> <dst-ip> <dst-port> detailed`", "Top FTD debug tool", ["300-710", "ftd"]),
    ("T4", "SCOR & Security", "DEFINITION", "FTD Security Intelligence (SI) vs Intrusion Policy (IPS)", "SI operates early in Lina to instantly blocklist known-bad IPs/DNS/URLs with near-zero CPU before packets ever reach Snort 3 IPS.", "Early reputation drop", ["300-710", "ftd"]),
    ("T4", "SCOR & Security", "DEFINITION", "FTD SSL/TLS Decryption modes: Decrypt-Resign vs Decrypt-Known Key", "**Decrypt-Resign**: outbound forward proxy re-signing external sites with internal CA; **Decrypt-Known Key**: inbound server protection using the internal web server's uploaded private key.", "Outbound vs Inbound TLS", ["300-710", "ftd"]),
    ("T4", "SCOR & Security", "DEFINITION", "What is Snort 3 multithreading advantage over legacy Snort 2 on Cisco FTD?", "Snort 3 shares a single multithreaded packet-processing memory space across CPU cores, drastically cutting RAM footprint and speeding policy deployment without traffic drops.", "Modern FTD IPS engine", ["300-710", "snort3"]),
    ("T4", "SCOR & Security", "DEFINITION", "What is FTD Inline Set vs Routed vs Transparent vs Passive (IPS-only) mode?", "Routed = L3 hops; Transparent = L2 stealth bump-in-the-wire; Inline Set = wire-pair IPS with optional fail-open bypass; Passive = SPAN-fed IDS (detects only, cannot drop).", "FTD interface modes", ["300-710", "ftd"]),
    ("T4", "SCOR & Security", "DEFINITION", "IKEv1 (9 messages) vs IKEv2 (4 messages, RFC 7296)", "IKEv2 establishes both IKE SA + first Child IPsec SA in **4 messages** (`IKE_SA_INIT` ×2 + `IKE_AUTH` ×2), natively supporting NAT-T, DPD, MOBIKE, and asymmetric auth.", "4-message IKEv2", ["300-730", "ikev2"]),
    ("T4", "SCOR & Security", "DEFINITION", "Why does `aes-gcm-256` in an IKEv2 proposal forbid configuring an `integrity` hash?", "AES-GCM is an AEAD combined-mode cipher providing built-in confidentiality + integrity; only `prf` and DH `group` are added.", "AEAD cipher rule", ["300-730", "ikev2"]),
    ("T4", "SCOR & Security", "DEFINITION", "Difference between IPsec Transport Mode and Tunnel Mode", "Transport Mode encrypts payload only and preserves the original IP header (used inside GRE/DMVPN); Tunnel Mode encrypts the entire original IP packet and adds a new outer IP header.", "GRE+IPsec = Transport", ["300-730", "ipsec"]),
    ("T4", "SCOR & Security", "DEFINITION", "Difference between IPsec AH (Proto 51) and ESP (Proto 50)", "AH authenticates outer IP header + payload (no encryption; **breaks through NAT!**). ESP provides encryption + authentication + anti-replay and works across NAT via UDP 4500 NAT-T.", "ESP + NAT-T", ["300-730", "ipsec"]),
    ("T4", "SCOR & Security", "DEFINITION", "What is Perfect Forward Secrecy (PFS) in IPsec Phase 2?", "Performs a fresh Diffie-Hellman exchange for every Child SA rekey so compromising one session key or Phase 1 key cannot decrypt past or future IPsec traffic.", "`set pfs group19|20`", ["300-730", "ipsec"]),
    ("T4", "SCOR & Security", "DEFINITION", "What is Cisco FlexVPN?", "Cisco's unified RFC 7296 IKEv2 VPN architecture using Virtual Tunnel Interfaces (SVTI/DVTI) supporting site-to-site, hub-and-spoke, and AnyConnect/Secure Client remote access.", "Unified IKEv2 framework", ["300-730", "flexvpn"]),
    ("T4", "SCOR & Security", "DEFINITION", "What is GETVPN (Group Encrypted Transport VPN)?", "Tunnel-less any-to-any IPsec for private MPLS WANs using **GDOI (UDP 848)** Key Servers distributing KEK/TEK keys with **IP Header Preservation** (native multicast supported).", "Private MPLS only", ["300-730", "getvpn"]),
    ("T4", "SCOR & Security", "DEFINITION", "What is Cisco Secure Client (formerly AnyConnect) DTLS fallback?", "Establishes a primary TLS (TCP 443) control tunnel and upgrades data to **DTLS (UDP 443)** to avoid TCP-over-TCP meltdown for voice/video, falling back to TLS if UDP 443 is blocked.", "Avoids TCP-over-TCP", ["300-730", "vpn"]),
    ("T4", "SCOR & Security", "DEFINITION", "What is Split Tunneling vs Full Tunneling in Remote Access VPN?", "Full Tunnel routes 100% of client traffic (including Internet) through HQ/SSE for inspection; Split Tunnel routes only corporate prefixes over VPN (use Dynamic Split Exclude for Zoom/Webex).", "Security vs Bandwidth", ["300-730", "vpn"]),
    ("T4", "SCOR & Security", "DEFINITION", "Cisco Secure Email (ESA, 300-720 SESA) Mail Pipeline sequence", "Listeners (HAT/SBRS) → RAT (Recipient Access Table) → Work Queue (Anti-Spam, AV, AMP, Outbreak, Content Filters) → Delivery.", "HAT → RAT → Queue → Deliver", ["300-720", "esa"]),
    ("T4", "SCOR & Security", "DEFINITION", "Email Authentication Trio: SPF, DKIM, and DMARC", "**SPF** validates sending IP in DNS TXT; **DKIM** verifies cryptographic RSA/Ed25519 signature; **DMARC** enforces `Header From:` alignment (`p=none|quarantine|reject`) + `rua`/`ruf` reports.", "Anti-spoofing triad", ["300-720", "dmarc"]),
    ("T4", "SCOR & Security", "DEFINITION", "What is Cisco ESA Graymail Detection?", "Classifies legally solicited bulk email (marketing newsletters, social notifications) separately from malicious spam so users can filter/unsubscribe cleanly.", "Bulk vs Spam", ["300-720", "esa"]),
    ("T4", "SCOR & Security", "DEFINITION", "What is Cisco ESA Outbreak Filters?", "Quarantines/rewrites URLs of brand-new zero-day email threats dynamically using Cisco Talos global threat telemetry before AV signatures even exist.", "Zero-day email shield", ["300-720", "esa"]),
    ("T4", "SCOR & Security", "DEFINITION", "What is Cisco ESA Envelope vs Header Sender (`MAIL FROM` vs `Header From`)?", "SMTP `MAIL FROM` (Envelope/Return-Path) is checked by SPF; `Header From:` is displayed to the user—DMARC ensures they align!", "Alignment prevents spoofing", ["300-720", "esa"]),
    ("T4", "SCOR & Security", "DEFINITION", "Cisco Secure Web Appliance (WSA, 300-725 SWSA): Explicit vs Transparent Proxy", "Explicit: browser configured with proxy IP/PAC/WPAD; Transparent: upstream router redirects TCP 80/443 via **WCCP** (GRE/L2) or PBR invisibly.", "WCCP = Transparent", ["300-725", "wsa"]),
    ("T4", "SCOR & Security", "DEFINITION", "What is Cisco WSA WCCP L2 vs GRE redirection?", "WCCP L2 rewrites destination MAC (fastest, hardware-switched, requires same L2 subnet); WCCP GRE encapsulates packets across L3 hops.", "Same VLAN vs Routed", ["300-725", "wsa"]),
    ("T4", "SCOR & Security", "DEFINITION", "What is Cisco Secure Access (SSE, 300-740 SCAZT)?", "Cisco's unified cloud-delivered Security Service Edge combining **ZTNA**, **SWG**, **CASB**, **FWaaS**, **DLP**, and **DNS Security (Umbrella)** with **Duo** MFA.", "Cloud-native Zero Trust", ["300-740", "scazt"]),
    ("T4", "SCOR & Security", "DEFINITION", "Difference between Clientless ZTNA and Client-Based ZTNA in 300-740 SCAZT", "Clientless ZTNA publishes internal HTTP/HTTPS web apps directly via browser proxy (ideal for BYOD/contractors); Client-Based ZTNA (Secure Client) brokers arbitrary TCP/UDP private apps.", "Browser vs Any TCP/UDP", ["300-740", "scazt"]),
    ("T4", "SCOR & Security", "DEFINITION", "What is Cisco Duo Passwordless / FIDO2 WebAuthn?", "Phishing-resistant MFA using cryptographic public-key authenticators (Touch ID, Windows Hello, YubiKey) bound strictly to the genuine origin domain—defeating AiTM phishing proxies!", "Phishing-resistant MFA", ["300-740", "duo"]),
    ("T4", "SCOR & Security", "DEFINITION", "What is Cisco Umbrella Recursive DNS Security?", "Blocks malware C2, phishing, and ransomware domains at the **DNS resolution layer** (before any TCP/IP connection is even opened) across all ports and protocols.", "First line of defense", ["350-701", "umbrella"]),
    ("T4", "SCOR & Security", "DEFINITION", "What is a CASB (Cloud Access Security Broker) Inline vs API mode?", "Inline (via SWG) blocks unsanctioned Shadow IT uploads in real time; Out-of-Band API mode scans data-at-rest inside sanctioned SaaS (M365, Box, Salesforce) for DLP/malware.", "Real-time vs At-rest", ["300-740", "casb"]),
    ("T4", "SCOR & Security", "DEFINITION", "What is DHCP Snooping + Dynamic ARP Inspection (DAI) + IP Source Guard (IPSG)?", "DHCP Snooping stops rogue DHCP servers and builds the binding table; DAI validates ARP against it (stops ARP spoofing); IPSG validates IP/MAC source frames (stops IP spoofing).", "L2 FHS triad", ["350-701", "l2-sec"]),
    ("T4", "SCOR & Security", "DEFINITION", "What is Private VLAN (PVLAN) port isolation (Promiscuous, Isolated, Community)?", "**Promiscuous** talks to everyone (gateway); **Isolated** talks ONLY to Promiscuous (never to other Isolated ports); **Community** talks to Promiscuous + same Community.", "L2 DMZ isolation", ["350-701", "pvlan"]),
    ("T4", "SCOR & Security", "DEFINITION", "What is Cisco Secure Network Analytics (formerly Stealthwatch)?", "Agentless NDR platform ingesting NetFlow/IPFIX + ISE pxGrid + ETA telemetry to baseline east-west behavior and detect lateral movement, data hoarding, and exfiltration.", "NetFlow NDR", ["350-701", "sna"]),
    ("T4", "SCOR & Security", "DEFINITION", "What is Cisco Secure Endpoint (formerly AMP for Endpoints) Retrospective Security?", "Continuously tracks file trajectories; if a previously allowed file is later judged malicious by Talos, it emits a **Retrospective Alert** and auto-quarantines every host that saw it.", "Point-in-time + Retro", ["350-701", "amp"]),
    ("T4", "SCOR & Security", "DEFINITION", "What is Cisco Talos?", "Cisco's global threat intelligence organization feeding real-time IP/domain/file/Snort/YARA intelligence into FTD, ESA, WSA, Umbrella, Secure Endpoint, and XDR.", "Global CTI backbone", ["350-701", "talos"]),
    ("T4", "SCOR & Security", "DEFINITION", "What is Cisco Secure Workload (formerly Tetration) in 300-745 SDSI?", "Zero-trust micro-segmentation platform discovering live process-to-process app dependencies and enforcing host-level allow-list policies across bare-metal, VMs, and Kubernetes.", "East-West micro-seg", ["300-745", "sdsi"]),
    ("T4", "SCOR & Security", "DEFINITION", "Difference between Symmetric (AES-256-GCM) and Asymmetric (RSA/ECDSA) Cryptography", "Symmetric uses one shared secret key (fast bulk data encryption); Asymmetric uses public/private key pairs (key exchange, digital signatures, X.509 certificates).", "Bulk vs Identity/KEX", ["350-701", "crypto"]),
    ("T4", "SCOR & Security", "DEFINITION", "What is OCSP Stapling vs CRL in X.509 PKI certificate validation?", "CRL downloads a large revoked-cert list periodically; OCSP queries real-time status; **OCSP Stapling** lets the web server attach a CA-signed OCSP response inside the TLS handshake (faster & private).", "PKI revocation", ["350-701", "pki"]),
    ("T4", "SCOR & Security", "DEFINITION", "What is SCEP vs EST (RFC 7030) for automated router X.509 enrollment?", "EST (Enrollment over Secure Transport) is the modern HTTPS/TLS successor to legacy HTTP SCEP, supporting ECDSA keys and automated certificate renewal.", "Modern PKI enrollment", ["350-701", "pki"]),
    ("T4", "SCOR & Security", "DEFINITION", "What is TLS 1.3 security upgrade over TLS 1.2?", "Removes weak static RSA/SHA-1/RC4/CBC ciphers, mandates ephemeral Diffie-Hellman (Perfect Forward Secrecy), encrypts server certificates, and cuts handshake to 1-RTT.", "RFC 8446", ["350-701", "tls"]),
    ("T4", "SCOR & Security", "DEFINITION", "What is BGP RPKI Route Origin Validation (ROV)?", "Cryptographically verifies whether a BGP prefix's origin ASN matches a signed Route Origin Authorization (ROA) to stop BGP hijacks and route leaks.", "Secures Internet routing", ["350-701", "rpki"]),
    ("T4", "SCOR & Security", "DEFINITION", "What is DNSSEC?", "Adds cryptographic digital signatures (`RRSIG`, `DNSKEY`, `DS`) to DNS records to prevent DNS cache poisoning and spoofed answers (authenticity/integrity, NOT encryption).", "Integrity, not privacy", ["350-701", "dnssec"]),
    ("T4", "SCOR & Security", "DEFINITION", "Difference between DoH (DNS over HTTPS) and DoT (DNS over TLS)", "DoT encrypts DNS over dedicated **TCP 853**; DoH encapsulates DNS inside standard **HTTPS TCP 443** (harder for legacy firewalls to distinguish from normal web traffic).", "853 vs 443", ["350-701", "dns"]),
    ("T4", "SCOR & Security", "DEFINITION", "What is Cisco ISE Posture vs Profiling?", "**Profiling** classifies WHAT a device is (iPhone, IP Phone, Printer) passively/actively; **Posture** checks whether a managed endpoint complies with security policy (AV running, disk encrypted, OS patched).", "Identity vs Compliance", ["300-715", "ise"]),
    ("T4", "SCOR & Security", "DEFINITION", "What is Cisco ISE BYOD Onboarding flow?", "User connects to corporate SSID → redirected to ISE MYDevices/BYOD portal → ISE Native Supplicant Provisioning installs a unique per-device X.509 certificate for **EAP-TLS**.", "Cert-based BYOD", ["300-715", "ise"]),
    ("T4", "SCOR & Security", "DEFINITION", "What is Cisco ISE `PassiveID` / `EasyConnect`?", "Learns Windows user-to-IP logins passively from AD WMI/Security Logs, Syslog, or Agent without deploying 802.1X on every port—enabling user-aware firewalling via pxGrid.", "Agentless user-IP mapping", ["300-715", "ise"]),
    ("T4", "SCOR & Security", "DEFINITION", "What is Cisco ISE `TACACS+` Device Admin Policy Set vs Network Access Policy Set?", "Device Admin Policy Sets evaluate TACACS+ shell profiles & command sets (CLI RBAC); Network Access Policy Sets evaluate RADIUS 802.1X/MAB/VPN authorization profiles.", "Separate ISE engines", ["300-715", "ise"]),
    ("T4", "SCOR & Security", "DEFINITION", "What is FTD **Clustering** vs **High Availability (HA)**?", "HA = Active/Standby pair (redundancy only, 1× throughput); **Clustering** = up to 16 Active/Active FTD nodes acting as one logical firewall (scales throughput linearly).", "Redundancy vs Scale", ["300-710", "ftd"]),
    ("T4", "SCOR & Security", "DEFINITION", "What is Cisco Defense Orchestrator (CDO / Security Cloud Control)?", "Cloud-based multi-device management plane for orchestrating policies across ASA, FTD, Meraki MX, and cloud-delivered FMC.", "Cloud firewall mgmt", ["300-710", "ftd"]),
    ("T4", "SCOR & Security", "DEFINITION", "What is **Zero Trust Architecture** (NIST SP 800-207) core tenet?", "'Never trust, always verify'—remove implicit trust based on network location; continuously authenticate user identity, verify device posture, and grant least-privilege per-app access.", "NIST SP 800-207", ["300-740", "zero-trust"]),
    ("T4", "SCOR & Security", "ACRONYM", "What is **SASE** (Secure Access Service Edge)?", "Convergence of cloud-native WAN networking (**Catalyst SD-WAN**) and cloud security (**SSE**: ZTNA, SWG, CASB, FWaaS, DNS) delivered at global edge PoPs.", "SD-WAN + SSE", ["300-740", "sase"]),
    ("T4", "SCOR & Security", "DEFINITION", "What is **CSPM** (Cloud Security Posture Management)?", "Continuously audits AWS/Azure/GCP control planes for misconfigurations (public S3 buckets, overly permissive IAM roles, open `0.0.0.0/0` SSH security groups).", "Cloud hygiene", ["350-701", "cloud-sec"]),
    ("T4", "SCOR & Security", "DEFINITION", "What is **CNAPP** (Cloud-Native Application Protection Platform)?", "Unifies CSPM, CWPP (container/Kubernetes runtime security), IaC scanning, and CIEM (cloud identity entitlement) across cloud workloads.", "Full cloud security", ["300-745", "cloud-sec"]),
    ("T4", "SCOR & Security", "DEFINITION", "What is **DLP** (Data Loss Prevention) in Email/Web/SSE?", "Inspects outbound traffic and SaaS files for sensitive data patterns (SSNs, credit cards, source code, classification labels) to block or encrypt unauthorized exfiltration.", "Protects sensitive data", ["300-740", "dlp"]),
    ("T4", "SCOR & Security", "DEFINITION", "What is **DDoS RTBH** (Remotely Triggered Black Hole) vs **BGP FlowSpec**?", "RTBH drops ALL traffic (good + bad) to the victim `/32` via Null0; FlowSpec surgically filters/rate-limits only the malicious L3/L4 attack signature.", "Coarse vs Surgical DDoS", ["350-701", "ddos"]),
    ("T4", "SCOR & Security", "DEFINITION", "What is **Split-Horizon DNS** security benefit?", "Serves internal private RFC 1918 records only to internal clients while exposing strictly necessary public DMZ records to external internet resolvers.", "Limits recon", ["300-745", "dns"]),
    ("T4", "SCOR & Security", "DEFINITION", "What is **NetFlow v9 / IPFIX** security visibility value?", "Provides lightweight flow metadata (src/dst IP, ports, bytes, duration, TCP flags) across 100% of network segments to detect lateral movement, scanning, and beaconing.", "Behavioral visibility", ["350-701", "netflow"]),
    ("T4", "SCOR & Security", "SYNTAX", "IOS-XE command to verify active 802.1X / MAB sessions on a switch", "`show authentication sessions interface Gi1/0/5 details` (or `show access-session`).", "Verify NAC state", ["300-715", "802.1x"]),
    ("T4", "SCOR & Security", "SYNTAX", "IOS-XE command to verify active IKEv2 and IPsec SAs", "`show crypto ikev2 sa detailed` and `show crypto ipsec sa`.", "Verify VPN tunnels", ["300-730", "ikev2"]),
    ("T4", "SCOR & Security", "SYMPTOM_CAUSE", "Site-to-site IPsec tunnel establishes (`QM_IDLE` / `READY`), packets encrypt (`#pkts encaps` rises), but `#pkts decaps` stays 0", "Return traffic blocked by peer firewall/ACL, missing return route on remote side, or asymmetric NAT stripping ESP/UDP 4500.", "Check remote return path", ["300-730", "ipsec"]),
    ("T4", "SCOR & Security", "SYMPTOM_CAUSE", "802.1X switchport drops client immediately after ISE sends CoA", "Missing `aaa server radius dynamic-author` client entry or mismatched shared key between ISE PSN and Catalyst switch.", "Verify CoA key/IP", ["300-715", "coa"]),
    ("T4", "SCOR & Security", "DEFINITION", "What is **IKEv2 Smart Defaults** on Cisco IOS-XE?", "Built-in default IKEv2 proposal and policy active automatically on IOS-XE (AES-CBC/GCM, SHA-256/512, DH 14/19) unless explicitly disabled with `no crypto ikev2 policy default`.", "IOS-XE IKEv2 default", ["300-730", "ikev2"]),
    ("T4", "SCOR & Security", "DEFINITION", "What is **DMVPN Per-Tunnel QoS**?", "Allows the Hub router to apply distinct egress QoS shaping policies per NHRP-registered spoke dynamically based on each spoke's WAN circuit speed.", "Spoke-specific shaping", ["300-730", "dmvpn"]),
    ("T4", "SCOR & Security", "DEFINITION", "What is **Cisco Secure Firewall Snort 3 Inline Normalization**?", "Reassembles fragmented IP packets and normalizes TCP stream ambiguities before IPS signature matching to stop IDS evasion tricks.", "Anti-evasion", ["300-710", "snort3"]),
    ("T4", "SCOR & Security", "DEFINITION", "What is **ISE TrustSec Matrix** (Source SGT × Destination SGT)?", "2D visual policy grid in Cisco ISE defining Permit, Deny, or custom SGACL contracts for every `(Source SGT, Destination SGT)` cell.", "Role-based micro-seg", ["300-715", "trustsec"]),
    ("T4", "SCOR & Security", "DEFINITION", "What is **Security-by-Design Defense-in-Depth** in 300-745 SDSI?", "Layering independent preventative, detective, and responsive controls (Identity + Endpoint + Network + Cloud + App) so no single control failure results in breach.", "Layered security", ["300-745", "sdsi"]),
    ("T4", "SCOR & Security", "DEFINITION", "Which 7 active concentration exams belong to 2026 CCNP Security (Track 4)?", "`300-710 SNCF`, `300-715 SISE`, `300-720 SESA`, `300-725 SWSA`, `300-730 SVPN`, `300-740 SCAZT`, `300-745 SDSI` (`300-735 SAUTO` retired Feb 2, 2026).", "7 active Security papers", ["350-701", "delta-2026"]),
]


_RAW_FLASHCARDS.extend([
    # ==================== DECK 5: DCCOR, ACI & DCAI (90 cards) ====================
    ("T5", "DCCOR, ACI & DCAI", "PROTOCOL_PORT", "What UDP port does VXLAN (RFC 7348) use, and what is its VNI size and header overhead?", "**UDP 4789**, **24-bit VNI** (16.7 million segments), **+50 bytes** outer header overhead (use `mtu 9216` underlay).", "VXLAN basics", ["350-601", "vxlan"]),
    ("T5", "DCCOR, ACI & DCAI", "PROTOCOL_PORT", "What UDP port does RoCEv2 (DCAI 300-640) use vs Nexus vPC Peer-Keepalive?", "RoCEv2 = **UDP 4791**; Nexus vPC Peer-Keepalive = **UDP 3200**.", "4791 vs 3200", ["300-640", "dcai", "vpc"]),
    ("T5", "DCCOR, ACI & DCAI", "DEFINITION", "Nexus vPC Peer-Link vs Peer-Keepalive Link", "**Peer-Keepalive** (UDP 3200, out-of-band `vrf management`): dual-active heartbeat only, ZERO data. **Peer-Link** (10G/40G/100G trunk): CFS MAC/ARP/IGMP sync + orphan/failed-vPC traffic.", "Never confuse the two!", ["350-601", "vpc"]),
    ("T5", "DCCOR, ACI & DCAI", "DEFINITION", "What is the Nexus vPC Loop Avoidance Rule?", "Traffic arriving across the vPC Peer-Link is NEVER forwarded out any healthy local vPC member port (exceptions: orphan ports or when the peer's leg of that vPC has failed).", "Hardware loop guard", ["350-601", "vpc"]),
    ("T5", "DCCOR, ACI & DCAI", "DEFINITION", "Difference between vPC Type-1 and Type-2 consistency checks", "**Type-1** mismatch (STP mode, native VLAN, MTU) suspends vPC member ports; **Type-2** mismatch (SVI IP, interface descriptions) logs a warning without suspending ports.", "Type-1 suspends!", ["350-601", "vpc"]),
    ("T5", "DCCOR, ACI & DCAI", "DEFINITION", "What does Nexus vPC `peer-gateway` enable?", "Allows each vPC peer to locally route packets destined to the OTHER vPC peer's physical SVI MAC address (preventing drops from non-RFC NAS/load-balancer appliances).", "vPC best practice", ["350-601", "vpc"]),
    ("T5", "DCCOR, ACI & DCAI", "DEFINITION", "What does Nexus vPC `peer-switch` enable?", "Makes both vPC peers present the EXACT same Spanning Tree Bridge ID so downstream STP sees a single virtual root bridge and avoids reconvergence on peer failure.", "Unified STP Bridge ID", ["350-601", "vpc"]),
    ("T5", "DCCOR, ACI & DCAI", "DEFINITION", "What does Nexus vPC `auto-recovery` do?", "If both vPC peers reload and only one comes back up, `auto-recovery` waits (default 240s) and brings up the surviving peer's vPC ports automatically.", "Power-outage recovery", ["350-601", "vpc"]),
    ("T5", "DCCOR, ACI & DCAI", "DEFINITION", "What happens when a vPC Peer-Link dies while Peer-Keepalive stays UP?", "The **vPC Secondary** suspends all of its vPC member ports and SVIs so traffic flows cleanly through the healthy vPC Primary without split-brain drops.", "Secondary yields", ["300-615", "vpc"]),
    ("T5", "DCCOR, ACI & DCAI", "DEFINITION", "What happens when ONLY the vPC Peer-Keepalive link fails while Peer-Link stays UP?", "Zero data-plane disruption! Traffic keeps forwarding normally over all vPCs; only a Syslog warning alerts the operator to fix the out-of-band keepalive link.", "No outage on keepalive loss", ["300-615", "vpc"]),
    ("T5", "DCCOR, ACI & DCAI", "DEFINITION", "All 5 VXLAN BGP EVPN Route Types (RFC 8365)", "RT1: Ethernet A-D (ESI); RT2: MAC/IP Host; RT3: IMET (BUM IR); RT4: Ethernet Segment (DF); RT5: IP Prefix (L3 Subnets).", "1-AD, 2-MAC/IP, 3-BUM, 4-DF, 5-Subnet", ["350-601", "evpn"]),
    ("T5", "DCCOR, ACI & DCAI", "DEFINITION", "Difference between VXLAN EVPN Symmetric IRB and Asymmetric IRB", "Asymmetric IRB requires configuring BOTH source & destination VLANs on every leaf; **Symmetric IRB** (Cisco standard) routes across a dedicated **L3 VNI (`associate-vrf`)** per VRF, scaling far better.", "L3 VNI per VRF", ["350-601", "evpn"]),
    ("T5", "DCCOR, ACI & DCAI", "DEFINITION", "How does VXLAN EVPN Distributed Anycast Gateway work?", "Every leaf configures the identical SVI IP + global `fabric forwarding anycast-gateway-mac` so VMs vMotioning between racks keep their exact same local default gateway.", "Seamless VM mobility", ["350-601", "evpn"]),
    ("T5", "DCCOR, ACI & DCAI", "DEFINITION", "How does VXLAN EVPN **ARP Suppression** (`suppress-arp`) work?", "Leaves intercept local host ARP Requests and answer locally from their BGP EVPN Route Type 2 MAC+IP cache instead of flooding ARP broadcasts across the fabric.", "Cuts fabric BUM traffic", ["350-601", "evpn"]),
    ("T5", "DCCOR, ACI & DCAI", "DEFINITION", "Two VXLAN BUM (Broadcast, Unknown Unicast, Multicast) replication modes", "1. **Multicast Underlay** (PIM ASM/BiDir `mcast-group` per VNI — best scale) and 2. **Ingress (Head-End) Replication** (EVPN RT3 unicast copies — simpler underlay).", "Mcast vs Ingress Rep", ["350-601", "vxlan"]),
    ("T5", "DCCOR, ACI & DCAI", "SYMPTOM_CAUSE", "vPC-attached servers on VXLAN EVPN suffer 50% packet loss and rapid remote-leaf MAC flaps", "Missing identical **secondary `/32` IP address** (Anycast VTEP IP) on `loopback1` (`nve1` source-interface) across both vPC peer leaves!", "Shared secondary loopback", ["300-615", "vxlan", "vpc"]),
    ("T5", "DCCOR, ACI & DCAI", "SYNTAX", "NX-OS commands to verify VXLAN NVE peers, VNI mappings, and BGP EVPN routes", "`show nve peers`, `show nve vni`, `show bgp l2vpn evpn`, and `show l2route evpn mac all`.", "VXLAN debug commands", ["300-615", "vxlan"]),
    ("T5", "DCCOR, ACI & DCAI", "DEFINITION", "What is VXLAN EVPN Multi-Site Border Gateway (BGW)?", "Terminates local site VXLAN/EVPN tunnels and re-encapsulates cross-site traffic over an L3 DCI, isolating BUM storms and maintaining separate per-site failure domains.", "300-610 DCID", ["300-610", "multisite"]),
    ("T5", "DCCOR, ACI & DCAI", "DEFINITION", "What is Cisco ACI logical policy hierarchy?", "`Tenant` → `VRF` (Context) → `Bridge Domain (BD)` → `Application Profile` → `Endpoint Group (EPG)` (linked via Provider/Consumer `Contracts`).", "TV-BAE", ["300-620", "aci"]),
    ("T5", "DCCOR, ACI & DCAI", "DEFINITION", "Three built-in default Tenants in every Cisco ACI fabric", "**`common`** (shared services accessible by all tenants), **`infra`** (fabric underlay/VTEP/DHCP), and **`mgmt`** (in-band/out-of-band switch/APIC management).", "common / infra / mgmt", ["300-620", "aci"]),
    ("T5", "DCCOR, ACI & DCAI", "DEFINITION", "Cisco ACI Access Policy chain (VLAN to Switch)", "`VLAN Pool` → `Domain (Phys/VMM/L3)` → `AAEP` → `Interface Policy Group` → `Interface Profile` → `Switch Profile`.", "AAEP is the glue", ["300-620", "aci"]),
    ("T5", "DCCOR, ACI & DCAI", "ACRONYM", "What is COOP (Council of Oracle Protocol) in Cisco ACI?", "Runs between ACI Leaf switches and Spine switches to keep Spine Hardware Proxy tables updated with all fabric endpoint MAC/IP-to-VTEP locations.", "Spine proxy sync", ["300-620", "aci"]),
    ("T5", "DCCOR, ACI & DCAI", "DEFINITION", "What is the Cisco ACI Underlay routing protocol and Spine-to-Leaf discovery protocol?", "Underlay IGP = **IS-IS** (auto-provisioned in `infra` tenant); discovery/VTEP addressing = **LLDP + DHCP** from APIC.", "Auto-built IS-IS", ["300-620", "aci"]),
    ("T5", "DCCOR, ACI & DCAI", "DEFINITION", "Default traffic behavior between two EPGs in the same Cisco ACI Bridge Domain", "**DENIED by default** (when VRF is in `enforced` mode) until one EPG provides and the other consumes a **Contract** (Subject → Filter).", "Zero-trust whitelist", ["300-620", "aci"]),
    ("T5", "DCCOR, ACI & DCAI", "DEFINITION", "What is a Cisco ACI `pcTag` (Class ID)?", "16-bit identifier assigned per EPG and carried inside the ACI VXLAN header (`iVXLAN`) so leaf TCAM zoning-rules enforce Contracts in hardware.", "`show zoning-rule`", ["300-620", "aci"]),
    ("T5", "DCCOR, ACI & DCAI", "DEFINITION", "What are Cisco ACI Bridge Domain forwarding options: `Hardware Proxy` vs `Flood`?", "`Hardware Proxy` (default): unknown unicast is sent to Spine COOP proxy (no L2 flooding); `Flood`: floods unknown unicast across the BD (needed for silent hosts/clusters).", "BD L2 Unknown Unicast", ["300-620", "aci"]),
    ("T5", "DCCOR, ACI & DCAI", "DEFINITION", "What is a Cisco ACI **L3Out**?", "Logical external routed domain connecting an ACI Tenant VRF to external routers/firewalls via OSPF, EIGRP, BGP, or Static routes (using an External EPG `l3extInstP` + Contract).", "External L3 gateway", ["300-620", "aci"]),
    ("T5", "DCCOR, ACI & DCAI", "DEFINITION", "What is Cisco ACI **VMM Integration** (VMware vCenter / OpenShift / K8s)?", "APIC connects via API to vCenter/K8s to auto-create Distributed Virtual Switches (DVS), port-groups per EPG, and dynamically push VLAN encapsulations only to leaves where VMs live.", "Dynamic VM-to-EPG binding", ["300-620", "aci"]),
    ("T5", "DCCOR, ACI & DCAI", "DEFINITION", "Difference between Cisco ACI **Multi-Pod** and **Multi-Site** (300-630 DCACIA)", "**Multi-Pod**: single APIC cluster managing multiple pods over an IPN (shared fault domain); **Multi-Site**: independent APIC clusters per site orchestrated by **NDO** over an ISN (isolated fault domains).", "Single APIC vs Multi-APIC", ["300-630", "aci"]),
    ("T5", "DCCOR, ACI & DCAI", "DEFINITION", "What is Cisco ACI **Symmetric PBR** in Service Graphs?", "Hashes both client→server and server→client packets onto the identical stateful firewall/ADC node inside an active-active PBR pool to prevent asymmetric drops.", "300-630 DCACIA", ["300-630", "aci"]),
    ("T5", "DCCOR, ACI & DCAI", "DEFINITION", "What is Cisco ACI **vzAny**?", "Represents ALL EPGs inside a specific VRF, simplifying contract consumption/provision to shared services (DNS/AD/NTP) without exhausting leaf TCAM.", "Saves TCAM entries", ["300-630", "aci"]),
    ("T5", "DCCOR, ACI & DCAI", "DEFINITION", "What is Cisco ACI **Micro-EPG (uSeg)**?", "Dynamically classifies endpoints into isolated micro-segments based on VM attributes (IP, MAC, VM Name, OS, vCenter tag) instead of static VLANs.", "Dynamic micro-seg", ["300-630", "aci"]),
    ("T5", "DCCOR, ACI & DCAI", "DEFINITION", "What is **Cisco 300-640 DCAI** (GA February 2026)?", "New CCNP Data Center concentration: *Implementing AI Solutions on Cisco Data Center Infrastructure* — covering AI PODs, UCS X-Series GPU servers, lossless RoCEv2/PFC/ECN/DCQCN fabrics, and Nexus Dashboard AI telemetry.", "GA Feb 2026!", ["300-640", "dcai", "delta-2026"]),
    ("T5", "DCCOR, ACI & DCAI", "DEFINITION", "Why does AI distributed training require **Lossless Ethernet** for RoCEv2?", "RoCEv2 uses go-back-N recovery; even a tiny 0.1% packet drop stalls GPU NCCL All-Reduce collectives and slashes expensive GPU cluster utilization.", "Zero-loss GPU fabric", ["300-640", "dcai"]),
    ("T5", "DCCOR, ACI & DCAI", "DEFINITION", "IEEE standard and operation of **PFC (Priority Flow Control)**", "**IEEE 802.1Qbb** — pauses ONLY a designated CoS priority queue (e.g., CoS 3 for RoCEv2) hop-by-hop via `XOFF`/`XON` frames without pausing control or best-effort traffic.", "Per-CoS PAUSE", ["300-640", "dcai", "pfc"]),
    ("T5", "DCCOR, ACI & DCAI", "DEFINITION", "IETF RFC and bit encoding of **ECN (Explicit Congestion Notification)**", "**RFC 3168** — uses the 2 LSBs of the IP TOS/Traffic Class byte: `00`=Non-ECT, `10`/`01`=ECT (ECN-Capable), **`11`=CE (Congestion Experienced)** marked by congested switches.", "11 = Congestion Experienced", ["300-640", "dcai", "ecn"]),
    ("T5", "DCCOR, ACI & DCAI", "CLOZE", "In a DCAI RoCEv2 AI Fabric, WRED ECN thresholds MUST be configured {{LOWER than}} PFC `XOFF` thresholds so {{DCQCN CNP throttling}} fires before hop-by-hop link pausing.", "LOWER than / DCQCN CNP throttling.", "Golden DCAI tuning rule", ["300-640", "dcai"]),
    ("T5", "DCCOR, ACI & DCAI", "DEFINITION", "Three steps of **DCQCN** (Data Center Quantized Congestion Notification) closed-loop control", "1. Switch marks ECN `11` (CE) via WRED; 2. **Receiver NIC** sends a **CNP** back to Sender NIC; 3. **Sender NIC** smoothly cuts injection rate and gradually ramps up via timers/byte counters.", "Switch → Receiver → Sender", ["300-640", "dcai", "dcqcn"]),
    ("T5", "DCCOR, ACI & DCAI", "DEFINITION", "What problem does **PFC Watchdog** solve in Nexus 9000 AI fabrics?", "Detects a wedged GPU NIC sending continuous PFC PAUSE frames (PFC deadlock / pause storm) and auto-drops stalled frames on that port after the watchdog timer (`100 ms`) to protect the cluster.", "Stops pause storms", ["300-640", "dcai", "pfc"]),
    ("T5", "DCCOR, ACI & DCAI", "DEFINITION", "What is a **Rail-Optimized Clos Topology** in GPU AI clusters (300-640 DCAI)?", "Wires GPU `k` (e.g., GPU 0..7) on every server to Rail `k` leaf switch so NCCL All-Reduce collectives between matching GPU indices complete in a single leaf hop without crossing spines.", "Single-hop GPU collectives", ["300-640", "dcai"]),
    ("T5", "DCCOR, ACI & DCAI", "DEFINITION", "Why do AI GPU fabrics replace static 5-tuple ECMP with **Dynamic Load Balancing (DLB) / Flowlet Switching**?", "NCCL training creates few massive low-entropy **elephant flows** that collide under static 5-tuple hashing (hash polarization); DLB/flowlet steers bursts dynamically onto least-loaded spine links.", "Fixes hash polarization", ["300-640", "dcai", "dlb"]),
    ("T5", "DCCOR, ACI & DCAI", "DEFINITION", "What is **In-Network Collective Offload / Spraying** vs standard RoCEv2?", "Packet spraying distributes packets across all spine paths with NIC out-of-order reassembly (supported by Ultra Ethernet / modern AI NICs) to reach ~95%+ fabric utilization.", "Next-gen AI fabric", ["300-640", "dcai"]),
    ("T5", "DCCOR, ACI & DCAI", "DEFINITION", "Why is **MTU 9216** (switch) / **MTU 9000** (NIC) mandatory on a DCAI RoCEv2 fabric?", "RoCEv2 optimal RDMA message payload is 4096 bytes (+headers ≈ 4150B); 1500-byte MTU cuts payload to 1024B and causes massive packet-rate overhead.", "4 KB RDMA payload", ["300-640", "dcai"]),
    ("T5", "DCCOR, ACI & DCAI", "DEFINITION", "Three separate networks in a Cisco AI POD (300-640 DCAI)", "1. **GPU Backend Fabric** (lossless 400G/800G RoCEv2), 2. **Storage Fabric** (high-speed NVMe-oF/GPUDirect Storage), 3. **Frontend & OOB Management** (Kubernetes/user/IPMI).", "Strict traffic isolation", ["300-640", "dcai"]),
    ("T5", "DCCOR, ACI & DCAI", "DEFINITION", "What is **GPUDirect RDMA**?", "Allows a high-speed NIC (400G/800G) to read/write directly to/from **GPU HBM memory** over PCIe without bouncing through host CPU RAM, cutting latency dramatically.", "NIC ↔ GPU HBM direct", ["300-640", "dcai"]),
    ("T5", "DCCOR, ACI & DCAI", "ACRONYM", "What is **NCCL** (NVIDIA Collective Communications Library) in AI cluster traffic patterns?", "Multi-GPU collective library driving All-Reduce, All-Gather, Reduce-Scatter, and All-to-All (MoE) synchronized bursts across NVLink (intra-node) and RoCEv2 (inter-node).", "AI traffic generator", ["300-640", "dcai"]),
    ("T5", "DCCOR, ACI & DCAI", "DEFINITION", "What is **Pre-FEC BER** in Nexus Dashboard Insights AI Fabric optical monitoring?", "Measures bit errors BEFORE Forward Error Correction on 400G/800G OSFP/QSFP-DD optics—predicting failing transceivers or dirty fiber before CRC drops stall a training job!", "Proactive optical health", ["300-640", "dcai"]),
    ("T5", "DCCOR, ACI & DCAI", "DEFINITION", "What is **Cisco Silicon One** role in Nexus 9000 AI switches (e.g., Nexus 9364E-SG2 / 9800)?", "Unified high-radix 51.2 Tbps ASIC offering deep shared buffers, line-rate 400G/800G, DLB/flowlet load balancing, and wire-speed PFC/ECN telemetry for AI fabrics.", "51.2T AI switching ASIC", ["300-640", "dcai"]),
    ("T5", "DCCOR, ACI & DCAI", "DEFINITION", "What is **NVMe over Fabrics (NVMe-oF)** (`NVMe/TCP`, `NVMe/RoCEv2`, `NVMe/FC`)?", "Extends ultra-low-latency NVMe flash storage protocols across Ethernet (TCP or RoCEv2) or Fibre Channel networks for AI datasets and high-IOPS databases.", "Modern DC storage", ["350-601", "300-640", "storage"]),
    ("T5", "DCCOR, ACI & DCAI", "DEFINITION", "Fibre Channel port types: `N_Port`, `F_Port`, `E_Port`, `TE_Port`, `NP_Port`", "`N_Port`=host/storage node; `F_Port`=switch port facing N_Port; `E_Port`=ISL between FC switches; `TE_Port`=trunking ISL carrying multiple VSANs; `NP_Port`=NPV edge uplink.", "FC port alphabet", ["350-601", "san"]),
    ("T5", "DCCOR, ACI & DCAI", "DEFINITION", "Fibre Channel well-known addresses `0xFFFFFE`, `0xFFFFFC`, `0xFFFFFA`", "`0xFFFFFE` = Fabric Login (FLOGI); `0xFFFFFC` = Fabric Name Server (PLOGI); `0xFFFFFA` = Management Server.", "FE / FC / FA", ["350-601", "san"]),
    ("T5", "DCCOR, ACI & DCAI", "DEFINITION", "Fibre Channel login order (`FLOGI` → `PLOGI` → `PRLI`)", "1. `FLOGI` (get 24-bit FCID from switch), 2. `PLOGI` (login to Name Server + target N_Port), 3. `PRLI` (SCSI/NVMe process login).", "3-step FC login", ["350-601", "san"]),
    ("T5", "DCCOR, ACI & DCAI", "DEFINITION", "What is **FSPF** (Fabric Shortest Path First) in Fibre Channel?", "Link-state routing protocol (analogous to OSPF) that computes shortest-path routes between Fibre Channel switches (Domain IDs) across E_Ports/TE_Ports.", "FC routing protocol", ["350-601", "san"]),
    ("T5", "DCCOR, ACI & DCAI", "DEFINITION", "Difference between **NPV** and **NPIV** in Cisco SAN fabrics", "**NPV** runs on edge switches (UCS FI — consumes ZERO Domain IDs); **NPIV** (`feature npiv`) runs on upstream core MDS switches to assign multiple FCIDs on one F_Port.", "Edge=NPV, Core=NPIV", ["350-601", "san"]),
    ("T5", "DCCOR, ACI & DCAI", "DEFINITION", "What is **FCoE** (Fibre Channel over Ethernet) EtherType and FIP?", "Encapsulates FC frames directly in L2 Ethernet (**EtherType `0x8906`**) using **FIP (`0x8914`)** for discovery/FLOGI over lossless DCB (PFC + ETS) Ethernet.", "0x8906 & 0x8914", ["350-601", "fcoe"]),
    ("T5", "DCCOR, ACI & DCAI", "DEFINITION", "Difference between Basic Zoning and **Enhanced Zoning** on Cisco MDS", "Enhanced Zoning (`zone mode enhanced vsan X`) adds fabric-wide session locking, single-command distribution, atomic commit, and Smart Zoning compatibility.", "Always prefer Enhanced", ["350-601", "san"]),
    ("T5", "DCCOR, ACI & DCAI", "DEFINITION", "What is **Cisco Smart Zoning**?", "Tags zone members as `initiator`, `target`, or `both` inside a single zone so initiators talk ONLY to targets (never initiator-to-initiator), drastically cutting SAN TCAM usage.", "Single-zone TCAM saver", ["350-601", "san"]),
    ("T5", "DCCOR, ACI & DCAI", "DEFINITION", "What is **Buffer-to-Buffer (BB) Credit Starvation** in Fibre Channel (`300-615 DCIT`)?", "A slow-drain storage device fails to return `R_RDY` flow-control primitives fast enough, exhausting BB credits upstream and causing cascading SAN congestion.", "Slow-drain diagnostics", ["300-615", "san"]),
    ("T5", "DCCOR, ACI & DCAI", "DEFINITION", "What is **Cisco UCS X-Series Modular System** managed by **Intersight**?", "Cloud-managed modular compute chassis eliminating legacy midplane airflow barriers with X-Fabric PCIe/GPU connectivity and stateless Intersight Server Profiles.", "Modern UCS compute", ["350-601", "ucs"]),
    ("T5", "DCCOR, ACI & DCAI", "DEFINITION", "What is **UCS Fabric Interconnect (FI) End-Host Mode** vs **Switch Mode**?", "**End-Host Mode** (default): FI acts like a giant dual-homed NIC/NPV proxy—zero STP on uplinks, fast failover via pin groups; **Switch Mode**: FI runs full STP/FC switching.", "End-Host = default", ["350-601", "ucs"]),
    ("T5", "DCCOR, ACI & DCAI", "DEFINITION", "What is a **UCS Fabric Failover** vNIC setting?", "Allows the Fabric Interconnect to transparently fail a vNIC from FI-A to FI-B in hardware (issuing gratuitous ARP) without requiring OS-level NIC teaming.", "Hardware vNIC HA", ["350-601", "ucs"]),
    ("T5", "DCCOR, ACI & DCAI", "DEFINITION", "What is **Cisco Intersight Managed Mode (IMM)** vs legacy UCS Manager?", "IMM unifies UCS X-Series/C-Series/FI management under cloud or on-prem Cisco Intersight SaaS/Appliance with uniform REST/Terraform APIs.", "Modern UCS control", ["350-601", "intersight"]),
    ("T5", "DCCOR, ACI & DCAI", "SYNTAX", "NX-OS command to check vPC operational status and Type-1 consistency mismatches", "`show vpc` and `show vpc consistency-parameters global`.", "First vPC debug steps", ["300-615", "vpc"]),
    ("T5", "DCCOR, ACI & DCAI", "SYNTAX", "NX-OS command to create a config checkpoint and roll back atomically", "`checkpoint PRE_CHG` and `rollback running-config checkpoint PRE_CHG atomic`.", "NX-OS safe rollback", ["350-601", "nx-os"]),
    ("T5", "DCCOR, ACI & DCAI", "SYNTAX", "NX-OS command to inspect hardware PFC pause frames and ECN marked packets", "`show interface priority-flow-control` and `show queuing interface ethernet1/1`.", "DCAI RoCEv2 verify", ["300-640", "dcai"]),
    ("T5", "DCCOR, ACI & DCAI", "SYNTAX", "NX-OS command to view active feature licenses/modules enabled on a Nexus 9000", "`show feature`", "Remember `feature bgp/vpc/nv overlay`!", ["350-601", "nx-os"]),
    ("T5", "DCCOR, ACI & DCAI", "SYNTAX", "ACI Leaf CLI commands to inspect endpoints and hardware contract rules", "`show endpoint` and `show zoning-rule` (or `moquery -c fvTenant`).", "ACI leaf CLI", ["300-620", "aci"]),
    ("T5", "DCCOR, ACI & DCAI", "DEFINITION", "What is **NX-OS Virtual Device Context (VDC)** vs **VRF**?", "VDC (Nexus 7000) virtualizes the entire physical switch into isolated control/data planes; Nexus 9000 does NOT use VDCs and relies on VRF/VXLAN/ACI instead.", "N7K only, not N9K", ["350-601", "nx-os"]),
    ("T5", "DCCOR, ACI & DCAI", "DEFINITION", "What is **BGP Unnumbered (RFC 5549)** in modern Nexus Clos underlays?", "Uses IPv6 link-local addresses (`FE80::`) discovered via Router Advertisements to establish eBGP IPv4/EVPN sessions between spines and leaves with ZERO `/30` or `/31` transit IP allocation!", "Zero-IP Clos underlay", ["300-610", "bgp"]),
    ("T5", "DCCOR, ACI & DCAI", "DEFINITION", "What does `bestpath as-path multipath-relax` enable in an eBGP Spine-Leaf fabric?", "Allows BGP ECMP load balancing across multiple spine switches even when paths have different AS_PATH sequences of equal length (essential in per-leaf/per-spine eBGP Clos).", "eBGP Clos ECMP", ["300-640", "bgp"]),
    ("T5", "DCCOR, ACI & DCAI", "DEFINITION", "What is **Anycast RP** (with MSDP or PIM Anycast-RP) in a VXLAN Multicast Underlay?", "Configures an identical `/32` RP loopback IP on all Spine switches so leaves always hash to the closest Spine RP with instant ECMP failover.", "Resilient VXLAN underlay", ["300-610", "multicast"]),
    ("T5", "DCCOR, ACI & DCAI", "DEFINITION", "What is **Nexus NX-OS Patching (SMU — Software Maintenance Upgrade)**?", "Installs targeted bug/security fixes onto NX-OS dynamically without a full image upgrade or reload.", "Minimal-downtime patch", ["350-601", "nx-os"]),
    ("T5", "DCCOR, ACI & DCAI", "DEFINITION", "What is **Nexus Dashboard Insights (NDI) Pre-Change Analysis**?", "Runs formal mathematical network-verification models on proposed ACI/NX-OS changes to predict compliance/reachability impacts BEFORE pushing to production.", "Digital twin verification", ["300-610", "ndi"]),
    ("T5", "DCCOR, ACI & DCAI", "DEFINITION", "What is **FEX (Fabric Extender — Nexus 2000)** Straight-Through vs Active-Active topology?", "Acts as a remote line card to parent Nexus switches (no local switching!); never connect a downstream switch running STP to a FEX host port (BPDU Guard always on).", "Remote line card", ["350-601", "nx-os"]),
    ("T5", "DCCOR, ACI & DCAI", "DEFINITION", "What is **Spanning Tree Bridge Assurance** on Nexus NX-OS?", "Enabled by default on `spanning-tree port type network` (such as vPC Peer-Links); requires BPDUs in BOTH directions on every link, blocking any port that stops receiving BPDUs.", "Always on Peer-Link", ["350-601", "vpc"]),
    ("T5", "DCCOR, ACI & DCAI", "DEFINITION", "What is **ETS (Enhanced Transmission Selection, IEEE 802.1Qaz)** in DCB?", "Guarantees minimum bandwidth percentages across traffic groups (e.g., 50% RoCEv2/FCoE, 40% LAN, 10% control) while allowing unused bandwidth sharing.", "DCB bandwidth guarantee", ["350-601", "300-640", "dcb"]),
    ("T5", "DCCOR, ACI & DCAI", "DEFINITION", "What is **DCBX (Data Center Bridging Exchange)**?", "LLDP-based TLV extension automatically negotiating PFC, ETS, and FCoE/RoCEv2 CoS parameters between Nexus switches and CNA/GPU NICs.", "Auto-negotiates DCB", ["350-601", "dcb"]),
    ("T5", "DCCOR, ACI & DCAI", "DEFINITION", "What is **Cisco ACI Transit Routing**?", "Allows an ACI fabric to route traffic between two external L3Outs (e.g., WAN L3Out ↔ Legacy DC L3Out) by enabling `Export Route Control` / route-leaking across the fabric.", "300-630 DCACIA", ["300-630", "aci"]),
    ("T5", "DCCOR, ACI & DCAI", "DEFINITION", "What is **Cisco ACI Golf (BGP EVPN L3Out)** vs standard L3Out?", "Decouples external PE routers from ACI Border Leaves using MP-BGP EVPN over an IP core so Border Leaves need far fewer per-VRF subinterfaces.", "300-630 DCACIA", ["300-630", "aci"]),
    ("T5", "DCCOR, ACI & DCAI", "DEFINITION", "What is **Cisco ACI Endpoint Loop Protection / Rogue Endpoint Control**?", "Detects rapid MAC/IP flapping across ports/leaves and automatically freezes or quarantines the rogue endpoint before it destabilizes fabric COOP/forwarding tables.", "ACI fabric stability", ["300-620", "aci"]),
    ("T5", "DCCOR, ACI & DCAI", "DEFINITION", "What is **Nexus 9000 TRM (Tenant Routed Multicast)**?", "Enables native L3 IP multicast routing across a VXLAN BGP EVPN fabric using MVPN Route Types and Anycast RP inside tenant VRFs.", "Multicast over VXLAN", ["300-610", "vxlan"]),
    ("T5", "DCCOR, ACI & DCAI", "DEFINITION", "What is **VXLAN EVPN Host Mobility Sequence Number**?", "MP-BGP Extended Community incrementing whenever a VM vMotions to a new leaf—telling old leaves to withdraw stale Route Type 2 entries immediately.", "Instant VM move update", ["350-601", "evpn"]),
    ("T5", "DCCOR, ACI & DCAI", "DEFINITION", "What is **iSCSI Multipathing (MPIO)** vs EtherChannel/LACP for IP storage?", "Storage best practice prefers **MPIO** across separate L2/L3 subnets (each initiator/target path independently tracked) over a single LACP bundle for deterministic I/O failover.", "MPIO > LACP for iSCSI", ["300-610", "storage"]),
    ("T5", "DCCOR, ACI & DCAI", "DEFINITION", "What is **Cisco HyperFlex / Nutanix on UCS** HCI networking requirement?", "Requires jumbo MTU 9000 on dedicated east-west storage replication VLANs, low latency, and redundant FI A/B paths.", "HCI networking", ["300-610", "ucs"]),
    ("T5", "DCCOR, ACI & DCAI", "DEFINITION", "What is **AI Inference vs AI Training** network traffic profile in 300-640 DCAI?", "**Training** generates huge synchronized all-to-all/all-reduce elephant bursts over lossless RoCEv2 Backend; **Inference** generates latency-sensitive north-south API requests + KV-cache/RAG lookups.", "Training vs Inference", ["300-640", "dcai"]),
    ("T5", "DCCOR, ACI & DCAI", "DEFINITION", "What is **Cooling & Power Density** design impact of GPU AI Racks in 300-640 DCAI?", "Modern 8-GPU liquid-cooled/high-density AI racks draw 40–120+ kW per cabinet (vs 8–15 kW traditional compute), requiring direct-to-chip liquid cooling or rear-door heat exchangers.", "AI facility design", ["300-640", "dcai"]),
    ("T5", "DCCOR, ACI & DCAI", "DEFINITION", "What is **Ultra Ethernet Consortium (UEC)** direction relevant to DCAI 2026?", "Industry open standard evolving Ethernet for massive AI clusters with native packet spraying, selective retransmission, and modern congestion control beyond legacy RoCEv2.", "Future of AI Ethernet", ["300-640", "dcai"]),
    ("T5", "DCCOR, ACI & DCAI", "DEFINITION", "What is **Nexus 9000 `hardware qos ns-buffer-profile burst-optimized`**?", "Allocates dynamic shared switch buffer pools aggressively to absorb intense AI/storage microbursts without triggering premature tail drops.", "AI/storage buffer tuning", ["300-640", "dcai"]),
    ("T5", "DCCOR, ACI & DCAI", "DEFINITION", "What is **Cisco ACI Contracts: Reverse Filter Ports**?", "Checked by default so a single stateful/bidirectional filter (e.g., TCP dst 443) automatically installs the reverse permit rule (TCP src 443) in TCAM without duplicating filters.", "TCAM efficiency", ["300-620", "aci"]),
    ("T5", "DCCOR, ACI & DCAI", "DEFINITION", "Which 6 active concentration exams belong to 2026 CCNP Data Center (Track 5)?", "`300-610 DCID`, `300-615 DCIT`, `300-620 DCACI`, `300-630 DCACIA`, `300-635 DCNAUTO`, and **`300-640 DCAI`** (GA Feb 2026).", "6 active DC concentrations", ["350-601", "delta-2026"]),

    # ==================== DECK 6: SPCOR & SR-MPLS (75 cards) ====================
    ("T6", "SPCOR & SR-MPLS", "DEFINITION", "IOS-XR Two-Stage Commit Model", "Configuration edits remain strictly in a staging target buffer until `commit` (or `commit confirmed <sec>`). No `write memory` is needed—`commit` persists automatically.", "Never forget `commit`!", ["350-501", "ios-xr"]),
    ("T6", "SPCOR & SR-MPLS", "SYMPTOM_CAUSE", "IOS-XR eBGP session is `Established`, yet 0 routes are sent and 0 routes are received", "Cisco IOS-XR enforces RFC 8212 default-deny on eBGP peers; explicit `route-policy <name> in` AND `route-policy <name> out` MUST be applied!", "Mandatory XR RPL", ["350-501", "ios-xr", "bgp"]),
    ("T6", "SPCOR & SR-MPLS", "SYNTAX", "IOS-XR command to commit safely with 60-second auto-rollback and to roll back the last commit", "`commit confirmed 60` (then `commit` to confirm) and `rollback configuration last 1`.", "SP lifesaver", ["350-501", "ios-xr"]),
    ("T6", "SPCOR & SR-MPLS", "SYNTAX", "IOS-XR command to preview uncommitted staging edits before committing", "`show configuration` (or `show configuration commit changes last 1` after commit).", "Check before commit", ["350-501", "ios-xr"]),
    ("T6", "SPCOR & SR-MPLS", "DEFINITION", "Why do Service Providers prefer **IS-IS** over OSPF for large MPLS/SR core networks?", "Runs directly over L2 (CLNS, immune to IP DoS), uses extensible TLVs (easily carries SR-MPLS/SRv6/IPv6 in one protocol), and avoids OSPF's strict Area 0 ABR bottleneck.", "L2 CLNS + TLVs", ["350-501", "isis"]),
    ("T6", "SPCOR & SR-MPLS", "DEFINITION", "IS-IS NET Address Anatomy (`49.0001.1921.6800.1001.00`)", "`49.0001` = AFI + Area ID; `1921.6800.1001` = 6-byte unique System ID; `00` = 1-byte NSEL (always `00` on routers).", "Area + 6B SysID + 00", ["350-501", "isis"]),
    ("T6", "SPCOR & SR-MPLS", "DEFINITION", "IS-IS Level-1 vs Level-2 vs Level-1-2 routers", "L1 = intra-area only (uses ATT-bit default to nearest L1/L2); L2 = inter-area backbone; L1/L2 = area border router bridging L1 and L2.", "L2 = backbone", ["350-501", "isis"]),
    ("T6", "SPCOR & SR-MPLS", "DEFINITION", "Difference between IS-IS **DIS** and OSPF **DR**", "IS-IS DIS (Designated Intermediate System) has **preemption ON** (highest priority/SNPA wins immediately), **NO Backup DIS**, and forms full adjacencies with all LAN routers.", "Preempts, no BDIS", ["350-501", "isis"]),
    ("T6", "SPCOR & SR-MPLS", "CLOZE", "In IOS-XR IS-IS, {{`metric-style wide`}} is strictly required to carry Segment Routing Prefix-SID/Adj-SID TLVs and MPLS-TE extensions.", "`metric-style wide`", "Mandatory SR TLV command", ["350-501", "isis", "sr-mpls"]),
    ("T6", "SPCOR & SR-MPLS", "CLOZE", "Cisco's default Segment Routing Global Block (SRGB) is {{16000–23999}}; a `prefix-sid index 15` yields MPLS label {{16015}}.", "16000–23999 / 16015.", "SRGB + Index", ["350-501", "sr-mpls"]),
    ("T6", "SPCOR & SR-MPLS", "DEFINITION", "Difference between a Segment Routing **Prefix-SID (Node-SID)** and **Adjacency-SID**", "**Prefix-SID**: globally significant label from SRGB steering along ECMP shortest path to a node; **Adj-SID**: locally significant label from SRLB forcing a packet out one exact local interface.", "Global vs Local SID", ["350-501", "sr-mpls"]),
    ("T6", "SPCOR & SR-MPLS", "DEFINITION", "How does **TI-LFA** achieve 100% topology coverage and <50 ms failover?", "Pre-computes a loop-free repair path along the exact **post-convergence shortest path** using 1–2 SR Prefix/Adj SIDs pushed onto packets during link/node failure.", "Zero RSVP-TE state!", ["350-501", "ti-lfa"]),
    ("T6", "SPCOR & SR-MPLS", "DEFINITION", "What is **SR-TE On-Demand Next-Hop (ODN) & Automated Steering**?", "Egress PE colors BGP routes via a **BGP Color Extended Community**; ingress PE dynamically creates an SR-TE policy matching `(Color, Next-Hop)` for SLA-specific forwarding (e.g., low-latency).", "Color-driven TE", ["300-510", "sr-te"]),
    ("T6", "SPCOR & SR-MPLS", "DEFINITION", "What is **IGP Flexible Algorithm (Flex-Algo, RFC 9350)**?", "Computes customized SPF topologies (e.g., Flex-Algo 128 = minimum IGP delay, avoiding high-loss links) directly inside IS-IS/OSPF using dedicated Flex-Algo Prefix-SIDs.", "Native delay-based SPF", ["300-510", "flex-algo"]),
    ("T6", "SPCOR & SR-MPLS", "DEFINITION", "What is **SR-PCE** (Segment Routing Path Computation Element) & PCEP (TCP 4189)?", "Centralized stateful controller computing multi-domain disjoint/TE paths across IGP areas/ASNs and pushing SR-TE candidate paths to head-end routers via **PCEP (TCP 4189)**.", "Multi-domain SR-TE", ["300-510", "sr-pce"]),
    ("T6", "SPCOR & SR-MPLS", "DEFINITION", "What is **SRv6 Micro-SID (uSID)** (RFC 8986)?", "Encodes up to six 16-bit micro-SIDs inside a single 128-bit IPv6 Destination Address (`Locator:uSID1:uSID2...`), delivering full Segment Routing & VPNs over native IPv6 with zero MPLS headers.", "Native IPv6 SR", ["350-501", "srv6"]),
    ("T6", "SPCOR & SR-MPLS", "DEFINITION", "What are MPLS Reserved Labels `0`, `1`, `2`, and `3` (RFC 3032)?", "`0` = IPv4 Explicit Null (preserves EXP QoS); `1` = Router Alert; `2` = IPv6 Explicit Null; **`3` = Implicit Null** (triggers Penultimate Hop Popping — PHP).", "0=IPv4 Exp, 3=PHP Imp", ["350-501", "mpls"]),
    ("T6", "SPCOR & SR-MPLS", "PROTOCOL_PORT", "LDP Discovery vs LDP Session ports", "Discovery = **UDP 646** (multicast `224.0.0.2`); Session = **TCP 646** (higher LSR ID initiates).", "646 UDP/TCP", ["350-501", "ldp"]),
    ("T6", "SPCOR & SR-MPLS", "DEFINITION", "What is **MPLS LDP-IGP Synchronization** (`mpls ldp sync`)?", "Holds IGP link metric at maximum (`65535`/overload) until LDP finishes exchanging labels on a restored link—preventing MPLS black-holing when IGP converges faster than LDP.", "Prevents LDP black-holes", ["350-501", "ldp"]),
    ("T6", "SPCOR & SR-MPLS", "DEFINITION", "MPLS L3VPN (RFC 4364): Route Distinguisher (RD) vs Route Target (RT)", "**RD** (64-bit) makes overlapping customer IPv4 prefixes unique (`96-bit VPNv4`); **RT** (64-bit Extended Community) governs VRF import/export policy.", "RD=Uniqueness, RT=Policy", ["300-515", "mpls-l3vpn"]),
    ("T6", "SPCOR & SR-MPLS", "DEFINITION", "Two-label MPLS L3VPN data-plane stack", "Outer **Transport Label** (LDP or SR-MPLS Prefix-SID, swapped by P routers, PHP-popped before egress PE) + Inner **VPN Service Label** (identifies egress VRF/CE).", "Outer=PE, Inner=VRF", ["300-515", "mpls-l3vpn"]),
    ("T6", "SPCOR & SR-MPLS", "DEFINITION", "Inter-AS MPLS L3VPN Options A, B, and C", "**Option A**: Back-to-Back VRFs on ASBRs; **Option B**: eBGP VPNv4 between ASBRs; **Option C**: Multihop eBGP VPNv4 between RRs + BGP-LU (`RFC 8277`) on ASBRs.", "A=VRF, B=Border, C=RR", ["300-515", "inter-as"]),
    ("T6", "SPCOR & SR-MPLS", "DEFINITION", "What is **Carrier Supporting Carrier (CsC)** in MPLS VPNs?", "Allows a Customer Carrier (ISP) to run MPLS/BGP-LU over a Backbone Carrier's MPLS L3VPN infrastructure so the Backbone Carrier doesn't carry the Customer Carrier's external Internet routes.", "Carrier-over-Carrier", ["300-515", "csc"]),
    ("T6", "SPCOR & SR-MPLS", "DEFINITION", "How do **OSPF Sham-Links** fix MPLS L3VPN backdoor-link suboptimal routing?", "Creates an unnumbered P2P OSPF link across the MPLS superbackbone so PE-to-PE routes appear as **Intra-Area (`O`)** instead of Inter-Area (`O IA`), beating a slow L2/OSPF customer backdoor link.", "Beats OSPF backdoor", ["300-515", "ospf"]),
    ("T6", "SPCOR & SR-MPLS", "DEFINITION", "What are the OSPF **Down-Bit (DN)** and **Domain-Tag** in MPLS L3VPN?", "Set by PE routers when redistributing MP-BGP VPNv4 routes into OSPF toward dual-homed CE sites so the other PE ignores them and avoids PE-CE-PE routing loops.", "PE-CE loop guard", ["300-515", "ospf"]),
    ("T6", "SPCOR & SR-MPLS", "DEFINITION", "What is **BGP Site of Origin (SoO)** Extended Community?", "Tags prefixes learned from a dual-homed CE site with an identical SoO value so the partner PE never reflects the same site's prefixes back into that site.", "PE-CE BGP/EIGRP loop guard", ["300-515", "bgp"]),
    ("T6", "SPCOR & SR-MPLS", "DEFINITION", "What is **EVPN-VPWS (RFC 8214)**?", "Point-to-point L2VPN service signaled via MP-BGP EVPN Route Type 1 (no targeted LDP, zero MAC learning, supports All-Active ESI multihoming + SR-MPLS/SRv6).", "Modern P2P L2VPN", ["300-515", "evpn"]),
    ("T6", "SPCOR & SR-MPLS", "DEFINITION", "What is **EVPN-ELAN** vs **Legacy VPLS**?", "EVPN-ELAN replaces flood-and-learn VPLS with BGP EVPN control-plane MAC learning, All-Active ESI multihoming (eliminating active-standby wasted uplinks), and ARP suppression.", "Modern multipoint L2VPN", ["300-515", "evpn"]),
    ("T6", "SPCOR & SR-MPLS", "DEFINITION", "What is an **Ethernet Segment Identifier (ESI)** and **Designated Forwarder (DF)** in EVPN?", "10-byte **ESI** identifies a multi-homed CE link bundle across multiple PEs; EVPN RT4 elects one **DF** PE per VLAN/EVI to forward BUM traffic downward and prevent duplicate loops.", "All-Active multihoming", ["300-515", "evpn"]),
    ("T6", "SPCOR & SR-MPLS", "DEFINITION", "What is **BGP PIC (Prefix-Independent Convergence)** Edge & Core?", "Uses hierarchical FIB indirection + pre-installed backup paths so failing a CE link or PE node updates ONE next-hop pointer in <1s for 1M+ BGP prefixes.", "Sub-second BGP FRR", ["300-510", "bgp-pic"]),
    ("T6", "SPCOR & SR-MPLS", "DEFINITION", "What is **BGP Additional Paths (`add-path`, RFC 7911)**?", "Allows a BGP Route Reflector to advertise multiple diverse paths (primary + backup) for the SAME prefix so PEs can run BGP PIC and multipath ECMP.", "Overcomes RR path hiding", ["300-510", "bgp"]),
    ("T6", "SPCOR & SR-MPLS", "DEFINITION", "What is **BGP-LU (Labeled Unicast, RFC 8277)**?", "BGP SAFI 4 carrying MPLS transport labels alongside IPv4/IPv6 prefixes—essential for Seamless MPLS and Inter-AS Option C.", "AFI/SAFI 1/4", ["300-510", "bgp-lu"]),
    ("T6", "SPCOR & SR-MPLS", "DEFINITION", "What is **BGP-LS (Link-State, RFC 7752)**?", "Exports IGP (IS-IS/OSPF) topology, link delays, and SR SIDs via MP-BGP to an external **SR-PCE / Crosswork** controller for multi-domain path computation.", "Topology feed to PCE", ["300-510", "bgp-ls"]),
    ("T6", "SPCOR & SR-MPLS", "DEFINITION", "What is **BGP RPKI Route Origin Validation (ROV)** 3 states?", "`Valid` (matches ROA), `Invalid` (conflicts with ROA — drop via RPL!), and `NotFound` (no ROA published).", "Stops BGP hijacks", ["300-510", "rpki"]),
    ("T6", "SPCOR & SR-MPLS", "DEFINITION", "What is **BGP FlowSpec (RFC 8955)**?", "Distributes granular L3/L4 DDoS mitigation filters (drop, police, redirect-to-scrubbing-VRF) across all edge routers via MP-BGP.", "Surgical DDoS defense", ["350-501", "flowspec"]),
    ("T6", "SPCOR & SR-MPLS", "DEFINITION", "What is **MPLS QoS DiffServ Tunneling Modes: Uniform, Pipe, and Short-Pipe**?", "**Uniform**: inner DSCP & outer MPLS EXP copy back and forth; **Pipe**: core EXP preserved separately, egress PE remarks from outer EXP; **Short-Pipe**: PHP pops outer EXP, egress PE queues on customer inner DSCP.", "3 MPLS QoS models", ["350-501", "qos"]),
    ("T6", "SPCOR & SR-MPLS", "DEFINITION", "What is **GTSM (Generalized TTL Security Mechanism, RFC 5082)** in BGP?", "Sets `ttl-security hops 1` on eBGP peers so routers send TTL=255 and drop any BGP packet arriving with `TTL < 254`—blocking remote off-path TCP reset/DoS attacks.", "TTL 255 security", ["350-501", "bgp"]),
    ("T6", "SPCOR & SR-MPLS", "DEFINITION", "What is **IOS-XR Route Policy Language (RPL)** `pass`, `done`, and `drop`?", "`pass` permits/continues policy execution; `done` immediately accepts and exits; `drop` immediately rejects and exits (implicit `drop` at end if never passed/set!).", "RPL execution control", ["350-501", "rpl"]),
    ("T6", "SPCOR & SR-MPLS", "DEFINITION", "What is **uRPF + BGP RTBH** at Service Provider Peering Edges?", "Source-based RTBH uses Loose uRPF (`reachable-via any` pointing attacker source to Null0) to drop spoofed attack sources; Destination RTBH drops all traffic to an attacked victim IP.", "Edge DDoS controls", ["350-501", "ddos"]),
    ("T6", "SPCOR & SR-MPLS", "DEFINITION", "What is **Multicast VPN (mVPN) NG-mVPN (RFC 6513/6514)**?", "Uses MP-BGP mVPN AFI/SAFI (Route Types 1–7) and P-Tunnels (P2MP mLDP / SR-P2MP / BIER) to deliver scalable multicast inside MPLS L3VPNs without PIM over GRE.", "BGP-signaled mVPN", ["300-515", "mvpn"]),
    ("T6", "SPCOR & SR-MPLS", "ACRONYM", "What is **BIER (Bit Index Explicit Replication, RFC 8279)**?", "Stateless multicast forwarding encoding egress router bitmasks in the packet header—eliminating per-flow PIM/mLDP state from core P routers!", "Stateless SP multicast", ["300-510", "bier"]),
    ("T6", "SPCOR & SR-MPLS", "DEFINITION", "What is **Carrier-Grade NAT (CGNAT / NAT444)** & `RFC 6598` shared space?", "Uses `100.64.0.0/10` (`RFC 6598`) between ISP CGNAT gateway and subscriber CPE routers to conserve public IPv4 addresses without colliding with customer RFC 1918 LANs.", "100.64.0.0/10 CGNAT", ["350-501", "cgnat"]),
    ("T6", "SPCOR & SR-MPLS", "DEFINITION", "What is **MAP-T / MAP-E** and **DS-Lite** IPv6 transition in SP networks?", "Stateless/stateful mechanisms delivering IPv4-as-a-Service over an IPv6-only SP access/core network (`MAP-T` translates IPv4↔IPv6; `MAP-E`/`DS-Lite` encapsulate IPv4-in-IPv6).", "IPv6-only SP core", ["350-501", "ipv6"]),
    ("T6", "SPCOR & SR-MPLS", "DEFINITION", "What is **Seamless MPLS**?", "End-to-end MPLS architecture uniting Access, Aggregation, and Core IGP domains via BGP-LU (or SR-MPLS + BGP-LU) so core routers stay decoupled from 100k+ access nodes.", "Hierarchical SP scale", ["300-510", "mpls"]),
    ("T6", "SPCOR & SR-MPLS", "DEFINITION", "What is **Ethernet OAM: CFM (IEEE 802.1ag), Y.1731, and Link OAM (802.3ah)**?", "`802.3ah` = single-link fault monitoring; `802.1ag CFM` = end-to-end L2 connectivity fault checks (CCM/LBM/LTM); `ITU-T Y.1731` = L2 SLA delay/jitter/frame-loss measurement.", "Carrier Ethernet OAM", ["350-501", "oam"]),
    ("T6", "SPCOR & SR-MPLS", "DEFINITION", "What is **TWAMP (RFC 5357)** in Service Provider SLA assurance?", "Two-Way Active Measurement Protocol measuring precise sub-millisecond one-way/round-trip delay, jitter, and packet loss across SR-TE / MPLS core links.", "Feeds SR-TE delay metrics", ["350-501", "twamp"]),
    ("T6", "SPCOR & SR-MPLS", "DEFINITION", "What is **PTP (IEEE 1588v2)** and **SyncE** in 5G Mobile Backhaul (SPCOR/SPCNI)?", "**SyncE** distributes physical-layer **frequency** sync; **PTP (1588v2)** distributes nanosecond-accurate **phase & time-of-day** sync required by 5G TDD gNodeB radios.", "SyncE=Freq, PTP=Phase/Time", ["350-501", "5g-backhaul"]),
    ("T6", "SPCOR & SR-MPLS", "DEFINITION", "What is **BGP Dampening** and why is it used cautiously today?", "Suppresses flapping eBGP prefixes using a penalty/half-life mechanism; modern RIPE/ISP best practice applies relaxed thresholds so legitimate fast failover isn't needlessly delayed.", "Flap suppression", ["300-510", "bgp"]),
    ("T6", "SPCOR & SR-MPLS", "DEFINITION", "What is **IOS-XR LPTS (Local Packet Transport Services)**?", "Built-in hardware rate-limiter and policer protecting IOS-XR Route Processor CPUs automatically per protocol flow (BGP/IS-IS/SSH/ICMP) — similar to enhanced automatic CoPP.", "Auto RP CPU protection", ["350-501", "ios-xr"]),
    ("T6", "SPCOR & SR-MPLS", "DEFINITION", "What is **IOS-XR BFD over Bundle (BoB)** (`RFC 7130`)?", "Runs individual micro-BFD sessions on every physical member link of a `Bundle-Ether` LAG so a silent L1/optical drop on 1 member removes that member in milliseconds without waiting for LACP.", "Per-member LAG BFD", ["350-501", "bfd"]),
    ("T6", "SPCOR & SR-MPLS", "DEFINITION", "What is **Cisco Routed Optical Networking (RON)**?", "Plugs 400G **ZR / ZR+** coherent DWDM optics directly into IOS-XR routers (NCS 5500 / Cisco 8000), collapsing separate optical transponder layers into a simplified IP+Optical architecture.", "400G ZR+ IP+Optical", ["300-540", "ron"]),
    ("T6", "SPCOR & SR-MPLS", "DEFINITION", "What is **Kubernetes Multus + SR-IOV + DPDK** for Telco CNFs (300-540 SPCNI)?", "Multus attaches multiple network interfaces to a CNF pod; SR-IOV exposes NIC hardware Virtual Functions directly; DPDK bypasses Linux kernel for line-rate packet forwarding.", "Telco CNF data plane", ["300-540", "spcni"]),
    ("T6", "SPCOR & SR-MPLS", "DEFINITION", "What is **VNF vs CNF** in Telco Cloud (300-540 SPCNI)?", "**VNF** runs inside a full guest-OS Virtual Machine (OpenStack/KVM); **CNF** runs as lightweight cloud-native microservices inside Kubernetes containers with Helm/GitOps lifecycle.", "VM vs K8s Container", ["300-540", "spcni"]),
    ("T6", "SPCOR & SR-MPLS", "DEFINITION", "What is **Cisco Crosswork Network Controller (CNC)**?", "Turnkey SP SDN controller uniting NSO service orchestration, SR-PCE real-time path optimization, and streaming telemetry for automated closed-loop transport operations.", "SP SDN controller", ["300-540", "crosswork"]),
    ("T6", "SPCOR & SR-MPLS", "DEFINITION", "What is **ETSI NFV MANO** 3 core functional blocks?", "**NFVO** (NFV Orchestrator), **VNFM** (VNF Manager), and **VIM** (Virtualized Infrastructure Manager, e.g., OpenStack / K8s).", "NFVO / VNFM / VIM", ["300-540", "mano"]),
    ("T6", "SPCOR & SR-MPLS", "SYNTAX", "IOS-XR command to inspect IS-IS Segment Routing Prefix-SIDs and MPLS LFIB", "`show isis segment-routing label table` and `show mpls forwarding`.", "Verify SR-MPLS labels", ["350-501", "sr-mpls"]),
    ("T6", "SPCOR & SR-MPLS", "SYNTAX", "IOS-XR command to verify SR-TE policies and TI-LFA backup paths", "`show segment-routing traffic-eng policy` and `show isis fast-reroute <prefix> detail`.", "Verify SR-TE / TI-LFA", ["300-510", "sr-te"]),
    ("T6", "SPCOR & SR-MPLS", "SYNTAX", "IOS-XR command to inspect BGP VPNv4 routes for a specific customer VRF", "`show bgp vpnv4 unicast vrf <VRF_NAME>` and `show route vrf <VRF_NAME>`.", "MPLS L3VPN verify", ["300-515", "mpls-l3vpn"]),
    ("T6", "SPCOR & SR-MPLS", "SYNTAX", "IOS-XR command to inspect IPv4 interface status (differs from IOS-XE!)", "`show ipv4 interface brief` (NOT `show ip int brief`!).", "XR uses `ipv4`", ["350-501", "ios-xr"]),
    ("T6", "SPCOR & SR-MPLS", "SYNTAX", "IOS-XR command to verify EVPN Ethernet Segments and Designated Forwarder (DF) election", "`show evpn ethernet-segment detail`", "EVPN multihoming check", ["300-515", "evpn"]),
    ("T6", "SPCOR & SR-MPLS", "DEFINITION", "What is **MPLS Traffic Engineering RSVP-TE** vs **SR-TE**?", "RSVP-TE maintains per-tunnel soft-state refresh overhead on EVERY transit P router; **SR-TE** encodes the path stack at the ingress head-end only—**ZERO per-tunnel state in the core**!", "Stateless core TE", ["350-501", "sr-te"]),
    ("T6", "SPCOR & SR-MPLS", "DEFINITION", "What is **SR-TE Binding SID (BSID)**?", "A single local label representing an entire multi-hop SR-TE policy stack—compressing deep label stacks and hiding internal domain topology across multi-domain networks.", "Label-stack compression", ["300-510", "sr-te"]),
    ("T6", "SPCOR & SR-MPLS", "DEFINITION", "What is **MPLS-OAM `ping mpls` and `traceroute mpls`** (RFC 8029)?", "Verifies data-plane LSP label-switching integrity (ECMP paths, FEC-to-label consistency) across MPLS/SR-MPLS cores where standard IP ping only tests L3 reachability.", "LSP data-plane check", ["350-501", "mpls"]),
    ("T6", "SPCOR & SR-MPLS", "DEFINITION", "What is **IS-IS Overload Bit (`set-overload-bit`)** used for?", "Signals other IS-IS routers NOT to route transit traffic through a rebooting/maintenance router until BGP finishes converging (`set-overload-bit on-startup wait-for-bgp`).", "Clean maintenance drain", ["350-501", "isis"]),
    ("T6", "SPCOR & SR-MPLS", "DEFINITION", "What is **BGP Graceful Shutdown (`gshut`, RFC 8326)**?", "Tags routes with well-known community `GRACEFUL_SHUTDOWN` (`65535:0`) to lower LOCAL_PREF smoothly across the AS before taking a peering router down for maintenance.", "Hitless BGP maintenance", ["300-510", "bgp"]),
    ("T6", "SPCOR & SR-MPLS", "DEFINITION", "What is **6PE vs 6VPE** in MPLS IPv6 transport?", "**6PE**: carries global IPv6 internet prefixes across an IPv4 MPLS core via labeled BGPv6; **6VPE**: carries isolated **VRF VPNv6** customer traffic across an IPv4 MPLS core.", "Global IPv6 vs VPNv6", ["300-515", "6vpe"]),
    ("T6", "SPCOR & SR-MPLS", "DEFINITION", "What is **BGP Route Target Constraint (RTC, RFC 4684)**?", "Lets PE routers signal to Route Reflectors ONLY the Route Targets they actually import—preventing RRs from flooding millions of unwanted VPNv4 routes to every PE.", "Scales huge L3VPNs", ["300-515", "mpls-l3vpn"]),
    ("T6", "SPCOR & SR-MPLS", "DEFINITION", "What is **OSPFv2/v3 Sham-Link vs Superbackbone**?", "In MPLS L3VPN, the MP-BGP core acts as an OSPF Superbackbone (advertising remote routes as Type 3 `O IA`); a Sham-Link forces remote PE routes to appear as Type 1/2 Intra-Area (`O`).", "MPLS OSPF PE-CE", ["300-515", "ospf"]),
    ("T6", "SPCOR & SR-MPLS", "DEFINITION", "What is **IOS-XR Virtual Output Queuing (VoQ)**?", "Buffers packets on the INGRESS line card in per-egress-port virtual queues with fabric credit grants—completely eliminating Head-of-Line (HoL) blocking across the switch fabric!", "Zero HoL blocking", ["350-501", "ios-xr"]),
    ("T6", "SPCOR & SR-MPLS", "DEFINITION", "What is **BGP Maximum-Prefix** (`maximum-prefix 10000 80`) protection on PE routers?", "Logs a warning at 80% threshold and tears down/discards prefixes if a misconfigured CE accidentally leaks a full internet table into a customer VRF.", "Protects PE RAM/FIB", ["350-501", "bgp"]),
    ("T6", "SPCOR & SR-MPLS", "DEFINITION", "What is **Anycast SID** in Segment Routing?", "Same Prefix-SID assigned to a pair of redundant border/PE routers so traffic naturally ECMP-loads to the nearest node and fails over transparently.", "Redundant SR border", ["300-510", "sr-mpls"]),
    ("T6", "SPCOR & SR-MPLS", "DEFINITION", "What is **SRv6 `End.DT4` / `End.DT6` / `End.DT46`** function?", "SRv6 egress PE endpoint behavior that decapsulates the outer IPv6 header and performs an IPv4/IPv6 table lookup inside a specific customer L3VPN VRF.", "SRv6 L3VPN service SID", ["300-515", "srv6"]),
    ("T6", "SPCOR & SR-MPLS", "DEFINITION", "What is **Disaggregated / Cloud-Scale SP Router Architecture** (300-540 SPCNI)?", "Separates modular white-box/Cisco 8000 Silicon One routing hardware from containerized IOS-XR / SONiC software with automated gNMI/OpenConfig APIs.", "Modern SP cloud", ["300-540", "spcni"]),
    ("T6", "SPCOR & SR-MPLS", "DEFINITION", "What is **IOS-XR `commit replace`** warning?", "`commit replace` REPLACES the ENTIRE running configuration with only the contents currently in the staging buffer—accidentally running it on a sparse buffer wipes the router!", "Danger command!", ["350-501", "ios-xr"]),
    ("T6", "SPCOR & SR-MPLS", "DEFINITION", "Which 3 active concentration exams belong to 2026 CCNP Service Provider (Track 6)?", "`300-510 SPRI`, `300-515 SPVI`, and `300-540 SPCNI` (`300-535 SPAUTO` retired Feb 2, 2026).", "3 active SP papers", ["350-501", "delta-2026"]),

    # ==================== DECK 7: CLCOR v2.0 Collab (65 cards) ====================
    ("T7", "CLCOR v2.0 Collab", "DEFINITION", "What changed in CCNP Collaboration v2.0 on February 3, 2026?", "`350-801 CLCOR v2.0` launched with `300-815 CLACC`, `300-820 CLHCT`, and Cloud Customer Experience (retiring Feb 2, 2026 `300-810 CLICA`, `300-825 CLCNF`, `300-835 CLAUTO`).", "Feb 3, 2026 refresh", ["350-801", "delta-2026"]),
    ("T7", "CLCOR v2.0 Collab", "PROTOCOL_PORT", "SIP cleartext vs SIP-TLS (SIPS) signaling ports", "SIP = **TCP/UDP 5060**; SIPS (SIP over TLS) = **TCP 5061**.", "5060 / 5061", ["350-801", "sip"]),
    ("T7", "CLCOR v2.0 Collab", "DEFINITION", "SIP Early Offer vs Delayed Offer (RFC 3261)", "**Early Offer**: `INVITE` carries SDP Offer → `200 OK` returns SDP Answer. **Delayed Offer**: `INVITE` has NO SDP → `200 OK` carries SDP Offer → `ACK` returns SDP Answer.", "Where is SDP Offer?", ["350-801", "sip"]),
    ("T7", "CLCOR v2.0 Collab", "DEFINITION", "Key SIP Methods (`INVITE`, `ACK`, `BYE`, `CANCEL`, `REGISTER`, `OPTIONS`, `REFER`, `PRACK`)", "`INVITE` starts call, `ACK` confirms final response, `BYE` ends established call, `CANCEL` aborts ringing call, `OPTIONS` keepalive, `REFER` transfer, `PRACK` reliable 18x.", "RFC 3261 methods", ["350-801", "sip"]),
    ("T7", "CLCOR v2.0 Collab", "DEFINITION", "SIP Response Code classes `1xx` through `6xx`", "`1xx` Provisional (`100 Trying`, `180 Ringing`, `183 Session Progress`), `2xx` Success (`200 OK`), `3xx` Redirect, `4xx` Client Err (`404`, `486 Busy`, `488 Not Acceptable Here`), `5xx` Server Err, `6xx` Global Fail.", "488 = codec mismatch!", ["350-801", "sip"]),
    ("T7", "CLCOR v2.0 Collab", "SYMPTOM_CAUSE", "SIP call fails immediately with `488 Not Acceptable Here`", "Codec mismatch, SRTP vs RTP mismatch, or SDP bandwidth/media negotiation incompatibility between caller and called party (fix via codec list or IOS-XE transcoder).", "SDP/Codec failure", ["350-801", "sip"]),
    ("T7", "CLCOR v2.0 Collab", "SYMPTOM_CAUSE", "SIP call rings and connects (`200 OK` + `ACK`), but produces one-way or zero audio", "Signaling succeeded! Check RTP/SRTP UDP ports on firewalls, private IP leaked inside SDP `c=IN IP4`, or CUBE media `flow-through` / NAT bindings.", "Media plane issue", ["350-801", "cube"]),
    ("T7", "CLCOR v2.0 Collab", "DEFINITION", "Cisco Collaboration QoS DSCP markings (Voice, Video, Call Signaling)", "Voice RTP = **EF (46)**; Interactive Video = **AF41 (34)**; Call Signaling (SIP) = **CS3 (24)**.", "46 / 34 / 24", ["350-801", "qos"]),
    ("T7", "CLCOR v2.0 Collab", "DEFINITION", "Cisco Voice over IP SLA thresholds (Latency, Jitter, Packet Loss)", "One-way latency **`<= 150 ms`**, Jitter **`<= 30 ms`**, Packet loss **`<= 1%`**.", "150ms / 30ms / 1%", ["350-801", "qos"]),
    ("T7", "CLCOR v2.0 Collab", "DEFINITION", "Compare G.711, G.729, and Opus audio codecs", "**G.711** = 64 kbps payload (~87.2 kbps Ethernet, uncompressed, low CPU); **G.729** = 8 kbps (compressed, narrowband); **Opus** = modern adaptive wideband/fullband codec used by Webex.", "G.711 vs Opus", ["350-801", "codecs"]),
    ("T7", "CLCOR v2.0 Collab", "DEFINITION", "DTMF Relay standards: `rtp-nte` (RFC 2833/4733) vs `sip-kpml` vs `sip-notify`", "**`rtp-nte`** sends DTMF digits in-band inside RTP payload events (industry standard for ITSP/Webex); **`sip-kpml`** sends out-of-band XML inside SIP signaling.", "Use `rtp-nte` on CUBE", ["350-801", "dtmf"]),
    ("T7", "CLCOR v2.0 Collab", "DEFINITION", "What is **Cisco UBE (CUBE)**?", "IOS-XE Session Border Controller (B2BUA) demarcating enterprise CUCM/Webex Calling from ITSP SIP trunks—providing topology hiding, header normalization, transcoding, SRTP, and toll-fraud protection.", "Enterprise SBC", ["350-801", "cube"]),
    ("T7", "CLCOR v2.0 Collab", "SYNTAX", "IOS-XE CUBE command to prevent SIP Toll Fraud by permitting only trusted peer IPs", "`voice service voip` → `ip address trusted authenticate` + `ip address trusted list` → `ipv4 <subnet> <mask>`.", "CUBE toll-fraud lock", ["300-815", "cube"]),
    ("T7", "CLCOR v2.0 Collab", "SYNTAX", "IOS-XE CUBE feature to rewrite SIP headers/SDP attributes using regex", "`voice class sip-profiles <tag>` applied via `voice-class sip profiles <tag>` on dial-peer or globally.", "SIP normalization", ["350-801", "cube"]),
    ("T7", "CLCOR v2.0 Collab", "DEFINITION", "CUBE `media flow-through` (default) vs `media flow-around`", "**Flow-through**: CUBE anchors and relays RTP media (needed for NAT, SRTP interworking, recording, topology hiding); **Flow-around**: endpoints send RTP directly (saves CUBE DSP/BW).", "Default = flow-through", ["350-801", "cube"]),
    ("T7", "CLCOR v2.0 Collab", "DEFINITION", "What is **CUCM Calling Search Space (CSS)** vs **Partition**?", "**Partitions** are logical buckets holding DNs/Route Patterns; a **CSS** is an ordered list of Partitions assigned to a caller defining what numbers it is permitted to dial.", "Lock (Partition) & Key (CSS)", ["350-801", "cucm"]),
    ("T7", "CLCOR v2.0 Collab", "DEFINITION", "CUCM Digit Analysis rule when Line CSS and Device CSS both exist", "CUCM combines `Line CSS + Device CSS` and ALWAYS picks the **closest (most specific) match first**; Line CSS beats Device CSS ONLY when two matches tie in specificity!", "Closest match wins first!", ["300-815", "cucm"]),
    ("T7", "CLCOR v2.0 Collab", "DEFINITION", "CUCM Call Routing chain (`Route Pattern` → `Route List` → `Route Group` → `Trunk/GW`)", "Route Pattern selects a Route List (ordered failover list of Route Groups), and each Route Group contains prioritized SIP Trunks/Gateways (supports Local Route Group `SLRG`).", "RP → RL → RG → Trunk", ["350-801", "cucm"]),
    ("T7", "CLCOR v2.0 Collab", "DEFINITION", "What is **Standard Local Route Group (SLRG)** in CUCM?", "Dynamic Route Group resolving at call time to the calling phone's **Device Pool** Local Route Group—letting global enterprises use one unified route pattern instead of per-site CSS sprawl.", "Scales global dial plans", ["300-815", "cucm"]),
    ("T7", "CLCOR v2.0 Collab", "DEFINITION", "CUCM **Regions** vs **Locations**", "**Regions** control maximum audio/video **codec** bitrate between device groups (e.g., G.711 intra-site, G.729/Opus inter-site); **Locations** enforce **Call Admission Control (CAC)** aggregate WAN bandwidth limits.", "Region=Codec, Location=CAC", ["350-801", "cucm"]),
    ("T7", "CLCOR v2.0 Collab", "ACRONYM", "What is **SRST (Survivable Remote Site Telephony)** on a branch IOS-XE router?", "Provides local branch call processing and PSTN failover if the WAN link to centralized CUCM fails (`call-manager-fallback` or `voice register global` SIP SRST).", "Branch voice survivability", ["350-801", "srst"]),
    ("T7", "CLCOR v2.0 Collab", "DEFINITION", "What is **Webex Calling Site Survivability Gateway (SGW)** (CLCOR v2.0 / CLHCT)?", "IOS-XE branch router (Catalyst 8000) providing local SIP call survival and local PSTN emergency (`911`) routing when a branch loses Internet connectivity to Webex Calling Cloud.", "Cloud SRST equivalent", ["300-820", "webex-calling"]),
    ("T7", "CLCOR v2.0 Collab", "DEFINITION", "What is **Cisco Expressway MRA** (Mobile and Remote Access)?", "Lets remote Webex/Jabber/MPP/8800 phones register securely to internal CUCM without a VPN: **Expressway-C** (LAN) initiates an outbound TLS traversal zone to **Expressway-E** (DMZ).", "VPN-less remote UC", ["350-801", "expressway"]),
    ("T7", "CLCOR v2.0 Collab", "DEFINITION", "DNS SRV records required for Expressway MRA vs B2B SIP federation", "External MRA discovery: **`_collab-edge._tls.<domain>`** (points to Expressway-E TCP 8443); Internal discovery: **`_cisco-uds._tcp.<domain>`** (points to CUCM); B2B SIP: `_sips._tcp.<domain>`.", "_collab-edge vs _cisco-uds", ["350-801", "expressway"]),
    ("T7", "CLCOR v2.0 Collab", "DEFINITION", "What is **DHCP Option 150** vs **Option 66** for Cisco IP Phone boot?", "Cisco IP phones prefer **Option 150** (supports multiple IPv4 TFTP server IPs for redundancy); Option 66 supports only a single hostname/IP.", "Phone TFTP bootstrap", ["350-801", "cucm"]),
    ("T7", "CLCOR v2.0 Collab", "DEFINITION", "What is a CUCM **ITL (Initial Trust List)** file and when does a phone fail to accept new configs?", "Signed trust store on Cisco phones containing CUCM/TFTP/CAPF certificates; migrating a phone to a different CUCM cluster without deleting its old ITL causes signature rejection!", "Clear ITL on cluster move", ["350-801", "cucm"]),
    ("T7", "CLCOR v2.0 Collab", "DEFINITION", "What is **ILS (Intercluster Lookup Service)** and **GDPR** in 300-815 CLACC?", "Dynamically replicates global URI catalogs (`user@domain`), +E.164 numbers, and enterprise alternate numbers across CUCM clusters in a hub-and-spoke mesh.", "Intercluster URI routing", ["300-815", "ils"]),
    ("T7", "CLCOR v2.0 Collab", "DEFINITION", "What is **CUCM Extension Mobility (EM)** vs **Extension Mobility Cross Cluster (EMCC)**?", "EM lets users log into any hot-desk phone inside their home cluster to load their DN/speed dials; EMCC extends hot-desking securely across different global CUCM clusters.", "Hot-desking mobility", ["300-815", "cucm"]),
    ("T7", "CLCOR v2.0 Collab", "DEFINITION", "What is **Single Number Reach (SNR / Mobile Connect)** in CUCM?", "Simultaneously rings a user's desk phone and mobile phone (Remote Destination) on one corporate number with seamless mid-call move between devices.", "Unified Mobility", ["300-815", "cucm"]),
    ("T7", "CLCOR v2.0 Collab", "DEFINITION", "What is **CUCM Media Resource Group (MRG)** and **MRGL**?", "Groups DSP/software resources (MOH, Annunciator, Conference Bridge, MTP, Transcoder) into MRGs and assigns ordered failover lists (MRGL) to devices/Device Pools.", "Media allocation", ["350-801", "cucm"]),
    ("T7", "CLCOR v2.0 Collab", "DEFINITION", "Difference between a CUCM **MTP (Media Termination Point)** and a **Transcoder**", "MTP bridges same-codec calls (e.g., DTMF conversion `rfc2833 ↔ kpml` or Early Offer anchoring); a **Transcoder** converts between DIFFERENT audio codecs (e.g., G.711 ↔ G.729) using DSPs.", "Transcoder changes codecs", ["350-801", "cucm"]),
    ("T7", "CLCOR v2.0 Collab", "DEFINITION", "What is **SRTP (Secure RTP, RFC 3711)** vs **SIP-TLS**?", "SIP-TLS (TCP 5061) encrypts call control/signaling (and SDP crypto keys); **SRTP** encrypts the actual audio/video RTP bearer packets using AES-CM/GCM.", "Signaling vs Media crypto", ["350-801", "security"]),
    ("T7", "CLCOR v2.0 Collab", "DEFINITION", "What is **SDES vs DTLS-SRTP** key exchange for media encryption?", "SDES passes SRTP keys inside TLS-encrypted SDP `a=crypto` lines (CUCM/CUBE); **DTLS-SRTP** negotiates ephemeral media keys directly over the media path (WebRTC / Webex).", "Media key negotiation", ["350-801", "srtp"]),
    ("T7", "CLCOR v2.0 Collab", "DEFINITION", "What is **ICE / STUN / TURN** in Webex & Expressway media traversal?", "**STUN** discovers public NAT IP/port; **TURN** relays media through a server if symmetric NAT blocks direct paths; **ICE** orchestrates host/STUN/TURN candidates for optimal media path.", "NAT media traversal", ["300-820", "webex"]),
    ("T7", "CLCOR v2.0 Collab", "DEFINITION", "What is **Webex Calling Multi-Tenant** vs **Webex Calling Dedicated Instance**?", "**Multi-Tenant**: cloud-native shared SaaS PBX managed in Control Hub; **Dedicated Instance**: dedicated cloud-hosted CUCM/Unity/Expressway stack integrated directly into Webex Control Hub.", "300-820 CLHCT", ["300-820", "webex-calling"]),
    ("T7", "CLCOR v2.0 Collab", "DEFINITION", "Three PSTN connectivity options for **Webex Calling** (`300-820 CLHCT`)", "1. **Cisco Calling Plans**, 2. **Cloud Connected PSTN (CCPP)** (certified cloud carriers), 3. **Local Gateway (Premises-based PSTN via CUBE)**.", "3 Webex PSTN models", ["300-820", "webex-calling"]),
    ("T7", "CLCOR v2.0 Collab", "DEFINITION", "What is **Webex Calling Local Gateway (LGW)** Trunk Types: Registration-Based vs Certificate-Based?", "Registration-Based uses SIP `REGISTER` + digest auth (1 location/small); **Certificate-Based** uses mutual X.509 TLS (`5061`) + outbound proxy (enterprise multi-location scale).", "Cert-based for enterprise", ["300-820", "lgw"]),
    ("T7", "CLCOR v2.0 Collab", "DEFINITION", "What is **Webex Video Mesh** (`300-820 CLHCT`)?", "On-premises media node keeping local meeting audio/video inside the LAN and cascading one encrypted stream to Webex Cloud only when external/remote participants join.", "Saves WAN media BW", ["300-820", "video-mesh"]),
    ("T7", "CLCOR v2.0 Collab", "DEFINITION", "What is **Webex Edge Audio**?", "Routes on-premises VoIP users' PSTN/Webex meeting audio over direct enterprise SIP/TLS trunks (CUBE/Expressway) to Webex Cloud instead of paying PSTN toll charges.", "Bypasses PSTN tolls", ["300-820", "webex"]),
    ("T7", "CLCOR v2.0 Collab", "DEFINITION", "What is **Webex Control Hub Directory Synchronization** (`SCIM 2.0` vs Directory Connector)?", "Modern **SCIM 2.0** syncs users/groups directly from Entra ID/Okta to Webex Cloud; legacy Directory Connector syncs on-prem Active Directory LDAP.", "SCIM 2.0 + SAML 2.0 SSO", ["300-820", "control-hub"]),
    ("T7", "CLCOR v2.0 Collab", "DEFINITION", "What is **Webex Cloud-Connected UC (CCUC)**?", "Connects on-premises CUCM/CUBE/Expressway clusters to Webex Control Hub for centralized cloud analytics, certificate monitoring, and telemetry without migrating call control.", "Hybrid UC analytics", ["300-820", "ccuc"]),
    ("T7", "CLCOR v2.0 Collab", "DEFINITION", "What is **Webex Control Hub Troubleshooting & ThousandEyes Integration**?", "Correlates per-call MOS/jitter/loss telemetry in Control Hub directly with ThousandEyes hop-by-hop ISP path visualization to isolate bad Wi-Fi vs ISP congestion.", "End-to-end call visibility", ["300-820", "assurance"]),
    ("T7", "CLCOR v2.0 Collab", "DEFINITION", "What is **Webex Contact Center (Cloud Customer Experience — CCNP Collab v2.0)**?", "Cloud-native omnichannel contact center supporting voice, chat, email, SMS, **Flow Designer**, **AI Virtual Agents**, Agent Desktop, and real-time WFO analytics.", "CL-CCE 2026 track", ["CL-CCE", "webex-cc", "delta-2026"]),
    ("T7", "CLCOR v2.0 Collab", "DEFINITION", "What is **Webex Contact Center Flow Designer**?", "Low-code visual drag-and-drop canvas orchestrating IVR menus, HTTP REST CRM lookups, queue skills routing, AI Virtual Agents, and screen-pop variables.", "Visual omnichannel IVR", ["CL-CCE", "webex-cc"]),
    ("T7", "CLCOR v2.0 Collab", "DEFINITION", "What is **Webex AI Assistant / AI Virtual Agent** in Contact Center & Meetings?", "Provides real-time NLU/LLM customer self-service, automatic dropped-call summaries, agent coaching, sentiment analysis, and meeting action-item transcripts.", "AI in Collab v2.0", ["CL-CCE", "ai"]),
    ("T7", "CLCOR v2.0 Collab", "DEFINITION", "What is **E911 / Kari's Law & RAY BAUM'S Act** compliance in Cisco Collaboration?", "Kari's Law: direct `911` dialing without an access prefix (`9`) + on-site security notification; RAY BAUM'S Act: dispatchable location (floor/room) sent to PSAP via Cisco Emergency Responder / RedSky.", "Mandatory US E911 rules", ["350-801", "e911"]),
    ("T7", "CLCOR v2.0 Collab", "DEFINITION", "What is **CUCM Globalized Call Routing (+E.164)**?", "Normalizes all inbound/internal numbers into full `+E.164` (`+14085551234`) inside CUCM, then localizes display/egress digits at the egress gateway/Called Party Transformation.", "Clean global dial plan", ["300-815", "dial-plan"]),
    ("T7", "CLCOR v2.0 Collab", "DEFINITION", "What is **Cisco Unity Connection (CUC)** voicemail integration with CUCM?", "Integrates via **SIP Trunk** (modern) or SCCP to provide voice messaging, Auto-Attendants (Call Handlers), MWI (Message Waiting Indicator), and Single Inbox sync with Exchange/M365.", "Enterprise voicemail", ["350-801", "unity"]),
    ("T7", "CLCOR v2.0 Collab", "DEFINITION", "What is **CUCM RTMT (Real-Time Monitoring Tool)**?", "Desktop diagnostic tool collecting CUCM/CUC/IM&P real-time counters, SIP call-trace logs, SDL traces, and database replication health (`utils dbreplication runtimestate`).", "CUCM troubleshooting", ["350-801", "rtmt"]),
    ("T7", "CLCOR v2.0 Collab", "DEFINITION", "What is **CUCM Publisher vs Subscriber** database replication?", "Publisher holds the read-write primary configuration DB; Subscribers hold read-only replicated copies (except user-facing features like Call Forward All, which replicate bi-directionally via DB sync).", "Pub=RW, Sub=RO+UFA", ["350-801", "cucm"]),
    ("T7", "CLCOR v2.0 Collab", "DEFINITION", "What is **CUCM Disaster Recovery System (DRS)**?", "Automates encrypted scheduled SFTP backups of Publisher/Subscriber cluster databases and platform configs for bare-metal restoration.", "SFTP cluster backup", ["350-801", "cucm"]),
    ("T7", "CLCOR v2.0 Collab", "DEFINITION", "What is **SIP Trunk `OPTIONS Ping`** on CUCM/CUBE?", "Periodically sends SIP `OPTIONS` keepalives to detect an unreachable peer trunk proactively and mark it Out-of-Service BEFORE users dial failed calls.", "Proactive trunk failover", ["350-801", "sip"]),
    ("T7", "CLCOR v2.0 Collab", "DEFINITION", "What is **CUCM Session Refresh / SIP Session Timers (RFC 4028)**?", "Periodic `re-INVITE` or `UPDATE` exchanges detecting hung/orphaned calls (e.g., power outage mid-call) so trunks tear down zombie sessions cleanly.", "Cleans zombie calls", ["350-801", "sip"]),
    ("T7", "CLCOR v2.0 Collab", "DEFINITION", "What is **CUBE Dial-Peer Matching Order** for inbound vs outbound calls?", "Inbound matches `incoming uri` → `incoming called-number` → `answer-address` → `destination-pattern` (default dial-peer 0 if none!). Outbound matches longest `destination-pattern` / `destination e164-pattern-map`.", "Avoid dial-peer 0!", ["350-801", "cube"]),
    ("T7", "CLCOR v2.0 Collab", "SYNTAX", "IOS-XE CUBE commands to debug active SIP calls and SIP signaling messages", "`show call active voice compact`, `show sip-ua calls`, and `debug ccsip messages`.", "CUBE SIP verification", ["350-801", "cube"]),
    ("T7", "CLCOR v2.0 Collab", "DEFINITION", "What is **SIP `P-Asserted-Identity (PAI)`** vs `Remote-Party-ID (RPID)`?", "Standards-based RFC 3325 SIP header (`PAI`) carrying verified caller identity across trusted SIP trunks/Webex Calling (replacing legacy proprietary `RPID`).", "RFC 3325 caller ID", ["300-815", "sip"]),
    ("T7", "CLCOR v2.0 Collab", "DEFINITION", "What is **STIR/SHAKEN** in modern Collaboration PSTN calling?", "Cryptographic SIP `Identity` header attestation (`A` Full, `B` Partial, `C` Gateway) verifying caller ID authenticity to stop robocall spoofing.", "Caller ID attestation", ["300-815", "stir-shaken"]),
    ("T7", "CLCOR v2.0 Collab", "DEFINITION", "What is **Webex Calling Dedicated Instance Peering** options?", "Connects customer network to Webex DI via **Partner Cloud Connect**, **AWS Direct Connect / Equinix Fabric**, or **IPsec VPN**.", "300-820 CLHCT", ["300-820", "webex-calling"]),
    ("T7", "CLCOR v2.0 Collab", "DEFINITION", "What is **Cisco RoomOS / Webex Room Devices** (`Cisco Room Bar / Board Pro`)?", "AI-powered video endpoints supporting Webex native mode, Microsoft Teams Rooms (MTR) interoperability, speaker tracking, noise removal, and Control Hub telemetry.", "Modern video endpoints", ["350-801", "roomos"]),
    ("T7", "CLCOR v2.0 Collab", "DEFINITION", "What is **MOS (Mean Opinion Score)** for voice quality?", "Perceptual voice quality score from 1.0 (unusable) to 5.0 (crystal clear); enterprise G.711 targets **4.0–4.4**, while `< 3.5` indicates noticeable user complaints.", "Voice quality KPI", ["350-801", "qos"]),
    ("T7", "CLCOR v2.0 Collab", "DEFINITION", "What is **RTP vs RTCP** port assignment?", "**RTP** carries media on an **even** UDP port (e.g., 16384); **RTCP** carries jitter/loss/MOS control reports on the next **odd** UDP port (`RTP + 1`, e.g., 16385).", "Even=RTP, Odd=RTCP", ["350-801", "rtp"]),
    ("T7", "CLCOR v2.0 Collab", "DEFINITION", "What is **Webex REST API / Webhooks** used for in Collaboration v2.0?", "Automating user/device/calling provisioning in Control Hub, sending ChatOps Adaptive Cards, and pulling real-time meeting/CDR analytics.", "Collab automation", ["350-801", "webex-api"]),
    ("T7", "CLCOR v2.0 Collab", "DEFINITION", "What is **CUCM AXL (Administrative XML) API**?", "SOAP/XML HTTPS API (`https://<pub>:8443/axl/`) for programmatic CRUD provisioning of CUCM phones, lines, CSS, route patterns, and users.", "CUCM SOAP API", ["350-801", "axl"]),
    ("T7", "CLCOR v2.0 Collab", "DEFINITION", "What is **CUCM Call Park** vs **Directed Call Park** vs **Call Pickup**?", "Call Park places a call on an auto-assigned park DN; Directed Call Park lets you pick a specific slot; Call Pickup lets a group member answer another ringing phone.", "Call handling features", ["300-815", "cucm"]),
    ("T7", "CLCOR v2.0 Collab", "DEFINITION", "Which active papers make up 2026 CCNP Collaboration v2.0 (Track 7)?", "Core `350-801 CLCOR v2.0` + `300-815 CLACC`, `300-820 CLHCT`, and Cloud Customer Experience (Webex Contact Center).", "2026 Track 7 active", ["350-801", "delta-2026"]),

    # ==================== DECK 8: CBRCOR Cybersecurity (70 cards) ====================
    ("T8", "CBRCOR Cybersecurity", "DEFINITION", "What changed in CCNP Cybersecurity on February 3, 2026?", "CyberOps Professional was rebranded to **CCNP Cybersecurity** (`350-201 CBRCOR` core + `300-215 CBRFIR` Forensics/IR + `300-220 CBTHD` Threat Hunting/Defending).", "Track 8 CCNP rebrand", ["350-201", "delta-2026"]),
    ("T8", "CBRCOR Cybersecurity", "DEFINITION", "Four phases of **NIST SP 800-61** Incident Response Lifecycle", "1. **Preparation**, 2. **Detection & Analysis**, 3. **Containment, Eradication & Recovery**, 4. **Post-Incident Activity** (Lessons Learned).", "NIST IR lifecycle", ["350-201", "ir"]),
    ("T8", "CBRCOR Cybersecurity", "DEFINITION", "**RFC 3227 Order of Volatility** (collect most volatile first!)", "1. CPU Registers/Cache → 2. Routing/ARP/Process Tables & Live RAM → 3. `/tmp` Temporary FS → 4. Disk → 5. Remote Logs → 6. Physical/Archival media.", "RAM BEFORE Disk!", ["300-215", "rfc3227"]),
    ("T8", "CBRCOR Cybersecurity", "SYMPTOM_CAUSE", "Compromised workstation shows active Cobalt Strike beacon — why NEVER pull the power plug first?", "Powering off destroys volatile RAM (decrypted C2 config, fileless payloads, injected DLLs, active sockets). Isolate on the network (XDR/ISE ANC CoA) and capture RAM first!", "Isolate, don't power off", ["300-215", "dfir"]),
    ("T8", "CBRCOR Cybersecurity", "DEFINITION", "**Pyramid of Pain** (bottom/trivial → top/tough)", "Hash Values → IP Addresses → Domain Names → Network/Host Artifacts → Tools → **TTPs (Tough!)**.", "Hunt TTPs!", ["350-201", "pyramid"]),
    ("T8", "CBRCOR Cybersecurity", "DEFINITION", "Four core vertices of the **Diamond Model of Intrusion Analysis**", "**Adversary**, **Capability**, **Infrastructure**, and **Victim** (plus meta-features like Timestamp, Phase, Result).", "Pivoting framework", ["300-220", "diamond"]),
    ("T8", "CBRCOR Cybersecurity", "DEFINITION", "Seven phases of the **Lockheed Martin Cyber Kill Chain**", "1. Reconnaissance → 2. Weaponization → 3. Delivery → 4. Exploitation → 5. Installation → 6. Command & Control (C2) → 7. Actions on Objectives.", "7 Kill Chain stages", ["350-201", "kill-chain"]),
    ("T8", "CBRCOR Cybersecurity", "DEFINITION", "What is **MITRE ATT&CK** Tactics vs Techniques vs Procedures?", "**Tactics** = adversary goal ('Why', e.g., Credential Access `TA0006`); **Techniques** = method ('How', e.g., OS Credential Dumping `T1003`); **Procedures** = exact tool/command implementation.", "Why / How / Exact", ["350-201", "mitre"]),
    ("T8", "CBRCOR Cybersecurity", "DEFINITION", "What is **MITRE D3FEND**?", "Countermeasure knowledge graph mapping defensive controls (Harden, Detect, Isolate, Deceive, Evict) directly against offensive MITRE ATT&CK techniques.", "Defensive ATT&CK twin", ["300-220", "mitre"]),
    ("T8", "CBRCOR Cybersecurity", "DEFINITION", "**STIX 2.1** vs **TAXII 2.1** in Cyber Threat Intelligence", "**STIX 2.1** = structured JSON format for threat objects/indicators; **TAXII 2.1** = HTTPS RESTful transport protocol exchanging STIX collections.", "JSON format + HTTPS API", ["350-201", "stix"]),
    ("T8", "CBRCOR Cybersecurity", "DEFINITION", "Detection Rule Triad: **Sigma**, **YARA**, and **Snort 3 / Suricata**", "**Sigma** = generic YAML SIEM log rules; **YARA** = file/binary/RAM byte & string signatures; **Snort 3 / Suricata** = live network packet IPS/IDS rules.", "Logs / Files / Packets", ["350-201", "detection"]),
    ("T8", "CBRCOR Cybersecurity", "DEFINITION", "What is **Chain of Custody** in digital forensics (300-215 CBRFIR)?", "Unbroken chronological log documenting who collected, hashed (`SHA-256`), transferred, stored, and analyzed an evidence artifact—proving zero tampering in legal proceedings.", "Legal admissibility", ["300-215", "dfir"]),
    ("T8", "CBRCOR Cybersecurity", "DEFINITION", "Purpose of a **Hardware Write-Blocker** during disk imaging", "Blocks all write commands to a suspect drive while permitting bit-for-bit read imaging (`dd`/`dc3dd`/`FTK Imager`) so original MACB timestamps and hashes stay untouched.", "Zero alteration", ["300-215", "dfir"]),
    ("T8", "CBRCOR Cybersecurity", "DEFINITION", "Volatility 3 plugins: `windows.pslist` vs `windows.psscan` vs `windows.pstree`", "`pslist` walks active EPROCESS linked list; `psscan` carves raw RAM pools to uncover **DKOM-hidden/unlinked processes**; `pstree` displays parent-child process hierarchy.", "psscan catches rootkits", ["300-215", "volatility"]),
    ("T8", "CBRCOR Cybersecurity", "DEFINITION", "Volatility 3 plugin `windows.malfind`", "Scans process memory for anonymous executable `PAGE_EXECUTE_READWRITE` (RWX) regions containing injected shellcode, reflective DLLs, or hollowed PE (`MZ`) headers.", "Catches memory injection", ["300-215", "volatility"]),
    ("T8", "CBRCOR Cybersecurity", "DEFINITION", "Volatility 3 plugin `windows.netscan` and `windows.cmdline`", "`netscan` recovers active and recently closed TCP/UDP sockets from RAM; `cmdline` extracts full command-line arguments (catching obfuscated PowerShell).", "Sockets & CLI args", ["300-215", "volatility"]),
    ("T8", "CBRCOR Cybersecurity", "DEFINITION", "Critical Windows Security Event IDs: `4624`, `4625`, `4648`, `4688`, `4769`, `1102`", "`4624`=Logon success (Type 3=Net, 10=RDP); `4625`=Failed logon; `4648`=Explicit creds; `4688`=Process create; `4769`=Kerberos TGS (0x17=Kerberoast!); `1102`=Audit log cleared.", "Must-know Windows IDs", ["300-215", "windows"]),
    ("T8", "CBRCOR Cybersecurity", "DEFINITION", "Sysmon Event IDs `1`, `3`, `7`, `8`, `10`, `11`, `22`", "`1`=Process Create (with hash+parent!); `3`=Network Conn; `7`=Image/DLL Load; `8`=CreateRemoteThread; `10`=ProcessAccess (LSASS dump!); `11`=FileCreate; `22`=DNS Query.", "Goldmine EDR telemetry", ["300-220", "sysmon"]),
    ("T8", "CBRCOR Cybersecurity", "DEFINITION", "What is **Kerberoasting** (`MITRE T1558.003`) and how do you detect it?", "Attacker requests Kerberos TGS service tickets (`Event 4769`) for SPN accounts—especially downgraded to weak **`0x17` RC4-HMAC**—and cracks the service account password offline.", "Watch 4769 + 0x17 RC4", ["300-220", "ad-sec"]),
    ("T8", "CBRCOR Cybersecurity", "DEFINITION", "What is a **Golden Ticket** vs **Silver Ticket** Active Directory attack?", "**Golden Ticket**: forged TGT signed with stolen `krbtgt` hash (grants domain-wide persistence); **Silver Ticket**: forged TGS signed with a specific service account hash (no DC traffic!).", "krbtgt vs service hash", ["300-220", "ad-sec"]),
    ("T8", "CBRCOR Cybersecurity", "DEFINITION", "What is **DCSync** (`MITRE T1003.006`)?", "Compromised account with `DS-Replication-Get-Changes(-All)` rights impersonates a Domain Controller to pull password hashes (`krbtgt`/Admin) directly via MS-DRSR without touching `ntds.dit` on disk.", "Watch Event 4662!", ["300-220", "ad-sec"]),
    ("T8", "CBRCOR Cybersecurity", "DEFINITION", "What is **Pass-the-Hash (PtH)** vs **Pass-the-Ticket (PtT)**?", "PtH authenticates over NTLM (`4624 Type 3`) using stolen NTLM hash directly without cracking the password; PtT injects stolen Kerberos `.kirbi`/`ccache` tickets into memory.", "Lateral movement", ["300-220", "ad-sec"]),
    ("T8", "CBRCOR Cybersecurity", "DEFINITION", "What is **Living off the Land (LotL / LOLBins)**?", "Adversaries abuse legitimate pre-installed signed OS tools (`powershell.exe`, `certutil.exe`, `mshta.exe`, `rundll32.exe`, `wmic.exe`) to evade static AV hashes.", "Detect via parent-child!", ["350-201", "lotl"]),
    ("T8", "CBRCOR Cybersecurity", "DEFINITION", "What is **Process Hollowing** (`MITRE T1055.012`)?", "Malware spawns a legitimate process (`svchost.exe`) suspended, unmaps its real code, writes malicious PE code into its memory, and resumes execution under the trusted process name.", "Caught by `malfind`/EDR", ["300-215", "malware"]),
    ("T8", "CBRCOR Cybersecurity", "DEFINITION", "What is **DLL Search Order Hijacking / Sideloading**?", "Placing a trojanized DLL into an application's working directory so a legitimate signed `.exe` loads the attacker's malicious DLL ahead of System32.", "Watch Sysmon Event 7", ["300-220", "malware"]),
    ("T8", "CBRCOR Cybersecurity", "DEFINITION", "Windows Persistence Artifacts to check in CBRFIR", "Registry `Run`/`RunOnce` keys, Scheduled Tasks (`schtasks`/Event 4698), Windows Services (`Event 7045`), WMI Permanent Event Subscriptions, and Startup folder.", "Persistence hunting", ["300-215", "windows"]),
    ("T8", "CBRCOR Cybersecurity", "DEFINITION", "Windows Forensic Execution Artifacts: **Prefetch**, **Amcache**, **Shimcache (AppCompatCache)**, **SRUM**", "Prefetch (`.pf`): run count + last 8 run times; Amcache: SHA-1 hashes & install paths; Shimcache: binary existence/mod times; SRUM: per-app network bytes & CPU history.", "Prove binary execution", ["300-215", "windows"]),
    ("T8", "CBRCOR Cybersecurity", "DEFINITION", "NTFS `$MFT` Timestomping detection (`$STANDARD_INFORMATION` vs `$FILE_NAME`)", "User-mode tools alter `$STANDARD_INFORMATION` timestamps easily, whereas `$FILE_NAME` timestamps are updated only by the Windows kernel—a mismatch (`SI < FN`) proves timestomping!", "SI vs FN mismatch!", ["300-215", "ntfs"]),
    ("T8", "CBRCOR Cybersecurity", "DEFINITION", "Linux DFIR persistence & log locations", "Logs: `/var/log/auth.log` or `/var/log/secure`, `auditd` (`/var/log/audit/audit.log`), `journalctl`. Persistence: `/etc/crontab`, `/etc/systemd/system/`, `~/.ssh/authorized_keys`, `/etc/ld.so.preload`.", "Linux IR checklist", ["300-215", "linux"]),
    ("T8", "CBRCOR Cybersecurity", "DEFINITION", "What is **Cisco XDR** (Extended Detection and Response)?", "Cloud-native SOC platform correlating telemetry across Network (SNA/Firewall), Endpoint (Secure Endpoint), Email, Cloud, Identity (ISE/Duo), and 3rd-party tools with automated SOAR playbooks.", "Unified SOC + SOAR", ["350-201", "xdr"]),
    ("T8", "CBRCOR Cybersecurity", "ACRONYM", "What is **SOAR** (Security Orchestration, Automation, and Response)?", "Automates repetitive Tier-1/2 SOC workflows (enrichment via Talos/VirusTotal, ticket creation, ISE ANC quarantine, Umbrella domain block) via REST API playbooks to slash MTTR.", "Slashes MTTR", ["350-201", "soar"]),
    ("T8", "CBRCOR Cybersecurity", "DEFINITION", "What is **Traffic Light Protocol (TLP:RED / AMBER+STRICT / AMBER / GREEN / CLEAR)**?", "Standard CTI sharing classification: `RED`=named recipients only; `AMBER`=org + need-to-know clients; `GREEN`=community wide; `CLEAR`=public unrestricted.", "CTI sharing rules", ["350-201", "tlp"]),
    ("T8", "CBRCOR Cybersecurity", "DEFINITION", "What is **Zeek (formerly Bro)** in Network Threat Hunting (`300-220 CBTHD`)?", "Passive network security monitor converting raw packets into rich structured protocol logs (`conn.log`, `dns.log`, `http.log`, `ssl.log`, `files.log`) ideal for high-speed hunting.", "Structured NSM logs", ["300-220", "zeek"]),
    ("T8", "CBRCOR Cybersecurity", "DEFINITION", "What are **JA3 / JA4** TLS Client Fingerprints?", "Hashes TLS ClientHello parameters (version, ciphers, extensions, ALPN) so threat hunters can spot malware libraries (Cobalt Strike, Sliver, Python) even when traffic is TLS 1.3 encrypted and IPs rotate!", "Encrypted C2 hunting", ["300-220", "ja4"]),
    ("T8", "CBRCOR Cybersecurity", "DEFINITION", "How do threat hunters detect **DNS Tunneling / Exfiltration**?", "Hunt for high Shannon entropy long subdomain strings, abnormally high TXT/NULL/CNAME query counts to one rare apex domain, and regular periodic query timing.", "MITRE T1071.004", ["300-220", "dns"]),
    ("T8", "CBRCOR Cybersecurity", "DEFINITION", "How do threat hunters defeat **Jittered C2 Beaconing**?", "Analyze inter-arrival time statistical histograms/FFT clustering, consistent low-byte-size periodic callbacks, long-duration connections, and rare JA4/SNI combinations.", "Statistical beaconing", ["300-220", "beaconing"]),
    ("T8", "CBRCOR Cybersecurity", "DEFINITION", "What is **Wireshark / `tshark`** display filter to extract HTTP POSTs or TLS SNI hostnames?", "HTTP POST: `http.request.method == \"POST\"`; TLS SNI: `tls.handshake.extensions_server_name`; TCP follow: `tshark -q -z follow,tcp,ascii,0`.", "Packet forensics", ["300-215", "wireshark"]),
    ("T8", "CBRCOR Cybersecurity", "DEFINITION", "What is **PCAP vs NetFlow/IPFIX** trade-off in SOC retention?", "Full PCAP captures 100% payload bytes (high storage, days of retention); NetFlow/IPFIX stores tiny flow metadata headers (months/years of historical lateral-movement visibility).", "Payload vs Long-term metadata", ["350-201", "pcap"]),
    ("T8", "CBRCOR Cybersecurity", "DEFINITION", "Static vs Dynamic Malware Analysis (300-215 CBRFIR)", "**Static**: inspects hashes, strings, PE imports, YARA, disassembly (`objdump`/`Ghidra`) WITHOUT running binary; **Dynamic**: executes binary inside an isolated sandbox (Cisco Secure Malware Analytics) to observe C2/registry/files.", "Safe analysis workflow", ["300-215", "malware"]),
    ("T8", "CBRCOR Cybersecurity", "DEFINITION", "What is **Packing / High PE Section Entropy (`> 7.2`)** in static malware triage?", "Packers/crypters (UPX, custom loaders) compress/encrypt malware payloads to hide strings and imports, elevating PE section Shannon entropy near 8.0.", "Signals obfuscation", ["300-215", "malware"]),
    ("T8", "CBRCOR Cybersecurity", "DEFINITION", "What is **Cyber Threat Hunting Hypothesis Loop** (300-220 CBTHD)?", "1. Form Hypothesis (ATT&CK/CTI/Anomaly) → 2. Collect & Analyze Telemetry → 3. Uncover & Validate TTPs → 4. Enrich & Automate into Permanent SIEM/EDR Detections.", "Continuous hunt maturity", ["300-220", "hunting"]),
    ("T8", "CBRCOR Cybersecurity", "DEFINITION", "What are **MTTD** (Mean Time to Detect) and **MTTR** (Mean Time to Respond/Remediate)?", "Core SOC KPIs measuring average elapsed time from initial compromise to detection (MTTD) and from detection to full containment/remediation (MTTR).", "SOC efficiency metrics", ["350-201", "soc"]),
    ("T8", "CBRCOR Cybersecurity", "DEFINITION", "True Positive, False Positive, True Negative, False Negative in SOC Detection", "**FP** = benign alert causing analyst fatigue; **FN** = MISSED real attack (most dangerous!). Goal: minimize FN while tuning down FP.", "FN = missed breach!", ["350-201", "soc"]),
    ("T8", "CBRCOR Cybersecurity", "DEFINITION", "What is **Purple Teaming**?", "Collaborative exercise where Red Team executes specific MITRE ATT&CK TTPs transparently alongside Blue Team to immediately measure, tune, and validate SIEM/EDR detection gaps.", "Red + Blue synergy", ["300-220", "purple-team"]),
    ("T8", "CBRCOR Cybersecurity", "DEFINITION", "What is **Atomic Red Team** / **Caldera**?", "Open-source adversary emulation frameworks running controlled, repeatable MITRE ATT&CK technique tests to verify SOC alert firing and telemetry coverage.", "Detection validation", ["300-220", "emulation"]),
    ("T8", "CBRCOR Cybersecurity", "DEFINITION", "What is **CVSS v3.1 / v4.0** vs **EPSS** vs **CISA KEV** in Vulnerability Prioritization?", "CVSS scores technical severity (0–10); **EPSS** predicts 30-day real-world exploitation probability; **CISA KEV** lists vulnerabilities actively exploited in the wild (patch IMMEDIATELY!).", "Risk-based patching", ["350-201", "vuln"]),
    ("T8", "CBRCOR Cybersecurity", "DEFINITION", "What is **CloudTrail / Azure Activity / GCP Cloud Audit Logs** in Cloud IR?", "Immutable control-plane API audit trails recording IAM privilege escalations (`CreateAccessKey`, `AssumeRole`, `AttachUserPolicy`), snapshot exfiltration, and logging tampering.", "Cloud DFIR lifeline", ["300-215", "cloud-ir"]),
    ("T8", "CBRCOR Cybersecurity", "DEFINITION", "What is **AWS IMDSv2** security mitigation against SSRF attacks?", "Requires session-oriented HTTP `PUT` token headers (`X-aws-ec2-metadata-token`) before reading `169.254.169.254` IAM credentials, defeating simple GET SSRF cloud-key theft.", "Blocks SSRF cred theft", ["350-201", "cloud-sec"]),
    ("T8", "CBRCOR Cybersecurity", "DEFINITION", "What is **Container Escape** detection in Kubernetes SOC hunting?", "Monitor for `privileged: true` pods, mounted host `/var/run/docker.sock` or `/`, unexpected `nsenter`/`chroot` syscalls, and eBPF runtime alerts (Falco/Tetragon).", "K8s runtime defense", ["300-220", "k8s-sec"]),
    ("T8", "CBRCOR Cybersecurity", "DEFINITION", "What is **Software Bill of Materials (SBOM)** and Supply Chain Attack defense?", "Machine-readable inventory (CycloneDX/SPDX) of all open-source/third-party packages enabling instant impact discovery when zero-days (e.g., Log4Shell/XZ) hit.", "Supply chain visibility", ["350-201", "sbom"]),
    ("T8", "CBRCOR Cybersecurity", "DEFINITION", "What is **MITRE ATT&CK `T1003.001` LSASS Memory Dumping**?", "Attackers read credentials from `lsass.exe` using Mimikatz, `comsvcs.dll MiniDump`, or `procdump`. Mitigate with **Windows Credential Guard** (VBS) + RunAsPPL + Sysmon Event 10 monitoring.", "Protect LSASS!", ["300-220", "edr"]),
    ("T8", "CBRCOR Cybersecurity", "DEFINITION", "What is **Adversary-in-the-Middle (AiTM) Phishing** (`Evilginx`)?", "Reverse-proxy phishing site captures BOTH password AND post-MFA session cookie in real time—defeated by phishing-resistant **FIDO2/WebAuthn** (Cisco Duo Passwordless) and token binding.", "FIDO2 defeats AiTM!", ["300-220", "phishing"]),
    ("T8", "CBRCOR Cybersecurity", "DEFINITION", "What is **Ransomware Double Extortion** and pre-encryption hunting signals?", "Attackers exfiltrate data BEFORE encrypting (`rclone`, `megasync`, `7z` staging) and threaten public leak; hunt for shadow-copy deletion (`vssadmin delete shadows`), abnormal SMB sweeps, and bulk cloud uploads.", "Catch before encryption!", ["300-220", "ransomware"]),
    ("T8", "CBRCOR Cybersecurity", "DEFINITION", "What is **Base64 / PowerShell `-EncodedCommand` (`-enc`)** obfuscation?", "Attackers encode scripts in UTF-16LE Base64 to evade simple string alerts; enable **PowerShell Script Block Logging (Event 4104)** to log the final de-obfuscated script automatically!", "Event 4104 auto-decodes", ["300-215", "powershell"]),
    ("T8", "CBRCOR Cybersecurity", "DEFINITION", "What is **Cisco Secure Malware Analytics (formerly Threat Grid)**?", "Cloud/on-prem dynamic detonation sandbox analyzing suspicious files/URLs to extract behavioral IOCs, C2 PCAPs, MITRE ATT&CK mappings, and threat scores.", "Cisco sandbox", ["350-201", "sandbox"]),
    ("T8", "CBRCOR Cybersecurity", "DEFINITION", "What is **Cisco ISE Adaptive Network Control (ANC)** in SOAR containment?", "REST API (`PUT /ers/config/ancendpoint/apply`) allowing Cisco XDR/SIEM to dynamically quarantine a compromised MAC/IP via RADIUS CoA in seconds while preserving RAM.", "API-driven NAC quarantine", ["350-201", "ise", "soar"]),
    ("T8", "CBRCOR Cybersecurity", "DEFINITION", "What is **Cyber Deception / Honeytokens / Canary Credentials**?", "Planting fake credentials, fake SMB shares, or decoy API keys that legitimate users never touch—producing near-zero-FP high-fidelity breach alerts the instant an attacker touches them.", "Zero-FP breach trap", ["300-220", "deception"]),
    ("T8", "CBRCOR Cybersecurity", "DEFINITION", "What is **SIEM Correlation Rule** vs **UEBA (User and Entity Behavior Analytics)**?", "Correlation rules match deterministic multi-event patterns (e.g., 50 failed logons + 1 success); UEBA uses ML baselines to spot anomalous behavior (e.g., impossible travel, 3 AM bulk DB pull).", "Rules + ML baselines", ["350-201", "siem"]),
    ("T8", "CBRCOR Cybersecurity", "DEFINITION", "What is **Log Normalization & Parsing (CEF / LEEF / OCSF)**?", "Maps heterogeneous vendor log fields (`src_ip`, `ClientIP`, `c-ip`) into a unified schema (**OCSF** — Open Cybersecurity Schema Framework) so cross-vendor detection rules work seamlessly.", "Unified log schema", ["350-201", "siem"]),
    ("T8", "CBRCOR Cybersecurity", "DEFINITION", "What is **Cisco Vulnerability Management (formerly Kenna Security)**?", "Risk-based vulnerability intelligence platform fusing scanner output, Talos exploit telemetry, EPSS, and asset business criticality to prioritize the ~5% of CVEs that actually matter.", "Risk-based VM", ["350-201", "vuln"]),
    ("T8", "CBRCOR Cybersecurity", "DEFINITION", "What is **Network Time Synchronization (NTP / UTC)** requirement in DFIR?", "All firewalls, endpoints, AD DCs, and SIEMs MUST sync to NTP and log in **UTC**—otherwise cross-host timeline reconstruction during an incident becomes legally and technically unreliable.", "Always log in UTC!", ["300-215", "dfir"]),
    ("T8", "CBRCOR Cybersecurity", "DEFINITION", "What is **Tabletop Exercise (TTX)** in Incident Response Preparation?", "Discussion-based simulation walking SOC, IT, Legal, PR, and Executive teams through a realistic breach (e.g., ransomware/cloud takeover) to uncover playbook and communication gaps before crisis strikes.", "Test IR playbooks", ["350-201", "ir"]),
    ("T8", "CBRCOR Cybersecurity", "DEFINITION", "What is **Containment: Short-Term vs Long-Term** in NIST IR?", "Short-term stops immediate bleeding (host isolation, C2 block, disable compromised account); long-term applies temporary fixes while rebuilding clean systems and preserving forensic evidence.", "Stop bleed → Clean rebuild", ["300-215", "ir"]),
    ("T8", "CBRCOR Cybersecurity", "DEFINITION", "Why must you NEVER alert an APT adversary prematurely by fixing one machine at a time during **Eradication**?", "Piecemeal cleanup tips off the adversary to trigger alternate backdoors or wipe logs; first map the FULL blast radius across AD/cloud/endpoints, then execute coordinated simultaneous eradication!", "Map full scope first!", ["300-215", "ir"]),
    ("T8", "CBRCOR Cybersecurity", "DEFINITION", "What is **Post-Incident Activity (Blameless Postmortem)**?", "Reviews root cause, timeline, MTTD/MTTR metrics, and converts every finding into new Sigma/YARA rules, architectural hardening, and updated IR playbooks.", "Close the loop", ["350-201", "ir"]),
    ("T8", "CBRCOR Cybersecurity", "DEFINITION", "What is **YARA Rule Structure** (`meta`, `strings`, `condition`)?", "`meta`: author/ATT&CK info; `strings`: text/hex/regex byte patterns (`$a = { 4D 5A }`); `condition`: boolean logic (`$a at 0 and 2 of ($s*)`).", "Malware hunter syntax", ["300-215", "yara"]),
    ("T8", "CBRCOR Cybersecurity", "DEFINITION", "What is **Wireshark TLS Decryption via `SSLKEYLOGFILE`**?", "Decrypts TLS 1.2/1.3 PCAPs inside a lab/sandbox using exported ephemeral pre-master session secrets without needing the server's RSA private key (which doesn't work with TLS 1.3 ECDHE anyway!).", "Decrypts PFS TLS 1.3", ["300-215", "wireshark"]),
    ("T8", "CBRCOR Cybersecurity", "DEFINITION", "What is **DNS Sinkholing** in threat defense?", "Redirects malicious C2 domain lookups to an internal benign sinkhole IP—both breaking malware C2 AND immediately identifying every infected internal host trying to connect!", "Breaks C2 + finds hosts", ["300-220", "dns"]),
    ("T8", "CBRCOR Cybersecurity", "DEFINITION", "What is **Cisco Talos Incident Response (Talos IR)** retainer role?", "Provides 24/7 emergency DFIR surge expertise, threat intelligence, and proactive readiness assessments for major enterprise breaches.", "Emergency IR partner", ["350-201", "ir"]),
    ("T8", "CBRCOR Cybersecurity", "DEFINITION", "Which active exams make up 2026 CCNP Cybersecurity (Track 8)?", "Core `350-201 CBRCOR` + `300-215 CBRFIR` (Forensic Analysis & IR) and `300-220 CBTHD` (Threat Hunting & Defending).", "2026 Track 8 active", ["350-201", "delta-2026"]),
])

FLASHCARDS: list[dict[str, Any]] = [
    {
        "id": f"FC_{idx:03d}",
        "domain_id": dom,
        "deck_name": deck,
        "card_type": ctype,
        "front": front,
        "back": back,
        "hint": hint,
        "tags": tags,
    }
    for idx, (dom, deck, ctype, front, back, hint, tags) in enumerate(_RAW_FLASHCARDS, start=1)
]


def get_bundle() -> dict[str, Any]:
    """Return the complete verified offline content bundle for App 4: CcnpNexus."""
    return {
        "meta": dict(META),
        "domains": list(DOMAINS),
        "lessons": list(LESSONS),
        "questions": list(QUESTIONS),
        "labs": list(LABS),
        "cheatsheets": list(CHEATSHEETS),
        "flashcards": list(FLASHCARDS),
        "cram_vault": list(CRAM_VAULT),
    }
