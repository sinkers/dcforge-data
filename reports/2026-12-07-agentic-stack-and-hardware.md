# Agentic AI: NVIDIA's special-purpose hardware, the stack layers, and how the cluster differs

sd-dc ref-arch research note (stream D), 7 December 2026. Sources accessed 7 December 2026. Facts and feature maps
only; no recommended stack. Bracketed numbers [n] refer to the source list at the end. **Derived** marks arithmetic
on published figures; everything else is as published.

Data: `data/agentic-stack.yaml` (9 layers, 66 options, 556 cells, 247 sources). Page:
`reports/2026-12-07-agentic-stack-feature-map.html` (built by `tools/build_agentic_map.py`). Equipment:
22 new `equipment/models/**` files. Architectures: `catalogue/architectures/nvidia-enterprise-ra-vera-rubin-nvl72.yaml`,
`catalogue/architectures/nvidia-enterprise-ra-rtx-pro-2-8-5-200.yaml`.

## Answer first

**1. What NVIDIA has for agentic AI.** Since GTC 2026 (16 March) NVIDIA sells one system per job in an agentic
"AI factory" [1][2]:

| Job in an agentic system | NVIDIA system | Status, 7 Dec 2026 | Power published? |
|---|---|---|---|
| Prefill, attention, training, general LLM serving | Vera Rubin NVL72 (72 Rubin GPU, 36 Vera CPU) | "Available Now" [3]; RA published [4] | Yes: rack "up to 227kW Thermal Design Power" [4] |
| Low-latency decode; agent safety/security models | Groq 3 LPX rack (256 LPUs, 128 GB SRAM) | "In full production" (24 Aug 2026) [5] | No |
| Shared KV cache / context memory ("G3.5" tier) | CMX on BlueField-4 STX (partner-built) | Partners "second half of 2026" [6] | No |
| Agent sandboxes, tool calls, code execution, RL environments | Vera CPU Rack (256 Vera CPUs, liquid) and 1U/2U Vera servers incl. MGX Vera C2 | Vera "in full production" [7]; Supermicro rack "available to quote" [8]; Dell rack Q1 CY27 [9] | NVIDIA: no; Supermicro rack: 208 kW [10] |
| CPU-heavy agent work plus small-model inference, enterprise air-cooled | Vera RTX PRO Server (2 Vera + 2 or 8 RTX PRO 6000 BSE, 2U/4U air) | Announced GTC DC 1 Dec 2026; partners 1H 2027 [11] | No |
| Long-context prefill (2025 plan) | Rubin CPX / VR NVL144 CPX | Announced Sept 2025 for end-2026 [12]; absent from GTC 2026, reported off the roadmap; NVIDIA has published no cancellation [13] | No |

**2. How the stack layers look.** Above the hardware an agentic stack has eight software layers (Figure 1 of the
HTML page): model serving (engines + orchestration), KV-cache/context tiers, infrastructure scheduling, agent
runtime, tool sandboxes, retrieval, guardrails, observability/evals. NVIDIA has an entry in every layer (Dynamo,
NIXL/CMX, Grove/KAI/Run:ai, NeMo Agent Toolkit then NeMo Fabric/Relay, OpenShell, NeMo Retriever/cuVS, NeMo
Guardrails/Nemotron safety, NeMo Evaluator) and in each layer there are open-source alternatives with comparable
documented features (section 3).

**3. How the physical cluster differs from a training cluster.** The only NVIDIA design that sizes the agentic
parts is the Vera Rubin NVL72 RA [4]. Its sample 1-SU layout is **12 racks: 3 GPU, 3 CPU-sandbox, 1 CMX, 1 support,
2 E-W switch, 2 N-S switch** [14]. It prescribes **one 2U MGX Vera C2 (2 Vera CPUs) per GPU compute tray** [15]. That
makes the CPU:GPU ratio 1:1 by socket instead of 1:2 inside the NVL72 rack (derived), adds air-cooled racks with 70
kW cooling sidecars beside the liquid GPU racks [14], and moves the North-South share of fabric bandwidth from 0.125
to about 0.36 of East-West (derived, section 4).

## 1. NVIDIA special-purpose hardware for agentic AI

### 1.1 Vera CPU and the CPU-only racks (sandboxes, tools, RL)

- **Vera CPU**: 88 Olympus Arm cores, 176 threads (Spatial Multithreading), up to 1.5 TB SOCAMM LPDDR5X and 1.2 TB/s,
  NVLink-C2C 1.8 TB/s, 88 PCIe Gen6 lanes (CPU-only) and CXL 3.1, 250-450 W configurable TDP, 1S and 2S servers, air
  or liquid [16]. NVIDIA: "the world's first processor purpose-built for the age of agentic AI and reinforcement
  learning"; "in full production and will be available from partners in the second half of this year" (16 Mar 2026) [7].
  Claims (vendor): "1.8x" vs x86 on compilation and Python tool chains [16]; 1.64x across 69 agentic tasks [11].
- **Vera CPU Rack (NVIDIA MGX reference)**: 48U MGX, 100% liquid cooled; 256 CPUs, 22,528 cores, 45,056 threads;
  up to 400 TB LPDDR5X (200 TB recommended), 300 TB/s; ">22,500 concurrent CPU environments"; BlueField-4 supported;
  values "preliminary and subject to change"; no power, dimensions or weight [16].
- **Supermicro SRS-VCPU-256-M0** (22 Oct 2026): 32 x 1U trays, each 4 dual-Vera nodes and 4 BlueField-4; 48U MGX v1.2
  busbar rack 600 x 1,200 x 2,296 mm; **208 kW operating power**; 3 x 3U 110 kW AC shelves (2+1) or 3 x 90 kW DC-DC
  shelves from an 800 VDC sidecar with BBUs; DLC-2 100% liquid; up to 32 TB E1.S per tray; "available to quote" [8][10].
- **Dell PowerEdge M9882** (GTC Berlin, 21 Oct 2026): 48U, 256 Vera CPUs, Q1 CY27; memory, network, power not
  published [9].
- **MGX Vera C2** (NVIDIA reference, used by the RA): 2RU air-cooled, two Vera CPUs, one OS domain under a BlueField-3
  B3220; 18 per rack with a 70 kW cooling sidecar per rack [14][15]. OEM 2U air Vera servers: **HPE ProLiant Compute
  DL394 Gen12** (Vera C2, 3 TB, up to 2 double-wide GPUs, iLO 7) [17]; **Supermicro ARS-222GL-NR** (Vera C2, up to 4
  double-wide GPUs, 4 x 3000 W 3+1 per datasheet; Supermicro's own pages disagree) [18]; **Dell PowerEdge R8822** (2U
  air, 2S, up to 4 double-wide GPUs, "ships this month", Oct 2026) [9]. 1U: **Supermicro ARS-122L-NR** (2 Vera at 480 W
  TDP, 3 TB, no GPU, max 2 BlueField-3, 2 x 2700 W 1+1, 438.4 x 43.6 x 900 mm, 15.26 kg) [19]. Dell also announced
  R9822 (3U air) and M9822 (100% DLC) in June 2026 [20]. Lenovo, ASUS, GIGABYTE, QCT, Foxconn are listed Vera
  partners [7]; no Lenovo Vera CPU server model was found.

### 1.2 Groq 3 LPX (decode and safety models)

256 Groq 3 LPUs (LP30) per NVIDIA MGX ETL rack: 500 MB SRAM and 150 TB/s per LPU, 128 GB SRAM, 40 PB/s, 640 TB/s
scale-up, 12 TB DDR5 per rack [21]. Rubin does prefill/context; "LPX accelerates latency-sensitive decode"; 3,400
output tok/s on Gemma 4 31B at 100K context (Artificial Analysis, vendor-reported); Nebius first cloud [5]. At GTC DC
NVIDIA positioned it for agent safety models ("up to 20x faster input processing" in CrowdStrike tests) [11].
Tray: StorageReview's text says a 2U liquid tray with 16 LPUs, host CPU, BlueField-4 or ConnectX-9, 400 GbE; its own
image caption says 1U with 8 LPUs [22]. **Dell PowerEdge XE9810**: 16 DLC trays, Q1 CY27 [9]. No power published
anywhere. NVIDIA also published a GB300 NVL72 (prefill) + Cerebras CS-3 (decode) reference design orchestrated by
Dynamo (GTC DC) [23].

### 1.3 BlueField-4, STX and CMX (context memory)

- **CMX** = "AI-native context tier for long-context, multi-turn, and agentic AI inference"; BlueField-4 manages NVMe,
  offloads KV integrity and encryption; DOCA Memos key-value API; Dynamo routes to where KV already resides; "up to
  5x" throughput claims [6][24]. Tier model: G1 HBM, G2 host DRAM, G3 local SSD, **G3.5 CMX** Ethernet flash, G4 shared
  storage; Dynamo KV managers prefetch from CMX into G2/G1 via NIXL; NVMe-oF incl. KV extensions [25].
- **BlueField-4 STX** = modular storage reference architecture; storage processor = Vera CPU + ConnectX-9. Storage
  co-designers: Cloudian, DDN, Dell, Everpure, Hitachi Vantara, HPE, IBM, MinIO, NetApp, Nutanix, VAST, WEKA;
  manufacturing: AIC, Supermicro, QCT; partner platforms 2H 2026 [6]. OCP 2026 showed a single-Vera STX board with
  soldered LPDDR5X and one M.2 [26].
- In the VR RA: each CMX chassis has **8 x 400GbE**; air or liquid options; the converged fabric reserves 64 x 800GbE
  CMX attachments for 1-15 racks and 128 x 800GbE for 16-27 racks [15].
- **BlueField-4 B4240V** (in each VR tray): liquid-cooled, dual-port QSFP112 2 x 400G, 800 Gb/s, PCIe Gen6; DPU mode
  default [27].
- **Unpublished**: CMX capacity, drive count, chassis RU, power; BlueField-4 core count; STX datasheet not retrieved.

### 1.4 Vera Rubin NVL72 and its agentic positioning

72 Rubin (288 GB HBM4 each, 20.7 TB), 36 Vera, 54 TB LPDDR5X, NVLink 6, 3,600 PF NVFP4 inference; NVIDIA calls it a
"Rack-Scale Agentic AI Supercomputer" [3]. RA: 18 trays (2 Vera, 4 Rubin, 8 ConnectX-9 at 800G, 1 BF4 B4240V), 9
NVLink 6 switch trays, 2 SN2201 on the DC busbar, four 110 kW power shelves (6 x 18.3 kW PSUs), **227 kW rack TDP** [4].
Kyber / Rubin Ultra (NVL144, NVL576) is a 2H 2027 platform with a ~600 kW rack reported; naming unsettled [28]; no
agentic-specific material found, so no model was written.

### 1.5 Vera RTX PRO Server (enterprise, air-cooled)

NVIDIA (1 Dec 2026): air-cooled MGX, 2U and 4U, 2 or 8 RTX PRO 6000 Blackwell Server Edition GPUs, Vera CPUs,
ConnectX-9, BlueField-4; for "sandboxed code execution, tool orchestration and retrieving data from large knowledge
bases"; Cisco, Dell, HPE, Lenovo from 1H 2027; plus a new "Reference Architecture for Data Processing" (Vera RTX PRO +
Spectrum-X + storage) [11]. OEM models found: **ASUS XA P8N-E2X** (4U, 8 GPUs at 600 W, ConnectX-9 8 x 400G QSFP) [29];
**GIGABYTE XV45-VC0-AS1** (4U, 8 GPUs, 3 TB, 8 E1.S, 4 x 3200 W, 10 fans; vendor page blocked, facts from reprints) [30].

### 1.6 DGX Spark / Station

NVIDIA's GTC DC release mentions DGX Station and RTX Spark only as local agent hosts (Rockwell, ServiceNow) [11]; no
cluster positioning found, so they are out of scope.

## 2. NVIDIA reference architectures and blueprints for agentic/inference

| Item | What it is | Hardware it expects | Source |
|---|---|---|---|
| **Vera Rubin NVL72 AI Factory RA** | SU = 3 VR NVL72 racks, 1-27 racks (72-1,944 GPUs), Spectrum-X dual plane; optional MGX Vera C2 sandbox racks and CMX; workloads incl. "agentic AI" | VR NVL72, SN6600-LD/SN6600/SN6810-LD (E-W), SN5610 (N-S), SN2201, MGX Vera C2, CMX | [4][14][15] -> `nvidia-enterprise-ra-vera-rubin-nvl72.yaml` |
| **RTX PRO AI Factory ERA (2-8-5-200)** | 4-node SU, 16/32 nodes; first use case "Agentic AI Inference … small and medium model sizes" | 8 x RTX PRO 6000 BSE, 4 x BF3 B3140H 400G + 1 x B3220; x86 CPUs listed; SN5610, SN2201 | [31] -> `nvidia-enterprise-ra-rtx-pro-2-8-5-200.yaml` |
| HGX / NVL72 (GB300) ERA | already in catalogue; list "complex agentic pipelines" among uses | HGX B300 / GB300 | existing files |
| Enterprise AI Factory **Inference Hub** reference design | Portal + Gateway + backends; RBAC, quotas, inference-aware routing, OTel telemetry; does not prescribe engine or gateway | none specific | [32] |
| **Secure Agent Workspaces with OpenShell** RA | governed agent workspace: identity, network, credentials, policy, audit, human review | MGX Vera C2 referenced from VR RA | [33][15] |
| **AI-Q Research Agent** blueprint RA | sizing on 2-8-5-200: 2 nodes/16 GPUs for 16 concurrent users < 1000 s; 9 nodes/72 GPUs for 100 | RTX PRO 6000 BSE | [34] |
| Enterprise RAG deployment / ingestion / retrieval sizing guides | NeMo Retriever, Milvus, Run:ai or MIG | any ERA | [35] |
| Reference Architecture for Data Processing | announced 1 Dec 2026; no document found yet | Vera RTX PRO, Spectrum-X, storage | [11] |
| NVIDIA AI Data Platform | storage-partner reference design with cuVS and NeMo Retriever | BlueField, GPUs in storage products | `data/agentic-stack.yaml` retrieval layer |

Software NVIDIA names in the VR RA: NVIDIA AI Enterprise (NIM, NeMo, Run:ai included, Kubernetes operators, BCM);
provisioning by Mission Control, DSX software or Red Hat; orchestration "Kubernetes + NeMo Framework + NeMo Agent
Toolkit" [36]. Note the toolkit is deprecated from Oct 2026 with end of life at end 2026, succeeded by NeMo Relay,
Helix and Fabric [37]. Dynamo is not named in the VR RA's software page but is named by the CMX material [24][25].

## 3. The stack as layers: options and documented features

The full matrix is in `data/agentic-stack.yaml` and the HTML page. Counts: 324 ✓, 86 ◐, 71 ✗, 75 ?.

| Layer | What it does | Options mapped | Features | Notable facts |
|---|---|---|---|---|
| Hardware roles | which system does which job | VR NVL72, Groq 3 LPX, CMX, MGX Vera C2, Vera CPU Rack, Vera RTX PRO, Rubin CPX | 8 | power published only for VR NVL72 (NVIDIA) and Supermicro's Vera rack |
| Model serving | engines + orchestration (disaggregation, routing, scaling) | Dynamo 1.7.1, vLLM 0.34, SGLang 1.0, TensorRT-LLM 1.3, NIM, llm-d 1.0, KServe 0.21 | 9 | Dynamo 1.x adds per-request agent hints and session metadata [38]; llm-d (CNCF sandbox) documents session-aware routing and Responses API state [39] |
| KV-cache / context | KV beyond HBM; PD transfer | CMX+DOCA Memos, Dynamo KV managers+NIXL, LMCache, Mooncake, llm-d tiered cache | 8 | only CMX needs specific hardware (BlueField-4 STX); the open options are engine-neutral [25][40][41] |
| Infra scheduling | gang, topology, multi-pod instances | Grove, LWS/DisaggregatedSet, KAI Scheduler, Run:ai | 7 | bare metal, Slurm, BCM, Mission Control are in `cluster-ops/reports/2026-12-07-cluster-management-tooling.md` |
| Agent runtime | agent loop, multi-agent, MCP/A2A, state | NeMo Agent Toolkit, NeMo Fabric, LangGraph, CrewAI, Microsoft Agent Framework, OpenAI Agents SDK, Google ADK, Claude Agent SDK, LlamaIndex | 9 | NeMo Agent Toolkit deprecated; Microsoft Agent Framework succeeds Semantic Kernel and AutoGen |
| Tool sandboxes | isolate code/tool execution (CPU-bound) | OpenShell, kubernetes-sigs/agent-sandbox, gVisor, Kata, Firecracker, E2B, Daytona, Modal | 9 | OpenShell (CNCF, v0.1.11) supports Docker/Podman, Kubernetes, libkrun microVMs and arm64; Daytona went closed-source (Jul 2026) |
| Retrieval | vector/hybrid search, ingestion | NeMo Retriever, cuVS, Milvus, Elasticsearch, OpenSearch, pgvector, Qdrant, Weaviate, AI Data Platform | 8 | nv-ingest renamed NeMo Retriever, default store LanceDB; GPU indexing in Elasticsearch x86_64 only, Qdrant GPU images amd64 only |
| Guardrails | input/output/tool-call checks | NeMo Guardrails, Nemotron safety models, Llama Guard 4, LlamaFirewall, Granite Guardian, Guardrails AI, LLM Guard, gpt-oss-safeguard | 9 | NeMo Guardrails 0.25 checks tool calls; LLM Guard repo archived; Guardrails AI Hub shut Aug 2026 |
| Observability / evals | traces, judges, trajectory evals | OTel GenAI semconv, Langfuse, Phoenix, MLflow, NeMo Evaluator, NeMo Relay, Ragas, DeepEval, W&B Weave | 8 | OTel GenAI conventions v0.1.0 still "Development"; NeMo Evaluator archived 2026-12-30 (successor NeMo Gym); Phoenix is ELv2 |

Arm64 matters because the sandbox and control-plane tier in NVIDIA's agentic designs is Vera (Arm): the matrix
records arm64 support per sandbox and retrieval option.

## 4. How an agentic cluster differs physically from a training cluster

Comparison basis: the VR NVL72 RA with its agentic extensions [14][15] against the same RA's GPU racks alone and the
GB300 NVL72 ERA already in the catalogue.

| Attribute | GPU-only (VR NVL72 racks) | With RA agentic extensions (1 SU) | Basis |
|---|---|---|---|
| Racks per SU | 3 GPU + switch racks | 12: 3 GPU, 3 MGX Vera C2, 1 CMX, 1 support, 2 E-W, 2 N-S | published [14] |
| CPU sockets : GPUs | 108 : 216 (1:2) | 216 : 216 (1:1); 19,008 Vera cores for 216 GPUs | derived: +54 C2 x 2 CPUs |
| CPU cores per GPU | 44 | 88 | derived (88 cores/CPU) |
| Cooling | DLC, 227 kW per rack; 640 kW-class CDUs | adds 3 air racks with a 70 kW cooling sidecar each | published [4][14] |
| Memory tiers | G1 HBM4 62.2 TB, G2 LPDDR5X 162 TB per SU | adds G3.5 CMX (capacity unpublished) and C2 DRAM (unpublished) | derived from [3][4] |
| E-W fabric | 432 x 800G = 345.6 Tb/s per SU | unchanged | derived from RA Table 5 |
| N-S fabric | 108 x 400G = 43.2 Tb/s (0.125 of E-W) | + C2 108 x 200G (21.6) + CMX 128 x 400G (51.2) + storage 14 x 200G (2.8) + customer 54 x 100G (5.4) = 124.2 Tb/s (0.36 of E-W) | derived from RA text and Tables 7/12 |
| N-S switching | SN5610 leaf/spine | 7 leaf (2 CPU pod + 5 services pod) + 4 spine at 1 SU; services pod grows independently | published [15] |
| Network racks | "around the typical 30 kW enterprise planning threshold", up to 8 switches each | same | published [14] |

Other published sizing points:
- Supermicro's dense CPU rack: 208 kW for 256 CPUs, about 0.81 kW per CPU including memory and DPUs (derived) [10].
- GB300 NVL72 ERA (training/inference, catalogue): 1:2 CPU:GPU, N-S 36 x 400G against 72 x 800G E-W per rack, 0.25
  (derived from the catalogue file).
- RTX PRO ERA (agentic inference, small/medium models): >=7 CPU cores per GPU plus 2 for OS and 1 for Spark,
  >=128 GB RAM per GPU, air-cooled, E-W 400G per 2 GPUs [31].
- No NVIDIA document publishes a CPU:GPU ratio for agentic workloads other than the VR RA's 1 C2 per tray; no
  agentic rack power budget beyond the 70 kW sidecar and 30 kW network figures.

## 5. What is unpublished or inconsistent

- Power: Groq 3 LPX (rack, tray, chip), CMX chassis, MGX Vera C2, Vera CPU Rack (NVIDIA), Dell M9882/XE9810/R8822,
  HPE DL394, ASUS XA P8N-E2X; GIGABYTE PSU redundancy.
- Dimensions/weight: VR NVL72 rack, LPX, NVIDIA Vera rack; only Supermicro SRS-VCPU-256-M0 publishes 600 x 1,200 x 2,296 mm.
- Tray U positions in VR NVL72 (no `rack_system` block written).
- CMX capacity, drives, bandwidth; BlueField-4 STX datasheet not read.
- VR RA inconsistencies: C2 N-S links (108 x 200GbE in text vs 36 x 400G transceivers in Table 12); tray boot drive
  (E1.S vs 2 TB M.2); Table 8 columns misaligned; RA calls BlueField-4's embedded CPU "Grace".
- LPX tray: 2U/16 LPUs vs 1U/8 LPUs in the same StorageReview article.
- Supermicro ARS-222GL-NR pages disagree on GPU count, memory, TDP and PSU.
- Dell R9822/M9822: Dell's release returned 403; facts from search extracts. Dell's October material names R8822 (2U).
- Rubin CPX status: press reports only; Kuo report of a 2027 HBM4 version is unconfirmed [13].
- Fetch blocks: gigabyte.com, dell.com, datacenterdynamics.com, hpcwire.com (403); hpe.com timed out.

## Sources

1. NVIDIA, "NVIDIA Vera Rubin Opens Agentic AI Frontier", 2026-03-16. https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Vera-Rubin-Opens-Agentic-AI-Frontier/
2. StorageReview, "NVIDIA GTC 2026: Rubin GPUs, Groq LPUs, Vera CPUs…", 2026-03. https://www.storagereview.com/news/nvidia-gtc-2026-rubin-gpus-groq-lpus-vera-cpus-and-what-nvidia-is-building-for-trillion-parameter-inference
3. NVIDIA Vera Rubin NVL72 product page. https://www.nvidia.com/en-us/data-center/vera-rubin-nvl72/
4. NVIDIA Vera Rubin NVL72 AI Factory RA, System Hardware. https://docs.nvidia.com/reference-architectures/vera-rubin-nvl72-ai-factory/system-hardware
5. NVIDIA blog, "With Groq 3 LPX in Full Production…", 2026-08-24. https://blogs.nvidia.com/blog/vera-rubin-lpx-spectrum-x-nvlink-fusion/
6. NVIDIA, "NVIDIA Launches BlueField-4 STX Storage Architecture…", 2026-03-16. https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Launches-BlueField-4-STX-Storage-Architecture-With-Broad-Industry-Adoption/default.aspx
7. NVIDIA, "NVIDIA Launches Vera CPU, Purpose-Built for Agentic AI", 2026-03-16. https://nvidianews.nvidia.com/news/nvidia-launches-vera-cpu-purpose-built-for-agentic-ai
8. Supermicro press release, Vera CPU Rack, 2026-10-22. https://www.supermicro.com/en/pressreleases/supermicro-introduces-nvidia-vera-cpu-rack-256-cpu-100-liquid-cooled-rack-scale
9. StorageReview, "Dell AI Factory … M9882 Vera CPU rack, XE9810 Groq 3 (GTC Berlin)", 2026-10-21. https://www.storagereview.com/news/dell-ai-factory-nvidia-poweredge-m9882-vera-cpu-rack-xe9810-groq-3-gtc-berlin
10. StorageReview, "Supermicro NVIDIA Vera CPU rack … 208kW", 2026-10-22. https://www.storagereview.com/news/supermicro-nvidia-vera-cpu-rack-256-cpus-400tb-22500-agent-sandboxes-208kw
11. NVIDIA, "NVIDIA and US Technology Leaders Make Agents Faster and Safer" (GTC DC), 2026-12-01. https://nvidianews.nvidia.com/news/nvidia-and-us-technology-leaders-make-agents-faster-and-safer
12. NVIDIA, "NVIDIA Unveils Rubin CPX…", 2025-09-09. https://nvidianews.nvidia.com/news/nvidia-unveils-rubin-cpx-a-new-class-of-gpu-designed-for-massive-context-inference
13. Spheron, "NVIDIA Rubin CPX Explained: The Long-Context Inference GPU That Was Replaced" (secondary). https://www.spheron.network/blog/nvidia-rubin-cpx-long-context-inference/ ; RCR Tech, "Nvidia reportedly revives Rubin CPX" (analyst report, unconfirmed). https://rcrtech.com/semiconductor-news/nvidia-reportedly-revives-rubin-cpx/
14. NVIDIA VR NVL72 RA, Data Center Design. https://docs.nvidia.com/reference-architectures/vera-rubin-nvl72-ai-factory/data-center-design
15. NVIDIA VR NVL72 RA, Workload-specific Cluster Extensions and Network Logical Architecture. https://docs.nvidia.com/reference-architectures/vera-rubin-nvl72-ai-factory/workload-specific-cluster-extensions ; https://docs.nvidia.com/reference-architectures/vera-rubin-nvl72-ai-factory/network-logical-architecture
16. NVIDIA Vera CPU Rack product page. https://nvidia.com/en-us/data-center/products/vera-rack/
17. HPE ProLiant Compute DL394 Gen12 product page. https://www.hpe.com/us/en/compute/hpe-proliant-compute/dl394-gen12.html ; HPE press release, 2026-05. https://www.hpe.com/us/en/newsroom/press-release/2026/05/hpe-introduces-cpu-server-with-nvidia-vera-cpu-purpose-built-for-agentic-ai.html
18. Supermicro ARS-222GL-NR product page and datasheet. https://www.supermicro.com/en/products/system/gpu/2u/ars-222gl-nr
19. Supermicro ARS-122L-NR datasheet. https://www.supermicro.com/en/products/system/datasheet/ars-122l-nr
20. Dell media alert, June 2026 (403 to fetcher). https://www.dell.com/en-us/dt/corporate/newsroom/announcements/detailpage.press-releases~usa~2026~06~dell-ai-factory-with-nvidia-adds-dell-poweredge-servers-with-nvidia-vera-cpus-to-support-agentic-ai-at-scale.htm
21. NVIDIA Groq 3 LPX product page. https://nvidia.com/en-us/data-center/lpx
22. StorageReview, "NVIDIA Groq 3 LPX enters full production…", 2026-08-24. https://storagereview.com/news/nvidia-groq-3-lpx-enters-full-production-3400-tokens-per-second-at-100k-context-256-lp30s-per-rack
23. StorageReview, "NVIDIA GTC DC: Vera RTX PRO Server, Cerebras prefill/decode, Kyber Galaxy, OpenShell", 2026-12-01. https://www.storagereview.com/news/nvidia-gtc-dc-vera-rtx-pro-server-cerebras-prefill-decode-kyber-galaxy-openshell
24. NVIDIA CMX product page. https://www.nvidia.com/en-us/data-center/ai-storage/cmx/
25. NVIDIA technical blog, BlueField-4 inference context memory storage platform. https://developer.nvidia.com/blog/introducing-NVIDIA-bluefield-4-powered-inference-context-memory-storage-platform-for-the-next-frontier-of-ai/
26. ServeTheHome, "NVIDIA BlueField-4 STX server for CMX at OCP 2026", 2026-10-19. https://www.servethehome.com/nvidia-bluefield-4-stx-server-for-cmx-at-ocp-2026/
27. NVIDIA VR NVL72 RA, Networking Hardware. https://docs.nvidia.com/reference-architectures/vera-rubin-nvl72-ai-factory/networking-hardware
28. HPCwire, "Huang shares NVIDIA roadmap…", 2026-03-17. https://www.hpcwire.com/2026/03/17/huang-shares-nvidia-roadmap-showing-more-chips-nvl1152-scale-up-cpo/ ; DCD, "Rubin Ultra NVL576 rack expected to be 600kW". https://datacenterdynamics.com/en/news/nvidias-rubin-ultra-nvl576-rack-expected-to-be-600kw-coming-second-half-of-2027
29. ASUS press release, XA P8N-E2X, 2026-12-01. https://press.asus.com/news/press-releases/asus-xa-p8n-e2x-nvidia-vera-rtx-pro-server-gtc-washington-dc-2026/
30. TechPowerUp reprint of Giga Computing release, 2026-12-01. https://www.techpowerup.com/355398/giga-computing-unveils-new-nvidia-vera-rtx-pro-server-at-nvidia-gtc-d-c ; iThome. https://www.ithome.com.tw/pr/180972
31. NVIDIA RTX PRO AI Factory ERA (overview, components, network logical architecture, appendix). https://docs.nvidia.com/reference-architectures/rtx-pro-ai-factory/
32. NVIDIA Enterprise AI Factory Inference Hub Reference Design. https://docs.nvidia.com/reference-architectures/ai-factory-inference-hub-reference-design/
33. NVIDIA, Building secure agent workspaces with OpenShell RA. https://docs.nvidia.com/reference-architectures/secure-agent-workspace-reference-design/
34. NVIDIA AI-Q Research Agent Blueprint for Enterprise RA, Sizing Guideline. https://docs.nvidia.com/reference-architectures/ai-q-research-agent-blueprint/sizing-guideline
35. NVIDIA Reference Architectures index. https://docs.nvidia.com/reference-architectures/index.html
36. NVIDIA VR NVL72 RA, Overview and Software. https://docs.nvidia.com/reference-architectures/vera-rubin-nvl72-ai-factory/overview ; https://docs.nvidia.com/reference-architectures/vera-rubin-nvl72-ai-factory/software
37. NVIDIA NeMo Agent Toolkit documentation (deprecation notice). https://docs.nvidia.com/nemo/agent-toolkit/latest/index.html
38. ai-dynamo/dynamo README, v1.7.1 2026-12-04. https://github.com/ai-dynamo/dynamo
39. llm-d/llm-d README, v1.0.0 2026-10-20. https://github.com/llm-d/llm-d
40. LMCache README, v0.5.9. https://github.com/LMCache/LMCache
41. Mooncake README, v0.3.14. https://github.com/kvcache-ai/Mooncake

All other per-cell sources (247) are in `data/agentic-stack.yaml` `sources[]`.
