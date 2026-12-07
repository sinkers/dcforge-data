# Cluster bring-up and management tooling: feature map

sd-dc `cluster-ops` research note, 7 December 2026 (sources accessed 6–7 December 2026). General tooling research for the sd-dc toolkit; no project framing, no recommendation.

Data: `data/features.yaml` (capabilities, tools, every cell with value, note and source ids) and `data/sources.yaml` (568 sources: id, title, URL, version or date). Interactive page: `reports/2026-12-07-cluster-tooling-feature-map.html`, built by `scripts/build_feature_map.py`. Cell values: ✓ documented; ◐ documented with limits, add-on, beta, or some vendors or modes only; ✗ a source says it is not supported, or the documented scope excludes it; ? no source found. Every ✓, ◐ and ✗ cell cites at least one source id. Source ids in this note (e.g. `[maas-31]`) resolve in `data/sources.yaml` and in the appendix.

## 1. What the map shows

The map covers 22 tools against 157 capabilities in 20 groups, 3,454 cells in all. 811 are ✓, 513 ◐, 653 ✗ and 1477 ?. Every capability is documented by at least one tool. No tool documents the whole sequence from rack to tenant on OEM 8-GPU HGX servers.

| Finding | Evidence (matrix rows) |
|---|---|
| **Coverage splits by layer.** Bare-metal tools carry discovery, BMC, firmware and imaging. NVIDIA software carries InfiniBand, cable validation, burn-in and GPU fabric. Platform tools carry scheduling, tenancy, portal and metering. | §3 table: tool-cells ✓/◐ per group and layer |
| **Overlap is widest on generic plumbing.** REST API (22 tools), tagging and node groups (21), RBAC (21), self-upgrade (20) and hardware inspection (19). | `api_rest`, `disc_tags_classes`, `sec_rbac`, `lc_self_upgrade`, `disc_hw_inspect` |
| **122 capabilities are documented in two or more layers.** These are the overlaps the cross-layer matrix shows. | HTML cross-layer matrix |
| **14 capabilities have a single documenting tool.** | §4 |
| **The source of truth is a one-tool layer.** NetBox is the only tool with a rack, cable, power and cooling data model. BCM, Mission Control, UFM and Cumulus/NetQ hold partial cable or topology data for their own domain. | `sot_rack_model`, `sot_cables`, `sot_power_model`, `sot_cooling_model` |
| **DPU provisioning is thin.** BFB install: ✓ NICo; ◐ MAAS, GPU / Network Operator, Canonical. DPU managed as its own machine: ✓ MAAS, NICo. | `dpu_*` rows |
| **Cable and topology validation sits in NVIDIA tools.** Ethernet/LLDP: ✓ UFM, Cumulus NVUE / NetQ. IB topology compare: ✓ UFM only. | `net_cable_validation`, `ib_topology_compare` |
| **Leak detection is documented only by NICo, BCM and Mission Control. Billing is ✓ only in BCM (job chargeback), Mission Control and Rafay.** | `gpu_leak_detect`, `por_billing` |
| **Mission Control's ✓ cells hold only on its supported platforms.** Its 2.5 support matrix excludes OEM HGX B200/B300 servers; it supports DGX and NVL72 systems. BCM documents OEM systems certified under NVIDIA AI Enterprise. | `sup_oem_hgx_8gpu`; [mission_control-1] |
| **Unknowns are concentrated, not uniform.** 831 of 2,728 cells in the 124 base rows are ?. Tools whose docs need a login or whose docs are sparse have the most: Rafay, Spectro, Canonical, OpenCHAMI, xCAT. The 33 rows proposed during research were checked only for the proposing group's tools, so they add 646 more ?. | §2 counts |

## 2. Matrix dimensions and cell counts per tool

| Tool | Layer | ✓ | ◐ | ✗ | ? |
|---|---|---|---|---|---|
| Ironic / Bifrost | baremetal | 45 | 28 | 30 | 54 |
| Metal3 | baremetal | 28 | 24 | 25 | 80 |
| MAAS | baremetal | 48 | 27 | 23 | 59 |
| Tinkerbell | baremetal | 23 | 22 | 25 | 87 |
| Foreman | baremetal | 35 | 15 | 20 | 87 |
| xCAT | baremetal | 39 | 23 | 1 | 94 |
| Warewulf 4 | baremetal | 19 | 15 | 44 | 79 |
| Cobbler | baremetal | 20 | 21 | 42 | 74 |
| OpenCHAMI | baremetal | 21 | 19 | 0 | 117 |
| NICo | baremetal | 71 | 27 | 20 | 39 |
| BCM 11 | nvidia | 76 | 29 | 2 | 50 |
| Mission Control | nvidia | 79 | 30 | 4 | 44 |
| UFM | nvidia | 22 | 24 | 71 | 40 |
| Cumulus NVUE / NetQ | nvidia | 29 | 21 | 71 | 36 |
| GPU / Network Operator | nvidia | 21 | 28 | 56 | 52 |
| Rafay | platform | 37 | 22 | 2 | 96 |
| Run:ai / KAI | platform | 33 | 13 | 67 | 44 |
| Slurm / Slinky / Soperator | platform | 33 | 30 | 62 | 32 |
| Spectro Cloud | platform | 37 | 23 | 2 | 95 |
| Canonical | platform | 31 | 26 | 1 | 99 |
| Mirantis | platform | 40 | 30 | 1 | 86 |
| NetBox | sot | 24 | 16 | 84 | 33 |

A high ✗ count usually means a narrow documented scope, not missing features: NetBox, UFM, Cumulus/NetQ and Run:ai cite their scope pages for rows outside their domain.

## 3. Coverage by capability group and layer

Each cell counts the tool-cells that are ✓ or ◐ in that group and layer. Layer sizes: bare metal 10 tools (incl. NICo), NVIDIA 5, platform 6, source of truth 1.

| Group | Rows | Bare metal | NVIDIA | Platform | Source of truth |
|---|---|---|---|---|---|
| Discovery and enrolment | 9 | 57 | 25 | 23 | 2 |
| BMC / Redfish operations | 9 | 52 | 19 | 15 | 1 |
| Firmware and BIOS | 6 | 32 | 15 | 4 | 0 |
| OS imaging and boot methods | 12 | 80 | 19 | 20 | 1 |
| DPU / BlueField | 4 | 8 | 4 | 3 | 0 |
| Network and switch provisioning | 7 | 18 | 24 | 6 | 3 |
| InfiniBand fabric management | 8 | 5 | 13 | 1 | 0 |
| IPAM / DHCP / DNS | 4 | 32 | 11 | 6 | 3 |
| Inventory and source of truth | 10 | 32 | 19 | 1 | 10 |
| Health checks, burn-in and validation | 7 | 12 | 17 | 7 | 0 |
| GPU health and telemetry | 6 | 6 | 19 | 21 | 0 |
| Workload scheduling (Slurm / Kubernetes) | 15 | 8 | 24 | 49 | 0 |
| Multi-tenancy and isolation | 6 | 17 | 9 | 21 | 1 |
| Self-service portal, billing and metering | 6 | 10 | 13 | 22 | 1 |
| HA and scale limits | 5 | 18 | 17 | 19 | 1 |
| APIs, CLI and IaC integration | 8 | 41 | 24 | 26 | 6 |
| Upgrades and lifecycle | 12 | 38 | 22 | 28 | 2 |
| Security, RBAC and SSO | 7 | 35 | 19 | 26 | 3 |
| Observability | 8 | 23 | 28 | 26 | 1 |
| Support, licence and cost | 8 | 46 | 18 | 31 | 5 |

## 4. Capabilities with one documenting tool

| Capability | Tool | Cell | Note | Source |
|---|---|---|---|---|
| IB topology / cable validation against expected | UFM | ✓ | Enterprise: Topology Compare vs master/.topo; NDT plugin vs CSV; CVT | [ufm-19] [ufm-12] [ufm-14] |
| Network boot over InfiniBand ports | Ironic / Bifrost | ◐ | Inspection records IB client-id for network boot (fix in 2026.1) | [ironic-27] |
| SHARP in-network computing reservation management | UFM | ✓ | Enterprise SHARP REST API; auto reservation by PKey (6.24.1/6.26.1) | [ufm-3] [ufm-2] |
| Fabric diagnostic and performance tests (ibdiagnet, periodic fabric health) | UFM | ✓ | Fabric Validation Tests, Periodic IBDiagnet, Periodic Fabric Health APIs; Telemetry performance tests | [ufm-7] [ufm-1] |
| Cooling infrastructure data model (sources, feeds, capacity) | NetBox | ✓ | Cooling sources, feeds, intakes, outflows mirroring power model (4.7.0) | [netbox-1] |
| Staged changes / branching of inventory data | NetBox | ◐ | netbox-branching plugin from NetBox Labs (v1.2.4) | [netbox-31] |
| Agent-based network/device discovery reconciled into inventory | NetBox | ◐ | NetBox Discovery: Orb agent (ICMP/TCP/UDP/SSH) + Diode ingestion; NetBox Labs ecosystem | [netbox-7] [netbox-32] |
| Drain a single failed GPU without draining the whole node | Slurm / Slinky / Soperator | ✓ | Per-GRES drain, DEGRADED state, MaxDrainedTres (26.11) | [slurm-3] |
| Automatic job recovery / requeue after faults | Mission Control | ✓ | AJR for Slurm and Run:ai PyTorch jobs; excludes faulty nodes; not on Vera Rubin | [mission_control-2] [mission_control-1] |
| Kubernetes pod RDMA / SR-IOV secondary networks | GPU / Network Operator | ✓ | Network Operator SR-IOV, RDMA shared device plugin, Multus, NV-IPAM, DRA SR-IOV (tech preview) | [nvo-7] |
| Token-based metering of model inference | Rafay | ✓ | Token Factory token metering | [rafay-1] [rafay-4] |
| Rebootless kernel security patching | Canonical | ✓ | Livepatch in Ubuntu Pro | [canonical-5] |
| UEFI/BMC lockdown while a tenant holds the host | NICo | ✓ | UEFI lockdown during tenancy; in-band BMC access disabled from host | [nico-3] |
| ML anomaly detection / predictive link-failure alerts | UFM | ◐ | Cyber-AI edition only (appliance): link-failure prediction 1-24 h, port anomaly scores | [ufm-17] [ufm-1] |

## 5. Bring-up sequence: which tools document each step

A tool is listed for a step when it is ✓ or ◐ on any capability mapped to that step (`bringup_steps` in `features.yaml`). This is a coverage map, not a choice.

| Step | Mapped capabilities | Tools documenting it |
|---|---|---|
| 1. Design record: racks, devices, ports, cables, IP plan | `sot_rack_model`, `sot_cables`, `sot_device_types`, `ipam_ipam` | Ironic / Bifrost, Metal3, MAAS, Tinkerbell, Foreman, Warewulf 4, OpenCHAMI, NICo, BCM 11, Mission Control, UFM, Cumulus NVUE / NetQ, GPU / Network Operator, Spectro Cloud, Mirantis, NetBox |
| 2. Power and PDU model | `sot_power_model`, `bmc_power_capping` | MAAS, xCAT, Cobbler, OpenCHAMI, NICo, BCM 11, Mission Control, Slurm / Slinky / Soperator, NetBox |
| 3. OOB network and switch ZTP | `net_switch_ztp`, `ipam_dhcp` | Ironic / Bifrost, Metal3, MAAS, Tinkerbell, Foreman, xCAT, Warewulf 4, Cobbler, OpenCHAMI, NICo, BCM 11, Mission Control, UFM, Cumulus NVUE / NetQ, Mirantis |
| 4. BMC discovery, enrolment and credentials | `disc_bmc_scan`, `disc_bulk_enrol`, `bmc_redfish`, `bmc_ipmi`, `bmc_cred_rotation` | Ironic / Bifrost, Metal3, MAAS, Tinkerbell, Foreman, xCAT, Warewulf 4, Cobbler, OpenCHAMI, NICo, BCM 11, Mission Control, UFM, Cumulus NVUE / NetQ, Rafay, Spectro Cloud, Canonical, Mirantis, NetBox |
| 5. Firmware and BIOS baseline | `fw_bmc_bios_update`, `fw_nic_gpu_update`, `fw_bios_settings`, `fw_baseline_compliance` | Ironic / Bifrost, Metal3, MAAS, Tinkerbell, xCAT, OpenCHAMI, NICo, BCM 11, Mission Control, UFM, Cumulus NVUE / NetQ, GPU / Network Operator, Canonical, Mirantis |
| 6. DPU / BlueField provisioning | `dpu_bfb_install`, `dpu_as_machine`, `dpu_mode_switch` | Ironic / Bifrost, MAAS, NICo, BCM 11, Mission Control, GPU / Network Operator, Canonical |
| 7. Fabric configuration (Ethernet and InfiniBand) | `net_switch_config`, `net_spectrumx`, `ib_subnet_manager` | Ironic / Bifrost, xCAT, NICo, BCM 11, Mission Control, UFM, Cumulus NVUE / NetQ, GPU / Network Operator, Mirantis, NetBox |
| 8. Cable and topology validation | `net_cable_validation`, `ib_topology_compare`, `net_fabric_validation` | NICo, BCM 11, Mission Control, UFM, Cumulus NVUE / NetQ, NetBox |
| 9. OS provisioning | `img_diskful`, `img_stateless`, `img_pxe_ipxe`, `img_uefi_http`, `img_virtual_media` | Ironic / Bifrost, Metal3, MAAS, Tinkerbell, Foreman, xCAT, Warewulf 4, Cobbler, OpenCHAMI, NICo, BCM 11, Mission Control, Rafay, Spectro Cloud, Canonical, Mirantis |
| 10. Node validation and burn-in | `bi_dcgm_diag`, `bi_burnin_stress`, `bi_node_health_checks`, `disc_commission_tests` | Ironic / Bifrost, Metal3, MAAS, NICo, BCM 11, Mission Control, UFM, Cumulus NVUE / NetQ, GPU / Network Operator, Rafay, Slurm / Slinky / Soperator, Spectro Cloud, Canonical |
| 11. Cluster validation (multi-node) | `bi_nccl_tests`, `bi_acceptance_report` | NICo, BCM 11, Mission Control, UFM, Slurm / Slinky / Soperator |
| 12. Platform: GPU stack, Slurm, Kubernetes | `gpu_driver_mgmt`, `sch_slurm_deploy`, `sch_k8s_deploy` | Metal3, Tinkerbell, xCAT, OpenCHAMI, BCM 11, Mission Control, GPU / Network Operator, Rafay, Run:ai / KAI, Slurm / Slinky / Soperator, Spectro Cloud, Canonical, Mirantis |
| 13. Observability and health automation | `obs_metrics`, `gpu_metrics`, `ib_telemetry`, `bi_auto_remediation` | Ironic / Bifrost, Metal3, MAAS, Foreman, xCAT, NICo, BCM 11, Mission Control, UFM, Cumulus NVUE / NetQ, GPU / Network Operator, Rafay, Run:ai / KAI, Slurm / Slinky / Soperator, Spectro Cloud, Canonical, Mirantis |
| 14. Tenants: isolation, self-service, metering | `ten_multi_tenant`, `ten_bm_isolation`, `ib_pkey`, `por_self_service`, `por_metering` | Ironic / Bifrost, Metal3, MAAS, Foreman, OpenCHAMI, NICo, BCM 11, Mission Control, UFM, Cumulus NVUE / NetQ, GPU / Network Operator, Rafay, Run:ai / KAI, Slurm / Slinky / Soperator, Spectro Cloud, Canonical, Mirantis, NetBox |

## 6. Selected rows across all 22 tools

Rows that differ most between tools. The full matrices are in the HTML page and `features.yaml`.

| Capability | Ironic / Bifrost | Metal3 | MAAS | Tinkerbell | Foreman | xCAT | Warewulf 4 | Cobbler | OpenCHAMI | NICo | BCM 11 | Mission Control | UFM | Cumulus NVUE / NetQ | GPU / Network Operator | Rafay | Run:ai / KAI | Slurm / Slinky / Soperator | Spectro Cloud | Canonical | Mirantis | NetBox |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| BMC discovery by scanning a subnet (Redfish/IPMI) | ? | ? | ◐ | ? | ? | ✓ | ? | ? | ✓ | ◐ | ? | ? | ✗ | ✗ | ✗ | ? | ✗ | ✗ | ? | ? | ? | ✗ |
| Redfish power and boot control | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✗ | ◐ | ✓ | ✓ | ✓ | ✓ | ✗ | ✗ | ✗ | ✓ | ✗ | ✗ | ◐ | ◐ | ✓ | ✗ |
| BMC and BIOS firmware update | ✓ | ✓ | ◐ | ? | ? | ◐ | ? | ? | ✓ | ✓ | ◐ | ✓ | ✗ | ✗ | ✗ | ? | ✗ | ✗ | ? | ? | ? | ✗ |
| BIOS settings management (apply profile) | ✓ | ✓ | ◐ | ? | ? | ◐ | ? | ? | ? | ◐ | ✓ | ✓ | ✗ | ✗ | ✗ | ? | ✗ | ✗ | ? | ? | ◐ | ✗ |
| UEFI HTTP boot | ✓ | ? | ? | ? | ✓ | ? | ? | ✓ | ? | ◐ | ? | ? | ✗ | ✗ | ✗ | ? | ✗ | ✗ | ? | ? | ? | ✗ |
| Redfish virtual media boot | ✓ | ✓ | ? | ✓ | ◐ | ? | ? | ◐ | ? | ◐ | ? | ? | ✗ | ✗ | ✗ | ? | ✗ | ✗ | ? | ? | ✓ | ✗ |
| Stateless / diskless (RAM or network root) boot | ✓ | ◐ | ✓ | ◐ | ✗ | ✓ | ✓ | ? | ✓ | ✓ | ✓ | ✓ | ✗ | ✗ | ✗ | ? | ✗ | ✗ | ? | ? | ? | ✗ |
| BlueField BFB/OS install | ? | ? | ◐ | ? | ? | ? | ? | ? | ? | ✓ | ? | ? | ✗ | ✗ | ◐ | ? | ✗ | ✗ | ? | ◐ | ? | ✗ |
| DPU managed as its own machine via DPU BMC | ◐ | ? | ✓ | ? | ? | ? | ? | ? | ? | ✓ | ◐ | ◐ | ✗ | ✗ | ✗ | ? | ✗ | ✗ | ? | ? | ? | ✗ |
| Switch ZTP / ONIE NOS install | ? | ? | ◐ | ? | ? | ✓ | ✗ | ✗ | ? | ✗ | ✓ | ✓ | ◐ | ✓ | ✗ | ? | ✗ | ✗ | ? | ? | ? | ✗ |
| Cable / LLDP topology validation against a plan | ? | ? | ? | ? | ? | ? | ✗ | ✗ | ? | ◐ | ◐ | ◐ | ✓ | ✓ | ✗ | ? | ✗ | ✗ | ? | ? | ? | ◐ |
| InfiniBand subnet manager control | ✗ | ✗ | ✗ | ✗ | ✗ | ? | ✗ | ✗ | ? | ✗ | ✓ | ✓ | ✓ | ✗ | ✗ | ? | ✗ | ✗ | ? | ? | ? | ✗ |
| InfiniBand partition (PKey) management | ? | ✗ | ✗ | ✗ | ✗ | ? | ✗ | ✗ | ? | ✓ | ? | ? | ✓ | ✗ | ◐ | ? | ✗ | ✗ | ? | ? | ? | ✗ |
| IB topology / cable validation against expected | ✗ | ✗ | ✗ | ✗ | ✗ | ? | ✗ | ✗ | ? | ? | ? | ? | ✓ | ✗ | ✗ | ? | ✗ | ✗ | ? | ? | ? | ✗ |
| Built-in DHCP server | ◐ | ✓ | ✓ | ✓ | ◐ | ◐ | ◐ | ◐ | ✓ | ✓ | ✓ | ✓ | ✗ | ✓ | ✗ | ? | ✗ | ✗ | ? | ? | ✓ | ✗ |
| Rack/site/location model with U positions | ✗ | ✗ | ✗ | ✗ | ? | ? | ✗ | ✗ | ◐ | ◐ | ✓ | ✓ | ✗ | ✗ | ✗ | ? | ✗ | ✗ | ? | ? | ? | ✓ |
| Cable / port connection model | ◐ | ? | ? | ? | ? | ? | ✗ | ✗ | ? | ? | ◐ | ◐ | ◐ | ◐ | ✗ | ? | ✗ | ✗ | ? | ? | ? | ✓ |
| DCGM diagnostics integration | ? | ? | ? | ? | ✗ | ? | ✗ | ✗ | ? | ✓ | ✓ | ✓ | ✗ | ✗ | ? | ? | ? | ◐ | ? | ? | ? | ✗ |
| NCCL / multi-node collective tests | ? | ? | ? | ? | ✗ | ? | ✗ | ✗ | ? | ◐ | ◐ | ✓ | ✗ | ✗ | ? | ? | ? | ◐ | ? | ? | ? | ✗ |
| Automatic drain/cordon/remediation of failing nodes | ? | ✓ | ? | ? | ? | ? | ✗ | ✗ | ? | ✓ | ✓ | ✓ | ◐ | ✗ | ? | ◐ | ? | ✓ | ? | ? | ? | ✗ |
| Liquid-cooling / leak detection integration | ? | ? | ? | ? | ✗ | ? | ✗ | ✗ | ? | ✓ | ✓ | ✓ | ✗ | ? | ? | ? | ✗ | ✗ | ? | ? | ? | ✗ |
| NVLink / NVSwitch fabric management (NVL72) | ✗ | ✗ | ✗ | ✗ | ✗ | ? | ✗ | ✗ | ? | ✓ | ◐ | ◐ | ◐ | ✓ | ◐ | ◐ | ? | ◐ | ? | ◐ | ◐ | ✗ |
| Deploys/manages Slurm | ✗ | ✗ | ✗ | ✗ | ? | ? | ✗ | ✗ | ◐ | ✗ | ✓ | ✓ | ✗ | ✗ | ✗ | ✓ | ✗ | ✓ | ? | ◐ | ◐ | ✗ |
| Deploys/manages Kubernetes clusters | ✗ | ✓ | ✗ | ✓ | ? | ? | ✗ | ✗ | ? | ✗ | ✓ | ✓ | ✗ | ✗ | ✗ | ✓ | ✗ | ✗ | ✓ | ✓ | ✓ | ✗ |
| Bare-metal tenant isolation (network-level) | ◐ | ? | ? | ? | ? | ? | ✗ | ✗ | ? | ✓ | ? | ◐ | ◐ | ◐ | ◐ | ◐ | ✗ | ✗ | ◐ | ? | ◐ | ✗ |
| Node sanitisation between tenants | ✓ | ◐ | ✓ | ? | ? | ? | ? | ? | ? | ✓ | ? | ? | ✗ | ✗ | ✗ | ? | ✗ | ◐ | ◐ | ? | ◐ | ✗ |
| End-user self-service portal | ◐ | ? | ◐ | ? | ? | ? | ✗ | ✗ | ? | ✗ | ✓ | ✓ | ✗ | ✗ | ✗ | ✓ | ✓ | ✗ | ✓ | ? | ◐ | ✗ |
| Billing / chargeback / invoicing integration | ? | ? | ? | ? | ? | ? | ✗ | ✗ | ? | ? | ✓ | ✓ | ✗ | ✗ | ✗ | ✓ | ? | ? | ◐ | ? | ◐ | ✗ |
| Air-gapped / offline install | ? | ? | ✓ | ? | ? | ? | ? | ? | ? | ? | ✓ | ✓ | ? | ? | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ? |
| Terraform provider | ◐ | ? | ✓ | ? | ◐ | ? | ? | ✓ | ? | ? | ? | ◐ | ? | ? | ? | ✓ | ? | ◐ | ✓ | ✓ | ? | ◐ |
| Ansible collection/modules | ✓ | ? | ✓ | ? | ✓ | ? | ? | ◐ | ◐ | ✓ | ✓ | ✓ | ? | ✓ | ? | ? | ? | ? | ? | ? | ? | ✓ |
| Free to use (no licence fee) at 16-512 nodes | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ✓ | ◐ | ✗ | ✗ | ✗ | ✓ | ✗ | ✓ | ✓ | ✗ | ✓ | ◐ | ✓ |
| Supports OEM 8-GPU HGX (B200/B300) servers | ? | ? | ? | ? | ? | ? | ? | ? | ? | ◐ | ✓ | ✗ | ? | ? | ? | ? | ? | ? | ? | ? | ? | ? |
| Documented Supermicro BMC/server support | ◐ | ◐ | ? | ? | ? | ? | ? | ? | ? | ✓ | ✓ | ◐ | ✗ | ✗ | ? | ◐ | ? | ? | ? | ? | ◐ | ◐ |

## 7. Licence and cost facts per tool

As documented by each tool's licensing or pricing page; "not published" where no figure was found. Reseller prices are labelled as such in the source notes.

| Tool | Licence | Cost model | Sources |
|---|---|---|---|
| Ironic / Bifrost | Apache-2.0 | No licence fee. Commercial support through OpenStack distributions (e.g. Red Hat OpenStack Services on OpenShift 18.0); support prices not published in sources reviewed. | [ironic-1] [ironic-25] [ironic-26] [ironic-27] [ironic-28] [ironic-29] [ironic-39] [ironic-45] |
| Metal3 | Apache-2.0 | No licence fee. Shipped as a component of commercial products such as SUSE Edge; prices not published in sources reviewed. | [metal3-1] [metal3-2] [metal3-3] [metal3-16] [metal3-21] [metal3-22] [metal3-23] [metal3-24] [metal3-29] |
| MAAS | AGPLv3 | No licence fee. Support 'included in an Ubuntu Pro subscription'. ubuntu.com/pricing/infra (accessed 2026-12-06, '$', no currency code): physical server Ubuntu Pro $500/machine/year; with 24/7 infra-only support $1,775; 24/7 full support $3,400; weekday support 50% of 24/7. | [maas-1] [maas-2] [maas-3] [maas-8] [maas-30] [maas-31] [maas-32] [maas-36] |
| Tinkerbell | Apache-2.0 | No licence fee; no commercial offering found. | [tinkerbell-1] [tinkerbell-2] [tinkerbell-6] [tinkerbell-8] [tinkerbell-12] [tinkerbell-17] [tinkerbell-19] [tinkerbell-22] |
| Foreman | GPL-3.0 (Foreman core and main plugins). | No licence fee upstream. Commercial downstreams Red Hat Satellite and ATIX orcharhino exist; prices not checked/published in sources used. | [foreman-1] [foreman-2] [foreman-3] [foreman-14] [foreman-15] [foreman-16] |
| xCAT | EPL-1.0 (Eclipse Public License). | No licence fee. Paid support contracts from IBM per docs; price not published. | [xcat-1] [xcat-2] [xcat-3] [xcat-5] [xcat-7] [xcat-26] |
| Warewulf 4 | BSD-style licence (LBNL / Kurtzer copyright). | No licence fee. CIQ sells Warewulf Pro (downstream with SLA support); price not stated on product page. | [warewulf-1] [warewulf-5] [warewulf-7] [warewulf-11] [warewulf-12] [warewulf-13] |
| Cobbler | GPL-2.0. | No licence fee. No standalone commercial edition found; Cobbler is embedded in Uyuni / SUSE Multi Linux Manager. | [cobbler-1] [cobbler-2] [cobbler-3] [cobbler-14] [cobbler-15] [cobbler-18] |
| OpenCHAMI | MIT (components carry SPDX MIT headers). | No licence fee; no paid edition or price found. Project of LF Projects (Linux Foundation HPC initiative). | [openchami-1] [openchami-2] [openchami-3] [openchami-5] [openchami-8] [openchami-12] |
| NICo | Apache-2.0 | No licence fee (open source). Commercial support terms not published in the docs. | [nico-1] [nico-2] [nico-3] [nico-4] [nico-5] [nico-6] [nico-7] [nico-8] [nico-42] [nico-27] |
| BCM 11 | Proprietary NVIDIA licence (NVIDIA AI Product Agreement). | Free licence: up to 8 accelerators per node, unlimited nodes, 1 year renewable, internal use only, no support, subject to change. Paid: standalone support, NVIDIA AI Enterprise, or Mission Control licences; no prices published (licensing page, 2026-10-07). | [bcm-1] [bcm-2] [bcm-3] [bcm-4] [bcm-5] [bcm-6] |
| Mission Control | Proprietary NVIDIA licence (paid; listed as a BCM licence option). | Not published (contact sales/partners); licence includes BCM, Enterprise Support, Run:ai, UFM, NetQ. | [mission_control-1] [mission_control-2] [mission_control-3] [mission_control-4] [mission_control-12] [bcm-1] |
| UFM | Proprietary NVIDIA licence via NVIDIA Licensing Portal; 60-day Enterprise evaluation. SDK/plugins repo ufm_sdk_3.0 is BSD-3-Clause. | Not published; product page directs to sales (accessed 2026-12-06). | [ufm-1] [ufm-2] [ufm-3] [ufm-4] [ufm-7] [ufm-14] [ufm-15] [ufm-17] [ufm-18] [ufm-21] [ufm-22] |
| Cumulus NVUE / NetQ | Proprietary: Cumulus Linux EULA (perpetual licence per switch for hardware lifetime, support required); NetQ licence agreement. nvidia.nvue Ansible collection listed as GPL-3.0-or-later. | Not published by NVIDIA (contact sales). Third-party reseller (SHI) listing: EUR 2,426.23 per Cumulus licence for a 25G switch (accessed 2026-12-06). | [nn-1] [nn-2] [nn-3] [nn-4] [nn-5] [nn-6] [nn-10] [nn-11] [nn-12] [nn-13] [nn-15] |
| GPU / Network Operator | Apache-2.0 source and Helm charts; container images under NVIDIA Product-Specific Terms for AI Products; GPU driver under NVIDIA licence. | Free to deploy; commercial support through NVIDIA AI Enterprise (price not captured in this research). | [nvo-1] [nvo-2] [nvo-3] [nvo-6] [nvo-7] [nvo-9] [nvo-10] [nvo-12] [nvo-13] |
| Rafay | Proprietary subscription; Terraform provider on GitHub (licence NOASSERTION). | Platform fee plus per GPU/CPU or per node unit fee; volume discounts; running-average node count; true-up forward; Standard support included (US hours); Enterprise 24x7 support +20% of subscription; no list prices published (rafay.co/pricing, 2026-12-06). | [rafay-1] [rafay-2] [rafay-3] [rafay-7] [rafay-9] [rafay-12] |
| Run:ai / KAI | Source Apache-2.0 (dsx-ai-factory/run-ai, KAI Scheduler; KAI is a CNCF Sandbox project); NGC Community Product download under NVIDIA SLA and product terms. | Community Product: no subscription, no NVIDIA support. Enterprise: standalone, via NVIDIA Mission Control, NVIDIA AI Enterprise or cloud marketplaces; prices not published. | [runai-1] [runai-2] [runai-3] [runai-4] [runai-5] |
| Slurm / Slinky / Soperator | Slurm GNU GPL with OpenSSL linking exception; Slinky and Soperator Apache-2.0. | No licence fee. SchedMD commercial support, deployment services and training; Nebius Managed Soperator and Soperator Pro on Nebius; prices not published. | [slurm-3] [slurm-13] [slurm-15] [slurm-16] [slurm-17] [slurm-18] [slurm-20] [slurm-21] |
| Spectro Cloud | Proprietary commercial; CAPI MAAS provider Apache-2.0 and Terraform provider MPL-2.0 are open source. | Contact sales on vendor site. Models: kilo-core-hours (kCh) for virtualised/cloud, per node for edge and bare metal, flat fee per GPU for PaletteAI; no minimum spend; setup charge for self-hosted. Free tier 25 kCh/month after first month. AWS Marketplace 12-month list (USD, accessed 2026-12-06): IaaS K8s Tier 1 0-300 kCh 8,500; Tier 3 1,200-3,000 kCh 70,000; Tier 6 18,000-60,000 kCh 1,000,000. | [spectro-1] [spectro-3] [spectro-5] [spectro-7] [spectro-8] [spectro-11] [spectro-20] [spectro-25] [spectro-22] [spectro-23] |
| Canonical | Canonical K8s GPL-3.0; COS, slurm-charms, Terraform provider for Juju Apache-2.0; Landscape client GPL-2.0; Juju open source; Landscape server licence not stated in sources. | Software free to use. Ubuntu Pro (USD/yr, accessed 2026-12-06): Infra-only server 500; Pro + 24/7 infra support 1,775; Pro + 24/7 full support 3,400; weekday support 50% of 24/7; Landscape add-on 3,099 per VM or 9,470 per physical machine. K8s/OpenStack enterprise support: contact. Pro free for personal use on 5 machines. | [canonical-1] [canonical-4] [canonical-5] [canonical-6] [canonical-7] [canonical-9] [canonical-11] [canonical-14] [canonical-17] [canonical-20] |
| Mirantis | k0rdent (kcm, kof) Apache-2.0; k0rdent Enterprise, k0rdent AI and MOSK commercial. | Not published (no pricing on product page). Support: OpsCare (24x7), OpsCare Plus (fully managed). | [mirantis-1] [mirantis-2] [mirantis-3] [mirantis-6] [mirantis-7] [mirantis-8] [mirantis-11] [mirantis-13] |
| NetBox | Apache-2.0 (Community). NetBox Labs Cloud/Enterprise commercial; Discovery (Orb agent Apache-2.0, Diode), Assurance, Branching plugin from NetBox Labs. | Community free. NetBox Labs Cloud (Starter, Professional, Premium) and Enterprise: Contact Sales, no published prices (accessed 2026-12-06). | [netbox-1] [netbox-2] [netbox-3] [netbox-6] [netbox-8] [netbox-26] |

## 8. Tool profiles

### Ironic / Bifrost

*OpenStack Ironic (standalone and Bifrost)* · layer: baremetal · sources: [ironic-1] [ironic-25] [ironic-26] [ironic-27] [ironic-28] [ironic-29] [ironic-39] [ironic-45]

- **What it is:** OpenStack bare-metal provisioning service (API, conductor, ironic-python-agent ramdisk); runs standalone (Bifrost Ansible installer) or with Nova/Neutron/Keystone.
- **Scope:** Enrol, inspect, clean, configure (BIOS, RAID, firmware), deploy, service and retire physical servers via BMCs. Multi-tenant network isolation needs Neutron and Keystone; full BMaaS needs Nova (partial in standalone).
- **Versions:** Ironic 39.0.0 in OpenStack 2026.2 Hibiscus (Ironic 36.0-39.0 in series); 2026.1 Gazpacho = Ironic 35.0 (SLURP). Six-monthly series. Docs at 39.1.0.dev (2026-12).
- **Vendor / hardware support:** Hardware types redfish, idrac (Dell), ipmi, intel-ipmi; iLO/iLO5, iRMC and SNMP types removed in 2026.2. Lenovo and Supermicro handled via generic redfish/ipmitool quirks. x86_64 and aarch64 deploy ramdisks.
- **Inputs to enrol devices:** Per node: hardware type, BMC address and credentials (driver_info), boot MAC/ports; optional resource class, traits, root device hints; deploy kernel/ramdisk; image source. Bifrost reads a JSON/YAML inventory.
- **APIs:** Microversioned REST API; baremetal CLI; openstacksdk; Ansible openstack.cloud baremetal_* modules; community Terraform provider; oslo.messaging notifications; statsd metrics; ironic-prometheus-exporter.
- **Documented features (20):** Hardware types: redfish, idrac, ipmi, intel-ipmi, fake [ironic-1]; In-band (IPA) and out-of-band (Redfish/iDRAC) inspection with inspection rules and hooks [ironic-3] [ironic-5]; Node auto-discovery [ironic-4]; Automated and manual cleaning incl. disk erase [ironic-9]; Hardware burn-in steps (CPU, memory, disk, network, GPU via gpu-burn) [ironic-10]; Firmware updates (Redfish), BIOS settings, RAID configuration [ironic-6] [ironic-7] [ironic-8]; Deploy interfaces: direct, ramdisk, anaconda, bootc, custom agent; autodetect [ironic-14]; Boot interfaces: PXE, iPXE, HTTP boot, Redfish virtual media, Redfish HTTPS [ironic-13] [ironic-2]; Layer 3 / DHCP-less ramdisk booting [ironic-44]; Serial (socat) and graphical (NoVNC) consoles [ironic-11]; Node multi-tenancy (owner/lessee) and Secure RBAC [ironic-15] [ironic-18]; Neutron-integrated networking incl. VXLAN and trait-based networking (2026.1) [ironic-16] [ironic-27]; Experimental standalone networking service (switch VLAN config without Neutron) [ironic-17]; Node servicing, runbooks and container-based steps [ironic-24] [ironic-23] [ironic-42]; Node health monitoring from BMC and node history [ironic-21] [ironic-22]; Redfish hardware metrics, Prometheus exporter, statsd metrics [ironic-20] [ironic-31] [ironic-32]; Conductor groups and shards for scale-out/site affinity [ironic-19]; Adoption, retirement, rescue, boot from volume, OCI registry images [ironic-48]; Parent/child nodes (parent_node, API 1.83) [ironic-25]; Bifrost: Ansible-based standalone install and batch deploy from inventory [ironic-29] [ironic-30]

### Metal3

*Metal3 (Bare Metal Operator, CAPM3, Ironic on Kubernetes)* · layer: baremetal · sources: [metal3-1] [metal3-2] [metal3-3] [metal3-16] [metal3-21] [metal3-22] [metal3-23] [metal3-24] [metal3-29]

- **What it is:** Kubernetes-native bare-metal management: Bare Metal Operator (BareMetalHost CRDs) driving an embedded Ironic, Cluster API Provider Metal3 (CAPM3), IP Address Manager and Ironic Standalone Operator (IrSO).
- **Scope:** Inspect, configure (firmware settings/updates, RAID), provision, clean and remediate hosts; provision Kubernetes clusters via Cluster API. Exposes a subset of Ironic features.
- **Versions:** BMO v0.14.3 (2026-11-18), v0.15.0-beta.1 (2026-12-02); CAPM3 v1.14.3 (2026-11-19), v1.15.0-beta.1 (2026-12-02); ironic-image v39.0.0 (2026-10-06). CAPM3/IPAM v1.14 and v1.13 supported.
- **Vendor / hardware support:** IPMI (iPXE only), generic Redfish (iPXE or virtual media), Dell iDRAC 8+ (idrac-redfish/idrac-virtualmedia), HPE iLO 5+ via Redfish (no RAID on iLO 5). Supermicro, Lenovo, ZT Systems, Cisco UCS user-reported, not regularly tested. iLO4/iLO5/iRMC drivers removed.
- **Inputs to enrol devices:** BareMetalHost: BMC address URL and credentials Secret, boot MAC, boot method; optional root device hints, RAID, firmware settings, image URL and checksum, userData/networkData Secrets.
- **APIs:** Kubernetes API and CRDs (BareMetalHost, HardwareData, HostFirmwareSettings, HostFirmwareComponents, HostUpdatePolicy, Metal3Machine, Metal3DataTemplate, IPPool); kubectl/clusterctl; CAPM3 Prometheus metrics.
- **Documented features (14):** BareMetalHost lifecycle: inspect, prepare, provision, deprovision [metal3-2]; Fast out-of-band inspection (Redfish, BMO 0.14+) [metal3-6]; Firmware settings (HostFirmwareSettings) and firmware updates (HostFirmwareComponents) [metal3-4] [metal3-5]; Live updates/servicing via HostUpdatePolicy [metal3-13]; Hardware and software RAID [metal3-8]; Automatic UEFI secure boot [metal3-9]; Automated cleaning (metadata mode) [metal3-7]; Live ISO boot [metal3-10]; Pre-provisioning network data for DHCP-less virtual media [metal3-12]; Adopting externally provisioned hosts; detached hosts [metal3-28]; CAPM3: Cluster API provider with remediation, node reuse, data templates, failure domains [metal3-1] [metal3-17] [metal3-31]; IP Address Manager [metal3-19]; Ironic Standalone Operator incl. experimental HA [metal3-27] [metal3-14]; Scaling guidance (up to 3,500 hosts reported) [metal3-15]

### MAAS

*Canonical MAAS* · layer: baremetal · sources: [maas-1] [maas-2] [maas-3] [maas-8] [maas-30] [maas-31] [maas-32] [maas-36]

- **What it is:** Canonical Metal-as-a-Service: region and rack controllers that discover, commission, test and deploy physical servers, LXD VMs and BlueField-3 DPUs.
- **Scope:** Machine lifecycle (enlist, commission, test, deploy, release/erase), DHCP/DNS/IPAM, image management, VM hosts, DPU provisioning (3.7+), experimental ONIE switch NOS provisioning (3.8).
- **Versions:** 3.8.0, first LTS release, Ubuntu 26.04 base (git tag 2026-10-27; announced 2026-11-22, up to 15 years security maintenance). Latest 3.7.x is 3.7.5.
- **Vendor / hardware support:** Power drivers: IPMI, Redfish, Intel AMT, Cisco UCS, HP Moonshot, IBM HMC, OpenBMC, Facebook Wedge, PDUs (APC, Digital Loggers, Eaton, Sentry), LXD, virsh, VMware, Proxmox, Webhook, manual. NVIDIA BlueField-3 via its BMC; BlueField-2 manual. amd64 and arm64.
- **Inputs to enrol devices:** PXE boot on a MAAS-DHCP subnet (auto-enlist) or manual add with power type, BMC address and credentials, PXE MAC, architecture. DPUs: BMC IP and admin credentials, DpuMode, PXE on OOB interface.
- **APIs:** REST API v2 (v3 for newer features e.g. switches), maas CLI, web UI, Terraform provider canonical/maas, Ansible collection, python-libmaas (unofficial), Prometheus metrics.
- **Documented features (17):** Automatic enlistment and commissioning with hardware profiling [maas-4]; Built-in hardware test scripts (storage, memory, CPU, network) [maas-5]; Tags with XPath auto-tagging, zones, resource pools [maas-6]; Deploy to disk or in memory; rescue mode; disk erase on release [maas-7]; Custom images via packer-maas (RHEL, Rocky, SLES, ESXi, Windows) [maas-20]; Storage layouts incl. LVM, bcache, software RAID [maas-24]; DHCP, DNS, IPAM, network discovery, bonds/VLANs/bridges [maas-19] [maas-39] [maas-27]; BlueField-3 DPU provisioning via BMC (3.7) [maas-8] [maas-2]; Host-DPU pair provisioning with Terraform [maas-11]; Experimental ONIE switch NOS provisioning (3.8) [maas-12]; Deployment scripts (3.8) [maas-22]; Hardware sync on deployed machines [maas-21]; HA region/rack controllers [maas-13]; Air-gapped operation [maas-14]; OIDC SSO, ReBAC groups/entitlements, audit logging (3.8) [maas-15] [maas-16] [maas-2]; Vault secrets, TLS, FIPS mode (3.7.4) [maas-25] [maas-2]; Prometheus metrics and Loki logs [maas-17] [maas-18]

### Tinkerbell

*Tinkerbell (Smee, Tink, Rufio, Hook/CaptainOS)* · layer: baremetal · sources: [tinkerbell-1] [tinkerbell-2] [tinkerbell-6] [tinkerbell-8] [tinkerbell-12] [tinkerbell-17] [tinkerbell-19] [tinkerbell-22]

- **What it is:** CNCF bare-metal provisioning engine shipped as one 'tinkerbell' binary and Helm chart: Smee (DHCP/iPXE/TFTP), Tink server/controller/agent (workflow engine), Rufio (BMC controller), Tootles (metadata), Second Star (serial over SSH) and a web UI, on Kubernetes.
- **Scope:** Network (iPXE) or Redfish virtual-media ISO boot into an in-memory OSIE (CaptainOS default, HookOS alternative) that runs container actions to provision disks; BMC power/boot via Rufio; Kubernetes clusters via CAPT.
- **Versions:** v0.26.0 (2026-11-13); v0.25.0 (2026-07-31). Standalone smee and rufio repos archived (merged into tinkerbell/tinkerbell). Hook v0.11.1 (2025-08-07). Mainline builds on every merge.
- **Vendor / hardware support:** Rufio providers: ipmitool, Redfish, Intel AMT, RPC, Home Assistant. Virtual-media ISO boot needs Redfish. OSIE artifacts for x86_64 and aarch64.
- **Inputs to enrol devices:** Hardware CR (MACs, IP/DHCP data, disks, metadata, optional bmcRef); Machine CR (BMC host, port, credentials Secret); Template and Workflow; or auto discovery/enrollment from agent attributes.
- **APIs:** Kubernetes CRDs (Hardware, Template, Workflow, WorkflowRuleSet, Machine, Job, Task); Tink gRPC for agents; EC2-style metadata (Tootles); web UI; Helm chart; CAPT.
- **Documented features (13):** DHCP with host reservation or proxyDHCP; third-party DHCP integration [tinkerbell-1] [tinkerbell-14]; BMC control via Redfish, IPMI, Intel AMT (Rufio Machine/Job/Task) [tinkerbell-6] [tinkerbell-8]; Rufio actions: power, one-time boot device, boot device, virtual media, network boot config, secure boot [tinkerbell-7]; Auto discovery and auto enrollment (WorkflowRuleSets) [tinkerbell-3] [tinkerbell-4]; Out-of-band and in-band hardware inventory incl. GPUs and LLDP (v0.26) [tinkerbell-5] [tinkerbell-2]; Layer 3 provisioning via Redfish virtual-media ISO [tinkerbell-11]; Workflow engine with container actions (image2disk, oci2disk, writefile, cexec, kexec) [tinkerbell-16] [tinkerbell-15]; CaptainOS default OSIE; HookOS alternative [tinkerbell-12] [tinkerbell-17]; Second Star serial over SSH [tinkerbell-9]; Tootles metadata service / cloud-init [tinkerbell-21]; TLS termination for HTTP and gRPC [tinkerbell-13]; Web UI [tinkerbell-20]; Cluster API Provider Tinkerbell [tinkerbell-18]

### Foreman

*The Foreman (with Smart Proxy, Discovery, Remote Execution, Ansible; Katello)* · layer: baremetal · sources: [foreman-1] [foreman-2] [foreman-3] [foreman-14] [foreman-15] [foreman-16]

- **What it is:** Open-source server lifecycle manager: provisioning (PXE/iPXE/UEFI HTTP, boot disk, discovery, image-based, cloud/virt compute resources), configuration management integration, remote execution; Smart Proxies run DHCP/DNS/TFTP/BMC services near hosts. Katello adds content (repo/errata) management.
- **Scope:** Bare-metal and VM provisioning and lifecycle for Linux hosts; no scheduler, fabric or GPU management.
- **Versions:** Foreman 5.0.0 released 2026-09-09 (Foreman and Katello versions unified at 5.0; EL10 container-only via foremanctl); site lists 5.0.1; repo tags 5.0.2 and 5.1.0-rc2.
- **Vendor / hardware support:** Vendor-neutral BMC providers: freeipmi, ipmitool, redfish, shell, ssh. Client platforms AMD/Intel 64-bit and 64-bit ARM; OS: EL 8-10, Fedora, Debian, Ubuntu, SLES/openSUSE, Amazon Linux.
- **Inputs to enrol devices:** Host MAC (or PXE discovery), subnet/domain, host group/OS/partition table, optional BMC interface IP and credentials.
- **APIs:** REST API v2, Hammer CLI, theforeman.foreman Ansible collection, community Terraform provider, webhooks plugin.
- **Documented features (11):** Network boot provisioning: PXE, iPXE, UEFI HTTP boot, Secure Boot via shim [foreman-2]; Boot disk (ISO/USB) provisioning [foreman-2]; Discovery plugin (PXE and PXE-less), discovery rules auto-provisioning to host groups [foreman-2]; LLDP neighbour facts from Discovery image [foreman-9] [foreman-20]; Image-based and compute-resource provisioning (VMware, libvirt, OpenStack, EC2, GCE, Azure, Proxmox, KubeVirt, OpenTofu targets) [foreman-2] [foreman-6]; Smart Proxy BMC: power, boot device, identify, LAN, FRU, sensors via IPMI/Redfish [foreman-3] [foreman-4]; Smart Proxy DHCP (ISC, Kea, MS, libvirt), DNS (nsupdate, dnscmd, libvirt), TFTP, HTTPBoot, Realm [foreman-5]; Host interfaces: physical, bond, VLAN, alias, bridge, BMC [foreman-21]; Remote execution jobs and Ansible roles; Puppet and Salt integration [foreman-19] [foreman-21] [foreman-6]; Katello content management (repositories, content views, errata) [foreman-18]; Organizations and locations, RBAC, LDAP/Kerberos/Keycloak SSO, audit records, webhooks, Prometheus/statsd telemetry [foreman-7] [foreman-8] [foreman-6]

### xCAT

*xCAT 2.x (Extreme Cloud Administration Toolkit)* · layer: baremetal · sources: [xcat-1] [xcat-2] [xcat-3] [xcat-5] [xcat-7] [xcat-26]

- **What it is:** Cluster toolkit for hardware discovery, out-of-band management, diskful/diskless provisioning, parallel commands and hierarchical scale-out via service nodes.
- **Scope:** HPC/cluster bare-metal and virtual machine provisioning and hardware control; also ONIE/Cumulus switch install, Mellanox IB switch and OFED setup, PDUs, NVIDIA CUDA node deploy.
- **Versions:** 2.20.0 released 2026-11-13 (2.19.2 2026-11-04). Maintenance status: a sunset was announced then reversed; the xCAT Consortium (with VersatusHPC) continues updates 'while there is community and user demand', EL10 support coming; Consortium recommends Confluent (Apache-2.0, 4.0.0 2026-10-14) as long-term successor.
- **Vendor / hardware support:** IPMI, Redfish (rpower/rinv/rvitals/rsetboot/reventlog/rspconfig), OpenBMC, IBM FSP/HMC, HPE iLO plugin, Lenovo ASU/ToolsCenter; x86_64, ppc64le, aarch64 (alpha), riscv64.
- **Inputs to enrol devices:** Node definitions (stanza files or tables), BMC IP/credentials, MAC or MTMS/switch port for discovery, osimage.
- **APIs:** CLI (xdsh, rpower, nodeset, etc.), REST API, table/stanza import/export.
- **Documented features (12):** Discovery: manual, MTMS, switch-based (SNMP), sequential [xcat-4] [xcat-15]; bmcdiscover nmap subnet BMC scan, can set new BMC password [xcat-8]; Remote hardware control: rpower, rcons, rinv, rvitals, reventlog, rflash, rspconfig, rbeacon, renergy [xcat-6] [xcat-10]; Diskful, diskless and statelite provisioning; genimage/packimage [xcat-4] [xcat-24]; Hierarchical service nodes and zones [xcat-17]; HA management node configurations [xcat-16]; ONIE install, ZTP and config sync for Cumulus switches [xcat-14]; Mellanox OFED install, IB switch config, UFM host config, IB firmware procedure [xcat-13]; NVIDIA CUDA node deployment and driver update [xcat-12]; PDU management [xcat-20]; Parallel shell/copy (xdsh, pscp), updatenode, rollupdate [xcat-23] [xcat-25]; Policy table, SSL client channel, auditlog [xcat-29]

### Warewulf 4

*Warewulf 4.x* · layer: baremetal · sources: [warewulf-1] [warewulf-5] [warewulf-7] [warewulf-11] [warewulf-12] [warewulf-13]

- **What it is:** Stateless OS provisioning system: nodes PXE/iPXE boot a shared OS image (imported from OCI containers) plus per-node templated overlays.
- **Scope:** Operating system provisioning for Linux clusters (bare metal or VMs); IPMI power/console; optional provision-to-disk (preview).
- **Versions:** v4.7.2 released 2026-11-04 (v4.7.0 added TLS for warewulfd/API, mig overlay).
- **Vendor / hardware support:** Vendor-neutral; BMC via ipmitool with custom templates; 'from ARM to x86'.
- **Inputs to enrol devices:** Node name, IP, MAC (or --discoverable), profile, image, IPMI address/credentials; YAML import.
- **APIs:** wwctl CLI; REST API (off by default, localhost, bcrypt users, optional TLS).
- **Documented features (8):** OCI image import/build/exec; kernels; overlays with templating [warewulf-1]; Node profiles and groups; discoverable nodes; YAML import/export; node ranges [warewulf-1] [warewulf-6]; iPXE (stable) and GRUB (preview); single and two-stage boot [warewulf-2]; Disk provisioning and provision-to-disk (preview, Ignition/sfdisk) [warewulf-4]; IPMI power, SOL console, sensors via ipmitool [warewulf-3]; Secure Boot and TPM attestation (preview) [warewulf-2]; NVIDIA MIG overlay; netplan/NetworkManager/ifcfg network overlays [warewulf-8] [warewulf-9]; REST API with Swagger docs; TLS [warewulf-5] [warewulf-8]

### Cobbler

*Cobbler 3.x/4.x* · layer: baremetal · sources: [cobbler-1] [cobbler-2] [cobbler-3] [cobbler-14] [cobbler-15] [cobbler-18]

- **What it is:** Linux network install server: distros, profiles and systems drive PXE/iPXE/GRUB boot and templated automatic installs; optionally manages DHCP, DNS, TFTP and repo mirrors; power control via fence agents.
- **Scope:** OS deployment (diskful network install) for Linux, plus ESXi and Windows; no scheduler, fabric, GPU or inventory functions.
- **Versions:** v4.0.0 2026-11-27 (built-in CLI removed, now separate Go CLI; Angular web UI separate; SQLite backend; cloud-init autoinstall; Python 3.11+); latest v4.0.3 2026-12-04.
- **Vendor / hardware support:** Vendor-neutral; power types from fence-agents (ipmilan, ipmitool, drac, ilo, bladecenter, lpar, WTI/APC PDUs; fence_redfish available).
- **Inputs to enrol devices:** Distro (imported ISO), profile, system record with MAC/IP/hostname, power type/address/credentials.
- **APIs:** XML-RPC API, HTTP API, Go CLI and cobblerclient library, Terraform/OpenTofu provider, Ansible collection, triggers.
- **Documented features (9):** Distro/profile/system objects with inheritance; template item type (4.0) [cobbler-2]; Automatic installation templates: kickstart, preseed, AutoYaST, Agama, cloud-init, ESXi, Windows [cobbler-13] [cobbler-2]; PXE, iPXE, GRUB (incl. Secure Boot shim/grub), HTTP boot [cobbler-10] [cobbler-7] [cobbler-17]; Managed DHCP (ISC, dnsmasq) and DNS (BIND, dnsmasq) [cobbler-4] [cobbler-5]; Power management via fence agents [cobbler-3]; Repository mirroring [cobbler-19]; buildiso boot media [cobbler-2]; Triggers and modules; scm_track git tracking [cobbler-11] [cobbler-20]; Docker Compose and Helm deployment [cobbler-2] [cobbler-14]

### OpenCHAMI

*OpenCHAMI (Magellan, SMD, BSS/boot-service, cloud-init, CoreSMD, PCS, OPAAL/tokensmith)* · layer: baremetal · sources: [openchami-1] [openchami-2] [openchami-3] [openchami-5] [openchami-8] [openchami-12]

- **What it is:** Composable HPC system-management microservices: Redfish BMC discovery (Magellan), inventory/state (SMD), boot scripts (BSS/boot-service), cloud-init metadata, CoreDHCP/CoreDNS plugins, power control (PCS), console, firmware campaigns, OIDC/JWT auth.
- **Scope:** Discovery, inventory, power, boot and node configuration of HPC clusters; Slurm/OpenHPC covered only as guides.
- **Versions:** Independent component releases: magellan v0.10.0 (2026-12-02), smd v2.20.5 (2026-08-05), bss v1.32.4 (2026-11-06), cloud-init v1.4.15 (2026-11-10), coresmd v0.7.2 (2026-10-26), power-control v2.15.0 (2026-11-30), ochami CLI v0.11.0 (2026-11-04); release RPM v0.2.1 (2026-11-03).
- **Vendor / hardware support:** Redfish BMCs (Magellan, PCS); PDU inventory; Cray EX bootstrap tool; Dell and HPE among listed participants.
- **Inputs to enrol devices:** Static nodes.yaml (BMC and node MAC/IP/xname) or Redfish scan with BMC credentials.
- **APIs:** REST APIs per service (Swagger), ochami CLI, JWT/OIDC auth, Ansible dynamic inventory, experimental Kubernetes operator and MCP.
- **Documented features (9):** Magellan: Redfish scan, inventory collect, firmware update, power, BMC settings, PDU inventory [openchami-4]; SMD: inventory, state, groups and partitions, Redfish endpoint data and events [openchami-5]; BSS/boot-service iPXE boot scripts; SquashFS live root from S3 [openchami-3] [openchami-6]; cloud-init server with group/instance overrides; WireGuard integration [openchami-7] [openchami-16]; CoreDHCP and CoreDNS plugins backed by SMD [openchami-8]; image-build: buildah layered images (base and Ansible layers) to OCI/S3 [openchami-9]; PCS power control; remote-console (conman); firmware-updater campaigns [openchami-10] [openchami-13] [openchami-14]; step-ca/ACME TLS, haproxy gateway, tokensmith JWT, OPAAL OIDC [openchami-3] [openchami-2]; Deployment: Podman quadlets RPM, Helm/kube-deploy, experimental operator [openchami-12]

### NICo

*NVIDIA Infra Controller (NICo)* · layer: baremetal · sources: [nico-1] [nico-2] [nico-3] [nico-4] [nico-5] [nico-6] [nico-7] [nico-8] [nico-42] [nico-27]

- **What it is:** Open-source suite of microservices for site-local, zero-trust bare-metal lifecycle management of hosts with BlueField DPUs (also zero-DPU hosts).
- **Scope:** Hardware discovery, firmware baseline, DPU provisioning, tenant network isolation (Ethernet/IB/NVLink/Spectrum-X), attestation, sanitisation, OS hand-off via iPXE. Excludes OS patching, Slurm/K8s, switch underlay, UFM/NMX-C operation.
- **Versions:** v2.4.0 (2026-12-01), v2.4.1 patch (2026-12-04); monthly minor releases, Current/Maintenance/EOL.
- **Vendor / hardware support:** HCL (2026-11-05): Dell R640-R770, XE9680; HPE DL380 Gen12, DL385 Gen10+ v2; Lenovo SR6xx, SR675 V3, GB300 tray; Supermicro SYS/ARS/SSG; DGX H100; GB200 NVL72; BlueField-2/3 (DOCA 3.2.x); v2.4 adds Vera Rubin NVL72, BlueField-4. GPUs: all current NVIDIA data-centre GPUs.
- **Inputs to enrol devices:** Per host: BMC MAC, chassis serial, BMC username/password (factory default); site-wide credentials; DHCP relay of BMC/OOB networks to nico-dhcp; Kubernetes 1.30+ (3+ nodes), Vault, PostgreSQL, Temporal, cert-manager; UFM/NMX-C for IB/NVLink.
- **APIs:** REST (NICo REST, OpenAPI, JWT), gRPC Core API (mTLS), nicocli and nico-admin-cli, Ansible collection, MCP server, Prometheus/OpenTelemetry.
- **Documented features (21):** Redfish auto-discovery and DPU/host pairing via LLDP and serial [nico-3]; Expected inventory of machines, racks, rack groups, switches, power shelves [nico-9]; SKU validation of hardware components [nico-14]; Machine validation framework (Scout) with DCGM, CPU, memory, storage tests [nico-13]; Desired-state firmware management for host and DPU NIC components [nico-11] [nico-12]; Measured boot / TPM attestation [nico-15]; BlueField DPU OS, firmware and HBN lifecycle; DPU extension services; DPF integration [nico-20] [nico-21]; VPCs, VPC peering, routing profiles, network security groups on DPUs [nico-44] [nico-43]; InfiniBand P_Key partitioning via UFM [nico-22]; NVLink domain management and partitioning via NMX-C [nico-41]; Spectrum-X partitioning [nico-3]; Tenant management with provider/tenant roles, Keycloak/OIDC [nico-29] [nico-48]; Secure erase and tenant sanitisation [nico-19]; Built-in DHCP, authoritative/recursive DNS, IP pools [nico-2] [nico-25] [nico-26]; SSH serial console service [nico-30]; Rack-level administration and NICo Flow operation rules/schedules [nico-47]; Leak detection integration with BMS (DSX Exchange MQTT) [nico-40]; Max-P/Max-Q domain power provisioning [nico-3]; Repair workflows [nico-57]; Prometheus metrics, Loki logs, OpenTelemetry traces [nico-34] [nico-36] [nico-54]; Admin CLI, REST CLI, Ansible collection, MCP server [nico-37] [nico-38] [nico-51]

### BCM 11

*NVIDIA Base Command Manager 11* · layer: nvidia · sources: [bcm-1] [bcm-2] [bcm-3] [bcm-4] [bcm-5] [bcm-6]

- **What it is:** Cluster management software (formerly Bright Cluster Manager): head-node based provisioning, monitoring, workload manager and Kubernetes deployment.
- **Scope:** Node provisioning (diskful/diskless images), BMC/power, BIOS/firmware (Redfish), network and switch setup (Cumulus), IB subnet manager, monitoring/health checks, Slurm/LSF and Kubernetes setup, user management, accounting/chargeback, HA, edge and cloud bursting.
- **Versions:** BCM 11 GA 2025-06-11; latest 11.34.1 (2026-11-16). Majors every 12-18 months, 5 years support plus 2 extended.
- **Vendor / hardware support:** Compute: ASUS, Atos, Cisco, Dell EMC, Fujitsu, HPE, IBM, Lenovo, NVIDIA DGX, Oracle, Supermicro; BMC: iLO, iDRAC, IPMI, CIMC, Redfish; x86-64 and ARMv8; DGX OS 8 (B300, B200). OEM hardware certified by NVIDIA AI Enterprise.
- **Inputs to enrol devices:** Head node(s) installed from ISO or add-on; nodes PXE boot on internal network; node identity by MAC or switch port; BMC credentials and network; licence file.
- **APIs:** cmsh CLI, Base View GUI, CMDaemon REST API, JSON API, Python API, Ansible collection, Kubernetes Cluster API provider, Prometheus exporter.
- **Documented features (21):** Software image provisioning: diskful, diskless, semi-diskless [bcm-10] [bcm-8]; Power control via IPMI, iLO, DRAC, Redfish, PDUs [bcm-9]; BIOS management via Redfish JSON templates; firmware update via CMDaemon [bcm-17]; Serial-over-LAN and conman [bcm-17]; Cumulus switch ZTP and port-based node identification [bcm-8]; InfiniBand subnet manager, UFM and NetQ integration [bcm-8]; Rack, chassis, PDU, CDU and power-shelf modelling [bcm-8] [bcm-9]; Monitoring: metrics, health checks, triggers, actions; Prometheus export [bcm-14] [bcm-20] [bcm-4]; GPU settings, MIG, DCGM health checks, XID metrics [bcm-8] [bcm-20]; Leak detection [bcm-8]; Burn-in tests [bcm-23]; Slurm/LSF setup with Pyxis/Enroot, topology, fairshare, power profiles [bcm-12]; Kubernetes setup with operators (GPU/Network Operator, Run:ai), air-gapped install [bcm-27] [bcm-28] [bcm-30]; Job accounting and chargeback [bcm-15] [bcm-16]; User portal and Jupyter [bcm-35] [bcm-36]; Head-node HA [bcm-18]; BCM Edge multi-site [bcm-34]; Cloud bursting (AWS, Azure, OCI, GCP) [bcm-42]; LDAP/Keycloak, profiles, audit log [bcm-11] [bcm-22]; NVLink SDN partitioning, rack management, PRS (Mission Control chapter) [bcm-37] [bcm-38] [bcm-39]; SSH MFA, PCI VPD, Topograph 4 (11.34.0) [bcm-4]

### Mission Control

*NVIDIA Mission Control 2.5* · layer: nvidia · sources: [mission_control-1] [mission_control-2] [mission_control-3] [mission_control-4] [mission_control-12] [bcm-1]

- **What it is:** Integrated AI-factory operations stack: BCM 11 plus Slurm, Run:ai, Autonomous Resiliency Engine (hardware and job recovery), observability stack, NetQ, UFM, LaunchPad.
- **Scope:** Provisioning and rack management (via BCM), workload orchestration (Slurm, Run:ai), baseline testing, break/fix and firmware workflows (AHR), job recovery (AJR), Grafana/Prometheus/Loki observability, NVLink management, leak detection, power profiles.
- **Versions:** 2.5.0 (release notes last updated 2026-11-30); bundles BCM 11.34.0, Run:ai 2.26, NetQ 5.2.1, AJR 1.7.0, AHR 29.2.31; DPS 0.9.0 and Minerva 1.0.1 beta by scoped engagement.
- **Vendor / hardware support:** DGX B200, DGX B300, DGX and OEM GB200/GB300 NVL72, Vera Rubin NVL72 (early access). OEM HGX B200/B300 NOT supported. Run:ai not on Vera Rubin; NetQ only GB200/GB300 NVL72; DGX B300 dashboards beta.
- **Inputs to enrol devices:** BCM 11 cluster with networks, switches, control-plane nodes up; HA head nodes; 10-node control plane (x86 for B200/B300); NVL72 racks with NMX-C/T; shared storage; BCM licence with Mission Control enabled; deployment planning checklist.
- **APIs:** BCM cmsh/REST/JSON/Python APIs; Run:ai REST APIs and MCP server; AHR runbooks via CLI/API; Grafana/Prometheus.
- **Documented features (14):** Bundled Base Command Manager 11 for provisioning and cluster management [mission_control-1] [mission_control-13]; Slurm and Run:ai workload management [mission_control-1] [mission_control-2]; Autonomous hardware recovery: baseline testing (SUT/MUT), firmware checks and upgrades, break/fix, post-RMA, alarms [mission_control-5]; Autonomous job recovery with Slurm and Run:ai PyTorch jobs [mission_control-2]; Observability stack: Prometheus, Loki, Alloy, Grafana dashboards [mission_control-1] [mission_control-6]; NetQ NVLink management (NVL72) [mission_control-1]; NVLink partition management [mission_control-8]; Leak detection and response [mission_control-7]; BMC event log and SOL via BCM cmsh [mission_control-14]; Workload power profiles; Power Reservation Steering; DPS (beta) [mission_control-2]; Air-gapped installation [mission_control-9]; Keycloak SSO, OpenBao secrets [mission_control-2] [mission_control-10]; Run:ai MCP server (read-only) [mission_control-2]; Minerva AIOps fabric telemetry (beta) [mission_control-2]

### UFM

*NVIDIA UFM (Telemetry / Enterprise / Cyber-AI) + UFM Cable Validation Tool* · layer: nvidia · sources: [ufm-1] [ufm-2] [ufm-3] [ufm-4] [ufm-7] [ufm-14] [ufm-15] [ufm-17] [ufm-18] [ufm-21] [ufm-22]

- **What it is:** NVIDIA Unified Fabric Manager: InfiniBand fabric management platform in three tiered editions (Telemetry, Enterprise, Cyber-AI), plus the standalone Cable Validation Tool (CVT).
- **Scope:** Telemetry: switch/adapter/cable telemetry, validation and performance tests, streaming. Enterprise adds discovery, provisioning, SM/PKey/SHARP control, switch upgrades, Slurm/LSF integration, REST API, web UI. Cyber-AI adds AI anomaly detection and link-failure prediction (1-24 h). CVT validates physical links (IB, Ethernet, NVLink) against a topology file.
- **Versions:** UFM Enterprise 6.26.1 (docs updated 2026-08-27); 6.24.1 (2026-09-22); LTS line 6.23.11 (2025 LTS U1). UFM Telemetry docs 1.25.1. Cyber-AI docs 2.14.1. CVT releases up to 2.1.1. Appliance Gen 3.5 (XDR / XDR DC, e.g. MUA970D), appliance software 2.4.x.
- **Vendor / hardware support:** NVIDIA Quantum InfiniBand switches incl. Quantum-3 XDR (Q3401-RD, MQM9701), XDR routers, ConnectX HCAs; NVLink domains via NMX (NVLink plugin). Runs on Linux (Ubuntu 26.04 added in 6.26.1), Docker, Kubernetes (Helm, 6.24.1) or appliance. Cyber-AI appliance only.
- **Inputs to enrol devices:** Fabric discovered in-band via subnet manager; switch management credentials for managed switches; optional UFM Host Agent on servers; topology (.topo/NDT CSV/P2P/DOT) files for compare/CVT; licence file.
- **APIs:** REST API (UFM Enterprise REST API Guide: monitoring, actions, PKeys, telemetry, topology compare, SM config, SHARP, users, tokens); plugin REST APIs; Telemetry Prometheus/CSV HTTP endpoint and Fluent forward; gNMI plugin; CVT REST API.
- **Documented features (18):** Telemetry: switch, adapter and cable telemetry; network validation and performance tests; streaming (Telemetry edition) [ufm-1]; Enterprise: automated discovery, provisioning, congestion tracking, global software updates, Slurm/LSF integration, REST, web UI [ufm-1]; Cyber-AI: anomaly detection, link-failure prediction 1-24 h ahead, per-PKey tenant congestion alerts (appliance only) [ufm-1] [ufm-17]; OpenSM subnet manager control, SM config API, OpenSM static topology config [ufm-3] [ufm-7]; PKey management API; Slurm prolog/epilog PKey-only workflow (6.26.1) [ufm-20] [ufm-11] [ufm-2]; NVIDIA SHARP reservation management incl. auto reservation by PKey [ufm-3] [ufm-2]; Topology Compare, NDT plugin compare and Subnet Merger for boundary ports [ufm-19] [ufm-12]; Switch/host software and firmware upgrade, transceiver firmware burn/activate, port enable/disable, system dump [ufm-8]; Unhealthy ports/devices APIs; mark device unhealthy (isolate/no_discover) [ufm-7] [ufm-8]; High availability incl. redundant management network with secondary VIP (6.26.1) and UFM-Infra active-active (6.24.1) [ufm-2] [ufm-3]; Multi-Subnet UFM; XDR router discovery and ISSU across subnets [ufm-4] [ufm-2] [ufm-3]; Clustered telemetry across nodes; UFM on Kubernetes via Helm (6.24.1) [ufm-3]; Plugins: REST-RDMA, NDT, TFS/EFS fluent streaming, Bright integration, SNMP, PMC, gNMI telemetry, UTM, KPI, IB Link Resiliency, ClusterMinder, Log Streamer, NVLink, USD, Grafana events [ufm-6]; NVLink plugin: monitor multiple NVLink domains via NMX aggregator [ufm-13]; Auth: basic, session, LDAP, Kerberos, Azure AD, tokens, client certs, proxy, TACACS+; four roles [ufm-10] [ufm-9]; Versions Manager: multiple full backups and restore [ufm-3]; CVT: collector + agents, LLDP neighbour checks, BER/flapping/power anomalies, CSV reports, REST [ufm-14]; Telemetry Prometheus endpoint, CSV/JSON, Fluent Bit export, custom labels from metadata file [ufm-15] [ufm-16]

### Cumulus NVUE / NetQ

*NVIDIA Cumulus Linux 5.x (NVUE, ZTP) + NetQ 5.x* · layer: nvidia · sources: [nn-1] [nn-2] [nn-3] [nn-4] [nn-5] [nn-6] [nn-10] [nn-11] [nn-12] [nn-13] [nn-15]

- **What it is:** Cumulus Linux: Debian-based network OS for NVIDIA Spectrum Ethernet switches, configured through the NVUE object model (CLI and REST API), installed via ONIE and ZTP. NetQ: network operations/telemetry, validation and switch lifecycle tool; also NVLink switch management.
- **Scope:** Cumulus: switch configuration (L2/L3, EVPN/VXLAN, VRF, RoCE/QoS, adaptive routing), DHCP server/relay, PTM cabling checks, AAA, OTEL/gNMI telemetry. NetQ: inventory, monitoring, validations, events, flow analysis, Cumulus upgrades via LCM, cable validation launch, NVLink bring-up/partitions/NVOS upgrades.
- **Versions:** Cumulus Linux 5.19.0 (LTS, latest listed); 5.16.x validated in Spectrum-X RA. NetQ 5.3.0 (in-place upgrade from 5.1/5.2); NetQ 5.1 validated in Spectrum-X RA 2.1.
- **Vendor / hardware support:** NVIDIA Spectrum Ethernet switches (Spectrum-X; Spectrum-6 packet trimming in 5.19). NetQ agents on Cumulus 5.11-5.18 and Ubuntu 22.04/24.04 hosts; NIC and DPU agents; NVLink switches (NVOS) in scale cluster.
- **Inputs to enrol devices:** Cumulus: ONIE + DHCP (ZTP script/option) or USB; NVUE startup.yaml. NetQ: on-prem VM(s) (single 16 vCPU/64 GB; scale cluster 48 vCPU/512 GB/3.2 TB per node), switch IP range/credentials for LCM discovery, NetQ agents on switches/hosts.
- **APIs:** NVUE REST API and nv CLI; NetQ CLI and REST API; NetQ NVLink REST API (Swagger); gNMI and OpenTelemetry export from switches; Ansible collection nvidia.nvue.
- **Documented features (15):** Cumulus ONIE image install and Zero Touch Provisioning [nn-2]; NVUE object model, CLI, snippets and REST API (HTTP compression, set/unset in one patch, 5.16) [nn-2] [nn-3]; EVPN/VXLAN, VRFs, BGP (PIC, conditional disaggregation), BFD offload, L3 VXLAN device mode GA (5.19) [nn-3] [nn-1]; RoCE QoS, PFC watchdog, adaptive routing, packet trimming (Spectrum-6), step time estimation for AI training (5.19) [nn-2] [nn-3] [nn-1]; Prescriptive Topology Manager (LLDP vs topology) and LLDP [nn-2]; DHCP server and VRF-aware relay; PTP, SyncE [nn-2] [nn-3]; AAA: LDAP, TACACS, RADIUS; FIPS mode (5.16); beta RBAC allow-lists (5.19) [nn-2] [nn-3] [nn-1]; Telemetry: high-frequency telemetry, OpenTelemetry export, gNMI streaming, microburst histograms [nn-2] [nn-3] [nn-1]; NetQ validations: adaptive routing, BGP, Cumulus version, EVPN, interface, MTU, MLAG, NTP, RoCE, sensors, topology, VLAN [nn-8]; NetQ LCM: switch discovery, Cumulus upgrade, NetQ agent install, credentials/profiles, network snapshots [nn-7]; NetQ monitoring: BGP, digital optics, DPUs, ECMP, EVPN, hosts, NICs, PTP, RoCE, topology; WJH events; flow analysis [nn-5]; NetQ NVLink management: bring-up, partitions, NVOS/firmware upgrade, KPIs, Prometheus, licences [nn-5] [nn-4]; NetQ deployment tiers: single (40 switches), HA cluster (100), scale cluster (500-2,000 switches; >5 nodes beta) [nn-6]; NetQ launches the Cable Validation Tool (port 8251) [nn-9]; NetQ disaster recovery via NFS backup/restore [nn-5] [nn-4]

### GPU / Network Operator

*NVIDIA GPU Operator + Network Operator + DRA Driver + DCGM/dcgm-exporter* · layer: nvidia · sources: [nvo-1] [nvo-2] [nvo-3] [nvo-6] [nvo-7] [nvo-9] [nvo-10] [nvo-12] [nvo-13]

- **What it is:** Kubernetes operators that install and manage the NVIDIA host software stack on existing Kubernetes nodes: GPU Operator (drivers, toolkit, device plugin, GFD, DCGM, DCGM Exporter, MIG Manager, validator), Network Operator (DOCA-OFED, SR-IOV, RDMA, Multus, NV-IPAM, IB-Kubernetes, NIC Configuration Operator, Spectrum-X Operator, DOCA Telemetry), DRA Driver for NVIDIA GPUs (GPUs and ComputeDomains).
- **Scope:** Node-level GPU and NIC software lifecycle inside Kubernetes; does not install OS, Kubernetes, switches or BMC/BIOS.
- **Versions:** GPU Operator v26.7.3 (2026-11-17; DCGM 4.7.0, DCGM Exporter 4.9.0); Network Operator v26.10.0 (2026-11-17, docs 2026-11-22; 26.10.1-rc.2 2026-12-02); DRA driver v0.5.1 (2026-10-12); dcgm-exporter 4.10.0 (2026-11-30).
- **Vendor / hardware support:** Discrete NVIDIA data-centre GPUs incl. HGX B300, B200, HGX GB300 NVL72 (ARM); ConnectX-7/8/9, BlueField-3 SuperNIC. Ubuntu 22.04/24.04/26.04, RHEL 8-10, Rocky, RHCOS; Kubernetes 1.33-1.37; containerd 2.x, CRI-O.
- **Inputs to enrol devices:** Running Kubernetes cluster with GPU/NIC nodes; Helm values/ClusterPolicy and NicClusterPolicy; registry access or air-gapped mirror; NIC firmware sources for NIC Config Operator; Kubernetes 1.34.2+ for DRA workflow in 26.7.0.
- **APIs:** Kubernetes CRDs (ClusterPolicy, NVIDIADriver, NicClusterPolicy, NicConfigurationTemplate, NicFirmwareSource/Template, SpectrumXRailPoolConfig, ComputeDomain, DRA ResourceClaims); Prometheus metrics from DCGM Exporter and upgrade controller.
- **Documented features (10):** GPU Operator: driver containers (precompiled option), Container Toolkit, device plugin, GFD, DCGM, DCGM Exporter, MIG Manager, validator, GDS/GDRCopy [nvo-2] [nvo-5]; GPU Operator: rolling driver upgrade controller with cordon/evict/validate/uncordon states [nvo-4]; GPU Operator: MIG, time-slicing, vGPU, KubeVirt passthrough, Kata and Confidential Containers, CDI/NRI [nvo-5]; GPU Operator: air-gapped and HTTP-proxy installs; EKS/AKS/GKE/OpenShift [nvo-5]; Network Operator: DOCA-OFED, SR-IOV Network Operator, RDMA shared device plugin, Multus (thick), NV-IPAM, IB-Kubernetes PKeys, OVS-CNI, RDMA CNI [nvo-7]; Network Operator: Spectrum-X Operator; RA2.4/RA3.1 NIC tuning; Kubernetes Launch Kit [nvo-7] [nvo-8]; NIC Configuration Operator: NIC firmware parameters, RoCE/GPUDirect tuning, NIC FW/BFB update via Maintenance Operator [nvo-9]; DOCA Telemetry Service and Maintenance Operator deployed by Network Operator [nvo-7]; DRA driver: ComputeDomains for multi-node NVLink (IMEX), host-managed IMEX, passthrough on Grace/Blackwell, multi-user MPS [nvo-10] [nvo-11]; DCGM Exporter: Prometheus GPU metrics incl. XID, row remap, NVLink throughput; Grafana dashboard [nvo-12]

### Rafay

*Rafay Platform (GPU PaaS)* · layer: platform · sources: [rafay-1] [rafay-2] [rafay-3] [rafay-7] [rafay-9] [rafay-12]

- **What it is:** Commercial platform for GPU clouds and enterprises to offer self-service GPU services (bare metal, VMs, K8s, Slurm, notebooks, inference) with SKUs, metering and billing.
- **Scope:** Control plane over K8s clusters (Rafay MKS or other distros) and bare-metal servers; bare-metal lifecycle via NVIDIA NICo integration (Mar 2026); Slurm via Slinky.
- **Versions:** Rafay MKS 3.1 validated with GPU Operator v26.3.1 (June 2026); Terraform provider v1.1.70 (2026-12-01). Controller release notes behind docs login.
- **Vendor / hardware support:** NVIDIA GPUs (MIG on A100/H100); out-of-band via IPMI, Redfish, HPE iLO, Dell iDRAC; NVIDIA validation on Supermicro SYS-221GE-NR with H100 NVL.
- **Inputs to enrol devices:** Servers onboarded once and turned into SKUs; BMC access (IPMI/Redfish/iLO/iDRAC); K8s clusters or bare metal; IdP for SAML SSO.
- **APIs:** Web console, RCTL CLI, REST API, Terraform provider, GitOps workflows.
- **Documented features (14):** Bare metal GPUs as a service with tenant VPCs/VRFs and web serial console [rafay-3]; GPU/CPU virtual machines as metered service [rafay-4]; Kubernetes cluster and namespace self-service (MKS) [rafay-4] [rafay-7]; Slurm-as-a-service via Slinky on shared K8s, per-tenant namespace [rafay-5]; Jupyter notebooks, AI workbenches, serverless pods [rafay-4]; Inference endpoints, Token Factory (token-metered inference), NIM marketplace [rafay-4] [rafay-1]; SKU Studio / PaaS Studio: GPU sharing modes (passthrough, MIG, time-slicing) per SKU [rafay-6] [rafay-8]; Metering, chargeback groups, invoicing, billing export [rafay-1] [rafay-6]; White-labelled self-service portal and developer hub [rafay-1]; NVIDIA NICo integration for bare-metal discovery, validation, imaging [rafay-9]; Air-gapped self-hosted controller (~30 GB package) [rafay-10]; SAML 2.0 SSO, hierarchical RBAC, audit trail [rafay-11] [rafay-13]; Storage integration with DDN, Weka, VAST mounted at provisioning [rafay-3]; Rafay Observability with AI incident triage and automated fixes [rafay-3]

### Run:ai / KAI

*NVIDIA Run:ai (incl. Community Product and KAI Scheduler)* · layer: platform · sources: [runai-1] [runai-2] [runai-3] [runai-4] [runai-5]

- **What it is:** Kubernetes AI workload and GPU orchestration platform: control plane plus per-cluster services, KAI Scheduler, GPU fractioning, quotas, multi-cluster management.
- **Scope:** Runs on existing Kubernetes/OpenShift; does not provision K8s, OS or hardware. Same codebase in open-source Community Product (Oct 2026) and NVIDIA-supported editions; cells apply to both unless noted.
- **Versions:** Run:ai 3.0.26 (2026-11-16, GitHub); docs v3.0; KAI Scheduler v0.19.1 (2026-12-01); open-sourced 2026-10-13.
- **Vendor / hardware support:** Any data-centre GPU supported by GPU Operator 25.10-26.7.1; x86 and arm64; vGPU not supported; K8s 1.35-1.37, OpenShift 4.20-4.22; partner distros incl. Rafay, Mirantis k0rdent, Spectro Cloud, vCluster.
- **Inputs to enrol devices:** A Kubernetes/OpenShift cluster with GPU Operator, Prometheus, ingress; PostgreSQL (built-in or external); node labels for node pools and topology; IdP for SSO.
- **APIs:** REST API, runai CLI v2, web UI, CRDs, MCP server, runapy Python client (unofficial).
- **Documented features (14):** KAI Scheduler: gang scheduling, fair share (time-based), quotas, topology-aware bin-packing, DRA [runai-1] [runai-5]; GPU Fractioning Operator using CUDA 13.4 native fractions with hard memory limits [runai-1]; KAI Resource Management: departments/projects, hierarchical quotas, node pools [runai-1]; Workload Map Go library for workload types (PyTorchJob, RayCluster, KServe) [runai-1]; Multi-cluster control plane with web UI, CLI, REST [runai-2]; Workspaces, training, distributed training, inference workloads [runai-2]; Policies, assets, data volumes, catalog (NGC, Helm, Hugging Face) [runai-4]; Audit service, notifications to email/Slack [runai-4]; CSV consumption reports [runai-10]; Network topology-aware scheduling per node pool [runai-7]; Idle/time-limit workload termination (runtime-rules) [runai-4]; MCP server for AI assistants [runai-4]; Installer with preflight, dry-run and airgap modes [runai-4]; Model Streamer (related open-source project) [runai-1]

### Slurm / Slinky / Soperator

*Slurm (25.11/26.05/26.11) with Slinky slurm-operator and Nebius Soperator* · layer: platform · sources: [slurm-3] [slurm-13] [slurm-15] [slurm-16] [slurm-17] [slurm-18] [slurm-20] [slurm-21]

- **What it is:** Open-source HPC/AI workload manager (SchedMD, now part of NVIDIA), plus two K8s operators: Slinky slurm-operator (SchedMD) and Soperator (Nebius).
- **Scope:** Job scheduling, accounting, topology, GRES/GPU management. Slinky and Soperator deploy and run Slurm on Kubernetes. No hardware, OS or network provisioning.
- **Versions:** Slurm 26.11.0 tagged 2026-11-24; 26.05.6 (2026-11-10); 25.11.0 (2025-11-06). Slinky slurm-operator v1.3.0 (2026-11-19, K8s 1.35-1.37, min Slurm 25.11). Soperator 4.1.18 (2026-11-05, Slurm 26.05.6-nebius-1).
- **Vendor / hardware support:** Linux on x86_64, arm64, ppc64 (Debian, RHEL 8-10, SLES 15, Ubuntu 20.04-26.04); NVIDIA GPUs via NVML, IMEX plugin for NVLink domains; Soperator GPU-only clusters, Ubuntu 24.04; GB300 on Soperator roadmap.
- **Inputs to enrol devices:** slurm.conf/gres.conf/topology.yaml node definitions; MySQL/MariaDB for slurmdbd; for operators: a K8s cluster with GPU Operator, RWX storage, Helm, SlurmCluster or NodeSet CRs.
- **APIs:** CLI (sbatch, srun, scontrol, sacctmgr), slurmrestd REST (v0.0.46), OpenMetrics endpoint, CRDs (Slinky, Soperator), Lua/plugins.
- **Documented features (13):** Slurm: expedited requeue on node failure (25.11) [slurm-1]; Slurm: OpenMetrics export from slurmctld (25.11), GPU allocation stats (26.05) [slurm-1] [slurm-2]; Slurm: switch/nvidia_imex IMEX channels, topology/block segments (25.11) [slurm-1]; Slurm: topology/ring and torus3d, REST partition CRUD, dynamic memory resizing (26.05) [slurm-2]; Slurm: per-GRES drain and DEGRADED node state, switch/lua, job KV metadata (26.11) [slurm-3]; Slurm: GRES GPU/MPS/MIG/Sharding [slurm-4]; Slurm: federation, backup controller HA, power save [slurm-11] [slurm-12] [slurm-7]; Slurm: energy accounting (IPMI, Lenovo XCC, GPU, RAPL), IB OFED counters [slurm-10]; Slinky: Controller/NodeSet/LoginSet CRDs, HA controller, scale-to-zero, hybrid clusters [slurm-18]; Slinky: slurm-bridge (Slurm as K8s scheduler), slurm-exporter [slurm-19]; Soperator: SlurmCluster CRD, shared root jail, SSSD, Tailscale, Pyxis/Enroot [slurm-20]; Soperator: passive and active health checks (dcgmi diag r3, nccl-tests) with auto drain/replace [slurm-22] [slurm-23] [slurm-25]; Soperator: InfiniBand/NVLink topology.yaml from node labels [slurm-24]

### Spectro Cloud

*Spectro Cloud Palette and PaletteAI* · layer: platform · sources: [spectro-1] [spectro-3] [spectro-5] [spectro-7] [spectro-8] [spectro-11] [spectro-20] [spectro-25] [spectro-22] [spectro-23]

- **What it is:** Commercial Kubernetes management platform (Palette) using Cluster API and layered cluster profiles; PaletteAI adds a self-service AI/ML layer (tenants, projects, compute pools, GPU quotas, app/model catalogue) on top of Palette.
- **Scope:** Cluster lifecycle for clouds, VMware, bare metal via Canonical MAAS (PCG + CAPI MAAS provider), and Edge (Kairos immutable OS); VMs via VMO/KubeVirt; PaletteAI for AI apps, inference and AI VMs. Hardware provisioning itself is delegated to MAAS.
- **Versions:** Palette 4.10.48 (2026-11-26); PaletteAI 1.4.3 (2026-11-06); Terraform provider 0.30.8 (2026-12-04); VerteX at 4.10.44 features.
- **Vendor / hardware support:** Bare metal through MAAS (vendor BMC support is MAAS's); Edge hosts bare metal or VM; NVIDIA GPU Operator pack; Jetson edge. No direct BMC/firmware support documented.
- **Inputs to enrol devices:** MAAS cloud account via Private Cloud Gateway (or direct network for self-hosted), MAAS resource pool/zones/tags, OS images downloaded in MAAS, IP pool or DHCP with dynamic DNS; Edge hosts registered pre-provisioned or on site.
- **APIs:** REST API, Palette CLI, Go SDK, Terraform provider, Crossplane provider, Palette MCP server; PaletteAI API reference.
- **Documented features (10):** Cluster profiles (layered OS, K8s, CNI, CSI, add-on packs) [spectro-10]; Bare-metal K8s on MAAS via PCG and CAPI MAAS provider (PXK, Canonical K8s, OpenShift tech preview, LXD VMs) [spectro-3]; Palette Edge on Kairos immutable OS; EdgeForge; Local UI; Trusted Boot [spectro-14] [spectro-15]; Virtual Machine Orchestrator and PaletteAI VM Launchpad [spectro-21] [spectro-1]; PaletteAI tenants, projects, compute pools, GPU quotas, profile bundles, Model as a Service, token metering [spectro-9] [spectro-8]; PaletteAI Inference Launchpad standalone LLM-serving appliance [spectro-13]; Palette VerteX FIPS 140-3 edition for regulated/air-gapped use [spectro-10] [spectro-5]; OS patching (on boot, scheduled, on demand) [spectro-17]; Audit logs with CloudWatch/Splunk export [spectro-16]; Automation: CLI, Go SDK, Terraform, Crossplane, MCP server [spectro-11]

### Canonical

*Canonical stack (Canonical Kubernetes, Juju, OpenStack Sunbeam, Landscape, COS, Ubuntu Pro)* · layer: platform · sources: [canonical-1] [canonical-4] [canonical-5] [canonical-6] [canonical-7] [canonical-9] [canonical-11] [canonical-14] [canonical-17] [canonical-20]

- **What it is:** Set of Canonical open-source infrastructure products: Canonical Kubernetes (snap/charm/CAPI), Juju charm orchestration, Canonical OpenStack (Sunbeam), Landscape fleet management, Canonical Observability Stack, Charmed HPC (Slurm), with Ubuntu Pro subscriptions.
- **Scope:** Kubernetes, OpenStack, Slurm (Charmed HPC RC) and Ubuntu fleet operations. Bare-metal discovery, BMC power and OS install depend on MAAS (separate column).
- **Versions:** Canonical Kubernetes 1.36 LTS (2026-08-24); Juju 4.0.16 (2026-10-22); Landscape 26.04 LTS / 26.10; Charmed HPC 1.0-rc1; Landscape client 26.08.
- **Vendor / hardware support:** Ubuntu certified hardware via OEMs (Dell cited for NVIDIA-Certified Systems); NVIDIA GPU Operator, Network Operator, DRA, MIG; BlueField via DOCA Platform Framework (announced June 2025).
- **Inputs to enrol devices:** MAAS-managed machines (for bare metal) or existing Ubuntu hosts; Juju controller and models; Landscape client registration per machine; Ubuntu Pro token.
- **APIs:** juju CLI and Terraform provider; Canonical K8s CLI and Cluster API; Landscape REST and legacy APIs; OpenStack APIs.
- **Documented features (8):** Canonical Kubernetes with built-in CNI, DNS, ingress, gateway, load balancer, storage; FIPS and air-gap installs [canonical-1] [canonical-2]; NVIDIA GPU Operator, DRA driver, MIG support [canonical-8] [canonical-15]; NVIDIA DOCA Platform Framework support for BlueField [canonical-7]; Charmed HPC: Slurm, Lustre, identity, COS integration (1.0-rc1) [canonical-9]; Canonical OpenStack: bare metal, GPU passthrough, SR-IOV, DPDK, vTPM, LDAP [canonical-13]; Landscape: patching, repo mirroring, USG/CIS, scripts, RBAC, audit, 40,000 machines/instance [canonical-10] [canonical-11]; COS: Prometheus, Mimir, Loki, Grafana, Alertmanager, Tempo, OpenTelemetry Collector [canonical-12]; Ubuntu Pro: ESM 10 years (15 with Legacy), Livepatch, FIPS, CIS/DISA-STIG hardening [canonical-5]

### Mirantis

*Mirantis k0rdent / k0rdent AI and MOSK* · layer: platform · sources: [mirantis-1] [mirantis-2] [mirantis-3] [mirantis-6] [mirantis-7] [mirantis-8] [mirantis-11] [mirantis-13]

- **What it is:** k0rdent: open-source Kubernetes-native multi-cluster control plane (KCM, KSM, KOF). k0rdent Enterprise and k0rdent AI add commercial features for GPU/AI clouds; AI Factory reference architecture built on k0rdent AI; MOSK runs OpenStack on Kubernetes.
- **Scope:** Cluster and service lifecycle across clouds and bare metal (Metal3/Ironic provider), hosted control planes, KubeVirt VMs, observability/FinOps (KOF), AI PaaS (catalogue incl. Run:ai, model registry, inference mesh), NVIDIA Infra Controller integration.
- **Versions:** k0rdent OSS v1.13.0 (2026-11-13); k0rdent Enterprise 1.4.1 (latest in docs, date not stated); 1.3.0 (2026-03-25); MOSK 26.2 series.
- **Vendor / hardware support:** Metal3 bare metal over IPMI or Redfish incl. Dell iDRAC and HPE iLO 5/6 (limited vendors tested), amd64 and arm64; Supermicro partner auto-discovery; NVIDIA GPU/Network Operators, NICo (Hopper, Blackwell), BlueField/DOCA.
- **Inputs to enrol devices:** Per host: BMC address and credentials Secret plus BareMetalHost object (boot MAC, labels); Management object for DHCP range, router, DNS, NTP, VIP; target OS image; cloud-init networkData.
- **APIs:** Kubernetes CRDs on the management cluster (ClusterDeployment, templates, BareMetalHost), FluxCD/GitOps, k0rdent UI.
- **Documented features (8):** KCM cluster lifecycle with ProviderTemplates (AWS, Azure, vSphere, OpenStack, GCP, bare metal) [mirantis-6] [mirantis-1]; Bare metal provider (Metal3/CAPM3, Ironic, dnsmasq, IPAM), DHCP-less virtual media [mirantis-2] [mirantis-3]; Hosted control planes, region-scoped control planes [mirantis-3]; KOF: VictoriaMetrics/Logs/Traces, Grafana, OpenTelemetry, OpenCost [mirantis-4]; k0rdent AI: GPU PaaS, AI PaaS (portals, model registry), Inference Mesh metering [mirantis-8] [mirantis-9]; NVIDIA Run:ai, GPU Operator, Network Operator, NICo, AI Cluster Runtime integration [mirantis-11]; MOSK: OpenStack on K8s with bare metal service, vGPU, SR-IOV, NVLink-aware scheduling, StackLight [mirantis-13]; AI Factory reference architecture (multi-tenant GPU clouds; gated PDF) [mirantis-14]

### NetBox

*NetBox 4.7 Community* · layer: sot · sources: [netbox-1] [netbox-2] [netbox-3] [netbox-6] [netbox-8] [netbox-26]

- **What it is:** Open-source source-of-truth for network and data-centre infrastructure: DCIM, IPAM, virtualization, circuits, VPN, tenancy, with REST/GraphQL APIs and plugins.
- **Scope:** Models and documents infrastructure; explicitly not network monitoring, DNS server, RADIUS, configuration management or facilities management. Supplies data to external tools.
- **Versions:** 4.7.0 (2026-09-02); latest 4.7.6 (2026-11-24). Requires PostgreSQL 15+, Redis 6+.
- **Vendor / hardware support:** Vendor-neutral models; community device-type library includes Dell, HPE, Lenovo, Supermicro, Nvidia, Mellanox.
- **Inputs to enrol devices:** Sites, racks, device types, devices, interfaces, cables, prefixes/IPs entered via UI, bulk import, API or discovery agents.
- **APIs:** REST API, GraphQL API, webhooks/event rules, custom scripts, pynetbox, Ansible collection, community Terraform provider, netbox-operator (incubating), Prometheus /metrics.
- **Documented features (8):** DCIM: sites, racks, devices, device/module types, cables, power, cooling (4.7) [netbox-2] [netbox-1]; IPAM: prefixes, ranges, IPs, MACs, VRFs, VLANs, ASNs [netbox-22] [netbox-2]; Channelized interfaces and module bay types (4.7) [netbox-1]; Background bulk REST writes (4.7) [netbox-1]; Config contexts and Jinja2 config templates [netbox-35] [netbox-21]; Custom fields, scripts, export templates, event rules, webhooks [netbox-2] [netbox-20] [netbox-19]; Git/S3 synchronized data sources [netbox-34]; NetBox Discovery (Orb agent + Diode) and Assurance (commercial ecosystem) [netbox-7] [netbox-6]

## 9. Open questions and known gaps in the evidence

| # | Question | Why it is open |
|---|---|---|
| 1 | Fill the 33 proposed rows for every tool | Each row was researched only for the tools of the group that proposed it. |
| 2 | Rafay feature detail | docs.rafay.co redirected to a sign-in page (2026-12-06); several cells come from search excerpts, which the source notes record. |
| 3 | Prices for Mission Control, UFM, Cumulus, NetQ (NVIDIA list), Rafay, Spectro Cloud, Mirantis, NetBox Labs, SchedMD support and Supermicro SFT-DCMS-SINGLE | Not published; vendors say "contact sales". Only reseller listings found, recorded as such. |
| 4 | Supermicro BMC support in each bare-metal tool | Documented for BCM and NICo; reported by users (◐) for Ironic/Metal3. Most other tools publish no vendor matrix. |
| 5 | DPU/BlueField support in Ironic, Metal3, Tinkerbell and BCM | No published workflow found (?), apart from the ◐ cells. |
| 6 | Published scale limits | Missing for most tools. Tested figures exist for NICo (1,930 hosts per site; 20,016 simulated), Metal3 (users report up to 3,500 hosts), NetQ (up to 2,000 switches on 9 nodes), Landscape (40,000 machines), Spectro edge (30,000 nodes). |
| 7 | Search budget | Late in the research the shared web-search budget ran out; agents then used direct fetches and the GitHub API only. Some ? cells reflect that. |

## Appendix: sources cited in this note

The full list of 568 sources, including those cited only by matrix cells, is in `data/sources.yaml`.

- `[bcm-1]` BCM licensing and support (free licence terms), https://docs.nvidia.com/base-command-manager/bcm-licensing-and-support/ (last updated 2026-10-07)
- `[bcm-2]` BCM lifecycle and support policy, https://docs.nvidia.com/base-command-manager/bcm-lifecycle-and-support/index.html (accessed 2026-12-06)
- `[bcm-3]` BCM 11.34.1 release notes, https://docs.nvidia.com/base-command-manager/bcm-11-release-notes/bcm11-34-1.html (11.34.1, released 2026-11-16)
- `[bcm-4]` BCM 11.34.0 release notes, https://docs.nvidia.com/base-command-manager/bcm-11-release-notes/bcm11-34-0.html (11.34.0, released 2026-09-11)
- `[bcm-5]` BCM 11 Installation manual: Installing BCM (supported hardware), https://docs.nvidia.com/base-command-manager/product-manuals/11/installation/installing (BCM 11 manual (rev Jun 2026), accessed 2026-12-06)
- `[bcm-6]` BCM 11 Admin manual: Introduction, https://docs.nvidia.com/base-command-manager/product-manuals/11/admin/introduction (BCM 11 manual (rev Jun 2026), accessed 2026-12-06)
- `[bcm-8]` BCM 11 Admin manual: Configuring the cluster (BMC, IB, Cumulus, UFM, racks, GPUs), https://docs.nvidia.com/base-command-manager/product-manuals/11/admin/configuring (BCM 11 manual (rev Jun 2026), accessed 2026-12-06)
- `[bcm-9]` BCM 11 Admin manual: Power management, https://docs.nvidia.com/base-command-manager/product-manuals/11/admin/power (BCM 11 manual (rev Jun 2026), accessed 2026-12-06)
- `[bcm-10]` BCM 11 Admin manual: Node provisioning, https://docs.nvidia.com/base-command-manager/product-manuals/11/admin/provisioning (BCM 11 manual (rev Jun 2026), accessed 2026-12-06)
- `[bcm-11]` BCM 11 Admin manual: User management (LDAP, Keycloak, profiles), https://docs.nvidia.com/base-command-manager/product-manuals/11/admin/usermanagement (BCM 11 manual (rev Jun 2026), accessed 2026-12-06)
- `[bcm-12]` BCM 11 Admin manual: Workload management (Slurm, Pyxis, topology), https://docs.nvidia.com/base-command-manager/product-manuals/11/admin/workloadmanagement (BCM 11 manual (rev Jun 2026), accessed 2026-12-06)
- `[bcm-14]` BCM 11 Admin manual: Monitoring cluster devices, https://docs.nvidia.com/base-command-manager/product-manuals/11/admin/monitoring (BCM 11 manual (rev Jun 2026), accessed 2026-12-06)
- `[bcm-15]` BCM 11 Admin manual: Job accounting, https://docs.nvidia.com/base-command-manager/product-manuals/11/admin/monitoringaccounting (BCM 11 manual (rev Jun 2026), accessed 2026-12-06)
- `[bcm-16]` BCM 11 Admin manual: Job chargeback, https://docs.nvidia.com/base-command-manager/product-manuals/11/admin/monitoringchargeback (BCM 11 manual (rev Jun 2026), accessed 2026-12-06)
- `[bcm-17]` BCM 11 Admin manual: Day-to-day administration (BIOS/firmware, SOL, Ansible), https://docs.nvidia.com/base-command-manager/product-manuals/11/admin/administration (BCM 11 manual (rev Jun 2026), accessed 2026-12-06)
- `[bcm-18]` BCM 11 Admin manual: High availability, https://docs.nvidia.com/base-command-manager/product-manuals/11/admin/ha (BCM 11 manual (rev Jun 2026), accessed 2026-12-06)
- `[bcm-20]` BCM 11 Admin manual: Metrics, health checks and actions, https://docs.nvidia.com/base-command-manager/product-manuals/11/admin/metricshealthchecksactions (BCM 11 manual (rev Jun 2026), accessed 2026-12-06)
- `[bcm-22]` BCM 11 Admin manual: CMDaemon directives (audit), https://docs.nvidia.com/base-command-manager/product-manuals/11/admin/cmdconf (BCM 11 manual (rev Jun 2026), accessed 2026-12-06)
- `[bcm-23]` BCM 11 Installation manual: Burning nodes, https://docs.nvidia.com/base-command-manager/product-manuals/11/installation/burn (BCM 11 manual (rev Jun 2026), accessed 2026-12-06)
- `[bcm-27]` BCM 11 Containerization manual: Kubernetes, https://docs.nvidia.com/base-command-manager/product-manuals/11/containerization/kubernetes (BCM 11 manual (rev Jun 2026), accessed 2026-12-06)
- `[bcm-28]` BCM 11 Containerization manual: Kubernetes operators (Run:ai), https://docs.nvidia.com/base-command-manager/product-manuals/11/containerization/kubernetesoperators (BCM 11 manual (rev Jun 2026), accessed 2026-12-06)
- `[bcm-30]` BCM 11 Containerization manual: Kubernetes air-gapped install, https://docs.nvidia.com/base-command-manager/product-manuals/11/containerization/kubernetesairgapinstallation (BCM 11 manual (rev Jun 2026), accessed 2026-12-06)
- `[bcm-34]` BCM 11 Edge manual: BCM Edge, https://docs.nvidia.com/base-command-manager/product-manuals/11/edge/edge (BCM 11 manual (rev Jun 2026), accessed 2026-12-06)
- `[bcm-35]` BCM 11 User manual: User portal, https://docs.nvidia.com/base-command-manager/product-manuals/11/user/userportal (BCM 11 manual (rev Jun 2026), accessed 2026-12-06)
- `[bcm-36]` BCM 11 Admin manual: Jupyter integration, https://docs.nvidia.com/base-command-manager/product-manuals/11/admin/jupyter (BCM 11 manual (rev Jun 2026), accessed 2026-12-06)
- `[bcm-37]` BCM 11 BCM Mission Control chapter: NVLink SDN partitioning, https://docs.nvidia.com/base-command-manager/product-manuals/11/nvidia-mission-control/nvlinksdn (BCM 11 manual (rev Jun 2026), accessed 2026-12-06)
- `[bcm-38]` BCM 11 BCM Mission Control chapter: Rack management, https://docs.nvidia.com/base-command-manager/product-manuals/11/nvidia-mission-control/rackmanagement (BCM 11 manual (rev Jun 2026), accessed 2026-12-06)
- `[bcm-39]` BCM 11 BCM Mission Control chapter: Power Reservation Steering, https://docs.nvidia.com/base-command-manager/product-manuals/11/nvidia-mission-control/prs (BCM 11 manual (rev Jun 2026), accessed 2026-12-06)
- `[bcm-42]` BCM 11 Cloudbursting manual: Cluster on demand, https://docs.nvidia.com/base-command-manager/product-manuals/11/cloudbursting/codcloud (BCM 11 manual (rev Jun 2026), accessed 2026-12-06)
- `[canonical-1]` Canonical Kubernetes documentation, https://documentation.ubuntu.com/canonical-kubernetes/latest/ (1.36 LTS (2026-08-24), accessed 2026-12-06)
- `[canonical-2]` Canonical Kubernetes how-to guides, https://documentation.ubuntu.com/canonical-kubernetes/latest/snap/howto/ (accessed 2026-12-06)
- `[canonical-4]` Ubuntu Pro infrastructure pricing, https://ubuntu.com/pricing/infra (accessed 2026-12-06)
- `[canonical-5]` Ubuntu Pro overview, https://ubuntu.com/pro (accessed 2026-12-06)
- `[canonical-6]` Canonical blog: Kubernetes in NVIDIA Enterprise AI Factory validated design, https://ubuntu.com/blog/canonical-delivers-kubernetes-platform-and-open-source-security-with-nvidia-enterprise-ai-factory-validated-design (2025-06-11)
- `[canonical-7]` Canonical blog: Canonical Kubernetes meets NVIDIA DOCA Platform Framework, https://canonical.com/blog/canonical-kubernetes-meets-nvidia-doca-platform-framework-dpf-building-the-future-of-dpu-driven-infrastructure (2025-06-11)
- `[canonical-8]` Canonical blog: Canonical and NVIDIA at KubeCon 2026 (DRA, MIG, KAI), https://canonical.com/blog/canonical-nvidia-kubecon-2026 (2026-03-24)
- `[canonical-9]` Charmed HPC documentation, https://ubuntu.com/hpc/docs/latest/ (1.0-rc1, accessed 2026-12-06)
- `[canonical-10]` Landscape features, https://ubuntu.com/landscape/features (accessed 2026-12-06)
- `[canonical-11]` Landscape documentation, https://ubuntu.com/landscape/docs/ (26.04 LTS / 26.10, accessed 2026-12-06)
- `[canonical-12]` Canonical Observability Stack documentation, https://canonical.com/observability/docs/latest/ (accessed 2026-12-06)
- `[canonical-13]` Canonical OpenStack (Sunbeam) documentation, https://canonical.com/openstack/docs/ (accessed 2026-12-06)
- `[canonical-14]` Juju documentation, https://canonical.com/juju/docs/juju-cli/latest/ (Juju 4.0.16, accessed 2026-12-06)
- `[canonical-15]` Charmed Kubernetes: GPU workers, https://ubuntu.com/kubernetes/charmed-k8s/docs/gpu-workers (1.29+, accessed 2026-12-06)
- `[canonical-17]` GitHub canonical/k8s-snap, https://github.com/canonical/k8s-snap (GPL-3.0, accessed 2026-12-06)
- `[canonical-20]` GitHub canonical/cos-lite-bundle, https://github.com/canonical/cos-lite-bundle (Apache-2.0, accessed 2026-12-06)
- `[cobbler-1]` Cobbler v4.0.3 release, https://github.com/cobbler/cobbler/releases/tag/v4.0.3 (2026-12-04)
- `[cobbler-2]` Cobbler v4.0.0 release notes, https://github.com/cobbler/cobbler/releases/tag/v4.0.0 (2026-11-27)
- `[cobbler-3]` Cobbler docs: Power management (fence agents), https://github.com/cobbler/cobbler/blob/main/docs/user-guide/power-management.rst (main, accessed 2026-12-06)
- `[cobbler-4]` Cobbler docs: DHCP management, https://github.com/cobbler/cobbler/blob/main/docs/user-guide/dhcp-management.rst (main, accessed 2026-12-06)
- `[cobbler-5]` Cobbler docs: DNS management, https://github.com/cobbler/cobbler/blob/main/docs/user-guide/dns-management.rst (main, accessed 2026-12-06)
- `[cobbler-7]` Cobbler docs: HTTP boot, https://github.com/cobbler/cobbler/blob/main/docs/user-guide/httpboot.rst (main, accessed 2026-12-06)
- `[cobbler-10]` Cobbler docs: settings.yaml (authentication/authorization modules, secure boot grub, iPXE), https://github.com/cobbler/cobbler/blob/main/docs/cobbler-conf/settings-yaml.rst (main, accessed 2026-12-06)
- `[cobbler-11]` Cobbler docs: Extending Cobbler (triggers, modules), https://github.com/cobbler/cobbler/blob/main/docs/user-guide/extending-cobbler.rst (main, accessed 2026-12-06)
- `[cobbler-13]` Cobbler docs: Automatic installation (kickstart, preseed, AutoYaST, Agama, cloud-init), https://github.com/cobbler/cobbler/blob/main/docs/user-guide/automatic-installation.rst (main, accessed 2026-12-06)
- `[cobbler-14]` Cobbler GitHub org (Go CLI, Angular cobbler-web, ansible collection, Helm charts, cobbler-tftp), https://github.com/cobbler (accessed 2026-12-06)
- `[cobbler-15]` Cobbler docs: Limitations (Uyuni / SUSE Multi Linux Manager uses Cobbler), https://github.com/cobbler/cobbler/blob/main/docs/limitations.rst (main, accessed 2026-12-06)
- `[cobbler-17]` Cobbler docs: GRUB (EFI loaders per arch incl. arm64-efi), https://github.com/cobbler/cobbler/blob/main/docs/user-guide/grub.rst (main, accessed 2026-12-06)
- `[cobbler-18]` cobbler/cobbler GitHub repo (GPL-2.0; 'versatile Linux deployment server'), https://github.com/cobbler/cobbler (accessed 2026-12-06)
- `[cobbler-19]` Cobbler docs: Repository management, https://github.com/cobbler/cobbler/blob/main/docs/user-guide/repository-management.rst (main, accessed 2026-12-06)
- `[cobbler-20]` Cobbler module scm_track (git tracking of data changes), https://github.com/cobbler/cobbler/blob/main/cobbler/modules/scm_track.py (main, accessed 2026-12-06)
- `[foreman-1]` Foreman 5.0.0 is now available (community announcement), https://community.theforeman.org/t/foreman-5-0-0-is-now-available/47590 (2026-09-09)
- `[foreman-2]` Foreman docs: Provisioning hosts (nightly), https://docs.theforeman.org/nightly/Provisioning_Hosts/index-foreman-el.html (nightly, accessed 2026-12-06)
- `[foreman-3]` Smart Proxy BMC settings example (providers freeipmi/ipmitool/redfish/shell/ssh), https://github.com/theforeman/smart-proxy/blob/develop/config/settings.d/bmc.yml.example (develop, accessed 2026-12-06)
- `[foreman-4]` Smart Proxy BMC API routes (power, boot device, lan, fru, sensors), https://github.com/theforeman/smart-proxy/blob/develop/modules/bmc/bmc_api.rb (develop, accessed 2026-12-06)
- `[foreman-5]` Smart Proxy modules (dhcp_isc, dhcp_kea, dhcp_native_ms, dns_nsupdate, dns_dnscmd, httpboot, tftp, realm, logs), https://github.com/theforeman/smart-proxy/tree/develop/modules (develop, accessed 2026-12-06)
- `[foreman-6]` Foreman manual (nightly): installer options incl. Prometheus telemetry, webhooks, Ansible/Salt plugins, compute resources, https://theforeman.org/manuals/nightly/index.html (nightly, accessed 2026-12-06)
- `[foreman-7]` Foreman docs: Configuring user authentication (LDAP, Kerberos/FreeIPA/AD, Keycloak SSO), https://docs.theforeman.org/nightly/Configuring_User_Authentication/index-foreman-el.html (nightly, accessed 2026-12-06)
- `[foreman-8]` Foreman docs: Administering Foreman (backup, audit records, webhooks, dashboard, email notifications), https://docs.theforeman.org/nightly/Administering_Project/index-foreman-el.html (nightly, accessed 2026-12-06)
- `[foreman-9]` foreman_discovery: LLDP neighbours import, https://github.com/theforeman/foreman_discovery/blob/develop/app/services/foreman_discovery/lldp_neighbors.rb (develop, accessed 2026-12-06)
- `[foreman-14]` Red Hat blog: Foreman and Katello are upstreams of Red Hat Satellite, https://www.redhat.com/en/blog/open-source-more-code-developing-red-hat-satellite-documentation-upstream (accessed 2026-12-06)
- `[foreman-15]` ATIX in the Foreman Community (orcharhino downstream), https://theforeman.org/2020/10/atix-in-the-foreman-community.html (2020-10)
- `[foreman-16]` theforeman/foreman GitHub repo (GPL-3.0; 'automates the lifecycle of servers'), https://github.com/theforeman/foreman (tags 5.0.2, 5.1.0-rc2; accessed 2026-12-06)
- `[foreman-18]` Katello GitHub repo (content management plugin), https://github.com/Katello/katello (4.20.1 2026-05-18; versions unified with Foreman at 5.0)
- `[foreman-19]` foreman_remote_execution plugin, https://github.com/theforeman/foreman_remote_execution (accessed 2026-12-06)
- `[foreman-20]` Foreman Discovery Image: openlldp fact, https://github.com/theforeman/foreman-discovery-image/blob/develop/root/usr/share/fdi/facts/openlldp.rb (develop, accessed 2026-12-06)
- `[foreman-21]` Foreman docs: Managing hosts (interfaces incl. bond/VLAN/bridge/BMC, host groups, orgs/locations, remote execution), https://docs.theforeman.org/nightly/Managing_Hosts/index-foreman-el.html (nightly, accessed 2026-12-06)
- `[ironic-1]` Ironic: Drivers, hardware types and interfaces, https://docs.openstack.org/ironic/latest/admin/drivers.html (Ironic docs 39.1.0.dev, accessed 2026-12-06)
- `[ironic-2]` Ironic: Redfish driver, https://docs.openstack.org/ironic/latest/admin/drivers/redfish.html (Ironic docs 39.1.0.dev, accessed 2026-12-06)
- `[ironic-3]` Ironic: Hardware inspection, https://docs.openstack.org/ironic/latest/admin/inspection/index.html (Ironic docs 39.1.0.dev, accessed 2026-12-06)
- `[ironic-4]` Ironic: Node auto-discovery, https://docs.openstack.org/ironic/latest/admin/inspection/discovery.html (Ironic docs 39.1.0.dev, accessed 2026-12-06)
- `[ironic-5]` Ironic: Inspection hooks (accelerators, LLDP), https://docs.openstack.org/ironic/latest/admin/inspection/hooks.html (Ironic docs 39.1.0.dev, accessed 2026-12-06)
- `[ironic-6]` Ironic: Firmware updates, https://docs.openstack.org/ironic/latest/admin/firmware-updates.html (Ironic docs 39.1.0.dev, accessed 2026-12-06)
- `[ironic-7]` Ironic: BIOS settings, https://docs.openstack.org/ironic/latest/admin/bios.html (Ironic docs 39.1.0.dev, accessed 2026-12-06)
- `[ironic-8]` Ironic: RAID configuration, https://docs.openstack.org/ironic/latest/admin/raid.html (Ironic docs 39.1.0.dev, accessed 2026-12-06)
- `[ironic-9]` Ironic: Node cleaning, https://docs.openstack.org/ironic/latest/admin/cleaning.html (Ironic docs 39.1.0.dev, accessed 2026-12-06)
- `[ironic-10]` Ironic: Hardware burn-in, https://docs.openstack.org/ironic/latest/admin/hardware-burn-in.html (Ironic docs 39.1.0.dev, accessed 2026-12-06)
- `[ironic-11]` Ironic: Configuring consoles, https://docs.openstack.org/ironic/latest/admin/console.html (Ironic docs 39.1.0.dev, accessed 2026-12-06)
- `[ironic-13]` Ironic: Boot interfaces (PXE, iPXE, HTTP boot), https://docs.openstack.org/ironic/latest/admin/interfaces/boot.html (Ironic docs 39.1.0.dev, accessed 2026-12-06)
- `[ironic-14]` Ironic: Deploy interfaces, https://docs.openstack.org/ironic/latest/admin/interfaces/deploy.html (Ironic docs 39.1.0.dev, accessed 2026-12-06)
- `[ironic-15]` Ironic: Node multi-tenancy (owner/lessee), https://docs.openstack.org/ironic/latest/admin/node-multitenancy.html (Ironic docs 39.1.0.dev, accessed 2026-12-06)
- `[ironic-16]` Ironic: Networking with the Bare Metal service, https://docs.openstack.org/ironic/latest/admin/networking.html (Ironic docs 39.1.0.dev, accessed 2026-12-06)
- `[ironic-17]` Ironic: Configure the standalone networking service (experimental), https://docs.openstack.org/ironic/latest/install/standalone/networking.html (Ironic docs 39.1.0.dev, accessed 2026-12-06)
- `[ironic-18]` Ironic: Secure RBAC, https://docs.openstack.org/ironic/latest/admin/secure-rbac.html (Ironic docs 39.1.0.dev, accessed 2026-12-06)
- `[ironic-19]` Ironic: Conductor groups, https://docs.openstack.org/ironic/latest/admin/conductor-groups.html (Ironic docs 39.1.0.dev, accessed 2026-12-06)
- `[ironic-20]` Ironic: Redfish hardware metrics, https://docs.openstack.org/ironic/latest/admin/drivers/redfish/metrics.html (Ironic docs 39.1.0.dev, accessed 2026-12-06)
- `[ironic-21]` Ironic: Node health monitoring, https://docs.openstack.org/ironic/latest/admin/health-monitoring.html (Ironic docs 39.1.0.dev, accessed 2026-12-06)
- `[ironic-22]` Ironic: Node history, https://docs.openstack.org/ironic/latest/admin/node-history.html (Ironic docs 39.1.0.dev, accessed 2026-12-06)
- `[ironic-23]` Ironic: Runbooks for cleaning and servicing, https://docs.openstack.org/ironic/latest/admin/runbooks.html (Ironic docs 39.1.0.dev, accessed 2026-12-06)
- `[ironic-24]` Ironic: Node servicing, https://docs.openstack.org/ironic/latest/admin/servicing.html (Ironic docs 39.1.0.dev, accessed 2026-12-06)
- `[ironic-25]` OpenStack Bare Metal API reference, https://docs.openstack.org/api-ref/baremetal/ (accessed 2026-12-06)
- `[ironic-26]` Ironic 2026.2 series release notes, https://docs.openstack.org/releasenotes/ironic/2026.2.html (2026.2 (Ironic 39.0.x))
- `[ironic-27]` Ironic 2026.1 series release notes, https://docs.openstack.org/releasenotes/ironic/2026.1.html (2026.1 (Ironic 35.0))
- `[ironic-28]` OpenStack 2026.2 Hibiscus release page, https://releases.openstack.org/hibiscus/index.html (accessed 2026-12-06)
- `[ironic-29]` Bifrost documentation, https://docs.openstack.org/bifrost/latest/ (accessed 2026-12-06)
- `[ironic-30]` Bifrost how-to (inventory, bifrost-cli enroll/deploy), https://docs.openstack.org/bifrost/latest/user/howto.html (accessed 2026-12-06)
- `[ironic-31]` ironic-prometheus-exporter documentation, https://docs.openstack.org/ironic-prometheus-exporter/latest/ (4.11.0.dev, accessed 2026-12-06)
- `[ironic-32]` Ironic: Emitting software metrics, https://docs.openstack.org/ironic/latest/admin/metrics.html (Ironic docs 39.1.0.dev, accessed 2026-12-06)
- `[ironic-39]` Red Hat OpenStack Services on OpenShift 18.0: Configuring the Bare Metal Provisioning service, https://docs.redhat.com/en/documentation/red_hat_openstack_services_on_openshift/18.0/html/configuring_the_bare_metal_provisioning_service/index (RHOSO 18.0)
- `[ironic-42]` Ironic: Container-based steps, https://docs.openstack.org/ironic/latest/admin/container-based-steps.html (Ironic docs 39.1.0.dev, accessed 2026-12-06)
- `[ironic-44]` Ironic: Layer 3 or DHCP-less ramdisk booting, https://docs.openstack.org/ironic/latest/admin/dhcp-less.html (Ironic docs 39.1.0.dev, accessed 2026-12-06)
- `[ironic-45]` openstack/ironic repository (Apache-2.0), https://opendev.org/openstack/ironic (accessed 2026-12-06)
- `[ironic-48]` Ironic: Bare Metal service features index, https://docs.openstack.org/ironic/latest/admin/features.html (Ironic docs 39.1.0.dev, accessed 2026-12-06)
- `[maas-1]` MAAS 3.8 documentation home, https://canonical.com/maas/docs/3.8/ (3.8, accessed 2026-12-06)
- `[maas-2]` MAAS release notes, https://canonical.com/maas/docs/release-information/release-notes/ (3.7.x and 3.8.0, accessed 2026-12-06)
- `[maas-3]` MAAS docs: Power drivers, https://canonical.com/maas/docs/3.8/reference/configuration-guides/power-drivers/ (3.8, accessed 2026-12-06)
- `[maas-4]` MAAS docs: Commissioning machines, https://canonical.com/maas/docs/3.8/explanation/commissioning-machines/ (3.8, accessed 2026-12-06)
- `[maas-5]` MAAS docs: Hardware test scripts, https://canonical.com/maas/docs/3.8/reference/configuration-guides/hardware-test-scripts/ (3.8, accessed 2026-12-06)
- `[maas-6]` MAAS docs: Machine groups (tags, zones, pools), https://canonical.com/maas/docs/3.8/explanation/machine-groups/ (3.8, accessed 2026-12-06)
- `[maas-7]` MAAS docs: Manage machines, https://canonical.com/maas/docs/3.8/how-to-guides/manage-machines/ (3.8, accessed 2026-12-06)
- `[maas-8]` MAAS docs: Deploy DPUs (BlueField-3 via BMC), https://canonical.com/maas/docs/3.8/how-to-guides/deploy-dpus/ (3.8, accessed 2026-12-06)
- `[maas-11]` MAAS docs: Deploy a host-DPU pair (Terraform), https://canonical.com/maas/docs/3.8/how-to-guides/deploy-a-dpu-host-pair/ (3.8, accessed 2026-12-06)
- `[maas-12]` MAAS docs: Manage switches (experimental ONIE), https://canonical.com/maas/docs/3.8/how-to-guides/manage-switches/ (3.8, accessed 2026-12-06)
- `[maas-13]` MAAS docs: Manage high-availability, https://canonical.com/maas/docs/3.8/how-to-guides/manage-high-availability/ (3.8, accessed 2026-12-06)
- `[maas-14]` MAAS docs: Set up air-gapped MAAS, https://canonical.com/maas/docs/3.8/how-to-guides/set-up-air-gapped-maas/ (3.8, accessed 2026-12-06)
- `[maas-15]` MAAS docs: Single Sign-On (OIDC), https://canonical.com/maas/docs/3.8/how-to-guides/sso/ (3.8, accessed 2026-12-06)
- `[maas-16]` MAAS docs: User groups and entitlements (ReBAC), https://canonical.com/maas/docs/3.8/how-to-guides/user-groups-and-entitlements/ (3.8, accessed 2026-12-06)
- `[maas-17]` MAAS docs: Metrics reference, https://canonical.com/maas/docs/3.8/reference/configuration-guides/metrics/ (3.8, accessed 2026-12-06)
- `[maas-18]` MAAS docs: Monitor MAAS, https://canonical.com/maas/docs/3.8/how-to-guides/monitor-maas/ (3.8, accessed 2026-12-06)
- `[maas-19]` MAAS docs: Manage network services (DHCP), https://canonical.com/maas/docs/3.8/how-to-guides/manage-network-services/ (3.8, accessed 2026-12-06)
- `[maas-20]` MAAS docs: Build custom images, https://canonical.com/maas/docs/3.8/how-to-guides/build-custom-images/ (3.8, accessed 2026-12-06)
- `[maas-21]` MAAS docs: Deploying running machines (hardware sync), https://canonical.com/maas/docs/3.8/explanation/deploying-running-machines/ (3.8, accessed 2026-12-06)
- `[maas-22]` MAAS docs: Deployment scripts, https://canonical.com/maas/docs/3.8/explanation/deployment-scripts/ (3.8, accessed 2026-12-06)
- `[maas-24]` MAAS docs: Storage, https://canonical.com/maas/docs/3.8/reference/configuration-guides/storage/ (3.8, accessed 2026-12-06)
- `[maas-25]` MAAS docs: Security, https://canonical.com/maas/docs/3.8/explanation/security/ (3.8, accessed 2026-12-06)
- `[maas-27]` MAAS docs: Controllers, https://canonical.com/maas/docs/3.8/explanation/controllers/ (3.8, accessed 2026-12-06)
- `[maas-30]` MAAS LICENSE (AGPLv3), https://github.com/canonical/maas/blob/master/LICENSE (accessed 2026-12-06)
- `[maas-31]` Ubuntu Pro pricing for infrastructure, https://ubuntu.com/pricing/infra (accessed 2026-12-06)
- `[maas-32]` Canonical blog: 15 years of long term support for bare metal automation with MAAS, https://canonical.com/blog/15-years-of-long-term-support-for-bare-metal-automation-with-maas (2026-11-22)
- `[maas-36]` MAAS 3.8.0 git tag, https://github.com/canonical/maas/tree/3.8.0 (tag commit 2026-10-27)
- `[maas-39]` MAAS docs: Manage networks, https://canonical.com/maas/docs/3.8/how-to-guides/manage-networks/ (3.8, accessed 2026-12-06)
- `[metal3-1]` Metal3 book: Project overview, https://book.metal3.io/project-overview (book.metal3.io (metal3-docs main), accessed 2026-12-06)
- `[metal3-2]` Metal3 book: Bare Metal Operator (enrolling BareMetalHosts), https://book.metal3.io/bmo/introduction (book.metal3.io (metal3-docs main), accessed 2026-12-06)
- `[metal3-3]` Metal3 book: Supported hardware, https://book.metal3.io/bmo/supported_hardware (book.metal3.io (metal3-docs main), accessed 2026-12-06)
- `[metal3-4]` Metal3 book: Firmware settings, https://book.metal3.io/bmo/firmware_settings (book.metal3.io (metal3-docs main), accessed 2026-12-06)
- `[metal3-5]` Metal3 book: Firmware updates, https://book.metal3.io/bmo/firmware_updates (book.metal3.io (metal3-docs main), accessed 2026-12-06)
- `[metal3-6]` Metal3 book: Hardware inspection, https://book.metal3.io/bmo/inspect_annotation (book.metal3.io (metal3-docs main), accessed 2026-12-06)
- `[metal3-7]` Metal3 book: Automated cleaning, https://book.metal3.io/bmo/automated_cleaning (book.metal3.io (metal3-docs main), accessed 2026-12-06)
- `[metal3-8]` Metal3 book: RAID setup, https://book.metal3.io/bmo/raid (book.metal3.io (metal3-docs main), accessed 2026-12-06)
- `[metal3-9]` Metal3 book: Automatic secure boot, https://book.metal3.io/bmo/automatic_secure_boot (book.metal3.io (metal3-docs main), accessed 2026-12-06)
- `[metal3-10]` Metal3 book: Booting from live ISO, https://book.metal3.io/bmo/live-iso (book.metal3.io (metal3-docs main), accessed 2026-12-06)
- `[metal3-12]` Metal3 book: Advanced instance customization (pre-provisioning network data), https://book.metal3.io/bmo/advanced_instance_customization (book.metal3.io (metal3-docs main), accessed 2026-12-06)
- `[metal3-13]` Metal3 book: Live updates (servicing), https://book.metal3.io/bmo/live_updates_servicing (book.metal3.io (metal3-docs main), accessed 2026-12-06)
- `[metal3-14]` Metal3 book: IrSO high availability, https://book.metal3.io/irso/ha (book.metal3.io (metal3-docs main), accessed 2026-12-06)
- `[metal3-15]` Metal3 book: Scaling Ironic for Metal3, https://book.metal3.io/ironic/scaling (book.metal3.io (metal3-docs main), accessed 2026-12-06)
- `[metal3-16]` Metal3 book: Supported release versions, https://book.metal3.io/version_support (book.metal3.io (metal3-docs main), accessed 2026-12-06)
- `[metal3-17]` Metal3 book: CAPM3 remediation, https://book.metal3.io/capm3/remediaton (book.metal3.io (metal3-docs main), accessed 2026-12-06)
- `[metal3-19]` Metal3 book: IP address manager, https://book.metal3.io/ipam/introduction (book.metal3.io (metal3-docs main), accessed 2026-12-06)
- `[metal3-21]` baremetal-operator releases, https://github.com/metal3-io/baremetal-operator/releases (v0.14.3 2026-11-18; v0.15.0-beta.1 2026-12-02)
- `[metal3-22]` cluster-api-provider-metal3 releases, https://github.com/metal3-io/cluster-api-provider-metal3/releases (v1.14.3 2026-11-19; v1.15.0-beta.1 2026-12-02)
- `[metal3-23]` ironic-image releases, https://github.com/metal3-io/ironic-image/releases (v39.0.0 2026-10-06)
- `[metal3-24]` SUSE Edge 3.5 documentation: Metal3 component, https://documentation.suse.com/suse-edge/3.5/html/edge/components-metal3.html (SUSE Edge 3.5)
- `[metal3-27]` Metal3 book: Ironic Standalone Operator, https://book.metal3.io/irso/introduction (book.metal3.io (metal3-docs main), accessed 2026-12-06)
- `[metal3-28]` Metal3 book: Adopting externally provisioned hosts, https://book.metal3.io/bmo/externally_provisioned (book.metal3.io (metal3-docs main), accessed 2026-12-06)
- `[metal3-29]` metal3-io/baremetal-operator repository (Apache-2.0), https://github.com/metal3-io/baremetal-operator (accessed 2026-12-06)
- `[metal3-31]` Metal3 book: CAPM3 node reuse, https://book.metal3.io/capm3/node_reuse (book.metal3.io (metal3-docs main), accessed 2026-12-06)
- `[mirantis-1]` Mirantis k0rdent Enterprise documentation, https://docs.mirantis.com/k0rdent-enterprise/latest/ (v1.4.1, accessed 2026-12-06)
- `[mirantis-2]` k0rdent Enterprise: bare metal provider (Metal3/Ironic), https://docs.mirantis.com/k0rdent-enterprise/latest/admin/installation/prepare-mgmt-cluster/bare-metal/ (accessed 2026-12-06)
- `[mirantis-3]` Mirantis blog: k0rdent Enterprise 1.3.0 released, https://www.mirantis.com/blog/k0rdent-enterprise-1-3-0-released/ (1.3.0 (2026-03-25))
- `[mirantis-4]` k0rdent Enterprise: KOF observability and FinOps, https://docs.mirantis.com/k0rdent-enterprise/latest/admin/kof/ (accessed 2026-12-06)
- `[mirantis-6]` k0rdent open-source documentation, https://docs.k0rdent.io/latest/ (v1.13.0, accessed 2026-12-06)
- `[mirantis-7]` GitHub k0rdent/kcm, https://github.com/k0rdent/kcm (Apache-2.0, v1.13.0 (2026-11-13))
- `[mirantis-8]` Mirantis k0rdent AI product page, https://www.mirantis.com/software/mirantis-k0rdent-ai/ (accessed 2026-12-06)
- `[mirantis-9]` Mirantis press: enterprise-grade controls to AI infrastructure, https://www.mirantis.com/company/press-center/company-news/mirantis-brings-enterprise-grade-controls-to-ai-infrastructure/ (2026-05-14)
- `[mirantis-11]` Mirantis press: open-source NVIDIA Run:ai with k0rdent AI, https://www.mirantis.com/company/press-center/company-news/mirantis-integrates-open-source-nvidia-run-ai-with-k0rdent-ai-for-full-stack-nvidia-dsx-ai-factory-operations/ (2026-10-13)
- `[mirantis-13]` Mirantis OpenStack for Kubernetes (MOSK) documentation, https://docs.mirantis.com/mosk/latest/ (26.2 series, accessed 2026-12-06)
- `[mirantis-14]` Mirantis AI Factory Reference Architecture landing page, https://www.mirantis.com/resources/mirantis-ai-factory-reference-architecture/ (gated PDF, accessed 2026-12-06)
- `[mission_control-1]` Mission Control 2.5 feature support matrix (platform limits), https://docs.nvidia.com/mission-control/docs/nmc-software-installation-guide/2.5.0/mission-control-feature-support-matrix.html (2.5, accessed 2026-12-06)
- `[mission_control-2]` Mission Control 2.5.0 release notes, https://docs.nvidia.com/mission-control/docs/systems-quick-start-guide/latest/nmc-release-notes.html (2.5.0, last updated 2026-11-30)
- `[mission_control-3]` Mission Control 2.5 installation guide: introduction, https://docs.nvidia.com/mission-control/docs/nmc-software-installation-guide/2.5.0/nmc-introduction.html (2.5, accessed 2026-12-06)
- `[mission_control-4]` Mission Control 2.5 admin guide: overview, https://docs.nvidia.com/mission-control/docs/systems-administration-guide/2.5.0/overview.html (2.5, accessed 2026-12-06)
- `[mission_control-5]` Mission Control 2.5 admin guide: autonomous hardware recovery, https://docs.nvidia.com/mission-control/docs/systems-administration-guide/2.5.0/autonomous-hardware-recovery.html (2.5, accessed 2026-12-06)
- `[mission_control-6]` Mission Control 2.5 admin guide: observability, https://docs.nvidia.com/mission-control/docs/systems-administration-guide/2.5.0/observability.html (2.5, accessed 2026-12-06)
- `[mission_control-7]` Mission Control 2.5 admin guide: leak detection, https://docs.nvidia.com/mission-control/docs/systems-administration-guide/2.5.0/leak-detection.html (2.5, accessed 2026-12-06)
- `[mission_control-8]` Mission Control 2.5 admin guide: NVLink partition management, https://docs.nvidia.com/mission-control/docs/systems-administration-guide/2.5.0/nvlink-partition-management.html (2.5, accessed 2026-12-06)
- `[mission_control-9]` Mission Control 2.5 installation guide: air-gapped installation, https://docs.nvidia.com/mission-control/docs/nmc-software-installation-guide/2.5.0/airgapped-installation/overview.html (2.5, accessed 2026-12-06)
- `[mission_control-10]` Mission Control 2.5 installation guide: OpenBao, https://docs.nvidia.com/mission-control/docs/nmc-software-installation-guide/2.5.0/gitops-components/openbao.html (2.5, accessed 2026-12-06)
- `[mission_control-12]` NVIDIA Mission Control product page, https://www.nvidia.com/en-us/data-center/mission-control/ (accessed 2026-12-06)
- `[mission_control-13]` Mission Control 2.5 admin guide: software stack, https://docs.nvidia.com/mission-control/docs/systems-administration-guide/2.5.0/software-stack.html (2.5, accessed 2026-12-06)
- `[mission_control-14]` Mission Control 2.5 admin guide: out-of-band management, https://docs.nvidia.com/mission-control/docs/systems-administration-guide/2.5.0/out-of-band-management.html (2.5, accessed 2026-12-06)
- `[netbox-1]` NetBox 4.7 release notes, https://netboxlabs.com/docs/netbox/release-notes/version-4.7 (4.7.0 (2026-09-02) to 4.7.6 (2026-11-24))
- `[netbox-2]` NetBox documentation home (feature overview), https://netboxlabs.com/docs/netbox/ (accessed 2026-12-06)
- `[netbox-3]` NetBox introduction: what NetBox is not, https://netboxlabs.com/docs/netbox/introduction/ (accessed 2026-12-06)
- `[netbox-6]` NetBox Labs pricing, https://netboxlabs.com/pricing/ (accessed 2026-12-06)
- `[netbox-7]` NetBox Discovery documentation, https://netboxlabs.com/docs/discovery/ (accessed 2026-12-06)
- `[netbox-8]` GitHub netbox-community/netbox, https://github.com/netbox-community/netbox (Apache-2.0, v4.7.6 (2026-11-24))
- `[netbox-19]` NetBox event rules, https://netboxlabs.com/docs/netbox/features/event-rules/ (accessed 2026-12-06)
- `[netbox-20]` NetBox custom scripts, https://netboxlabs.com/docs/netbox/customization/custom-scripts/ (accessed 2026-12-06)
- `[netbox-21]` NetBox configuration rendering, https://netboxlabs.com/docs/netbox/features/configuration-rendering/ (accessed 2026-12-06)
- `[netbox-22]` NetBox IPAM features, https://netboxlabs.com/docs/netbox/features/ipam/ (accessed 2026-12-06)
- `[netbox-26]` GitHub netbox-community/devicetype-library, https://github.com/netbox-community/devicetype-library (includes Dell, HPE, Lenovo, Supermicro, Nvidia, Mellanox; accessed 2026-12-06)
- `[netbox-31]` GitHub netboxlabs/netbox-branching plugin, https://github.com/netboxlabs/netbox-branching (v1.2.4 (2026-11-20))
- `[netbox-32]` GitHub netboxlabs/orb-agent, https://github.com/netboxlabs/orb-agent (Apache-2.0, v2.18.0 (2026-12-03))
- `[netbox-34]` NetBox synchronized data sources, https://netboxlabs.com/docs/netbox/features/synchronized-data/ (accessed 2026-12-06)
- `[netbox-35]` NetBox configuration context data, https://netboxlabs.com/docs/netbox/features/context-data/ (accessed 2026-12-06)
- `[nico-1]` NICo docs: NICo docs home (licence, repo move), https://docs.nvidia.com/infra-controller/documentation/home (v2.4, accessed 2026-12-06)
- `[nico-2]` NICo docs: What is NICo (architecture, components), https://docs.nvidia.com/infra-controller/documentation/overview/what-is-nico (v2.4, accessed 2026-12-06)
- `[nico-3]` NICo docs: NICo key capabilities, https://docs.nvidia.com/infra-controller/documentation/overview/key-capabilities (v2.4, accessed 2026-12-06)
- `[nico-4]` NICo docs: NICo scope and boundaries, https://docs.nvidia.com/infra-controller/documentation/overview/scope-and-boundaries (v2.4, accessed 2026-12-06)
- `[nico-5]` NICo docs: NICo Hardware Compatibility List, https://docs.nvidia.com/infra-controller/documentation/reference/hardware-compatibility-list (v2.4, accessed 2026-12-06)
- `[nico-6]` NICo docs: NICo v2.4 release notes, https://docs.nvidia.com/infra-controller/documentation/release-notes/2026/12/1 (v2.4, accessed 2026-12-06)
- `[nico-7]` NICo docs: NICo release policy, https://docs.nvidia.com/infra-controller/documentation/reference/release-policy (v2.4, accessed 2026-12-06)
- `[nico-8]` NICo docs: Ingesting hosts, https://docs.nvidia.com/infra-controller/documentation/provisioning-day-0/ingesting-hosts (v2.4, accessed 2026-12-06)
- `[nico-9]` NICo docs: Expected inventory, https://docs.nvidia.com/infra-controller/documentation/provisioning-day-0/expected-inventory (v2.4, accessed 2026-12-06)
- `[nico-11]` NICo docs: Firmware updates overview, https://docs.nvidia.com/infra-controller/documentation/operations-day-2/firmware-updates/overview (v2.4, accessed 2026-12-06)
- `[nico-12]` NICo docs: Configure firmware versions, https://docs.nvidia.com/infra-controller/documentation/operations-day-2/firmware-updates/configure-firmware-versions (v2.4, accessed 2026-12-06)
- `[nico-13]` NICo docs: Machine validation, https://docs.nvidia.com/infra-controller/documentation/provisioning-day-0/machine-validation (v2.4, accessed 2026-12-06)
- `[nico-14]` NICo docs: SKU validation, https://docs.nvidia.com/infra-controller/documentation/provisioning-day-0/sku-validation (v2.4, accessed 2026-12-06)
- `[nico-15]` NICo docs: Measured boot attestation, https://docs.nvidia.com/infra-controller/documentation/provisioning-day-0/measured-boot-attestation (v2.4, accessed 2026-12-06)
- `[nico-19]` NICo docs: Tenant lifecycle cleanup, https://docs.nvidia.com/infra-controller/documentation/operations-day-2/tenant-lifecycle-cleanup (v2.4, accessed 2026-12-06)
- `[nico-20]` NICo docs: DPU lifecycle management, https://docs.nvidia.com/infra-controller/documentation/operations-day-2/dpu-management/dpu-lifecycle-management (v2.4, accessed 2026-12-06)
- `[nico-21]` NICo docs: DPU extension service management, https://docs.nvidia.com/infra-controller/documentation/operations-day-2/dpu-management/dpu-extension-service-management (v2.4, accessed 2026-12-06)
- `[nico-22]` NICo docs: InfiniBand partitioning, https://docs.nvidia.com/infra-controller/documentation/configuration-day-1/infini-band/infini-band-partitioning (v2.4, accessed 2026-12-06)
- `[nico-25]` NICo docs: DNS, https://docs.nvidia.com/infra-controller/documentation/configuration-day-1/dns (v2.4, accessed 2026-12-06)
- `[nico-26]` NICo docs: IP resource pools, https://docs.nvidia.com/infra-controller/documentation/operations-day-2/ip-resource-pools (v2.4, accessed 2026-12-06)
- `[nico-27]` NICo docs: Sizing and scale guidance, https://docs.nvidia.com/infra-controller/documentation/getting-started/sizing-and-scale-guidance (v2.4, accessed 2026-12-06)
- `[nico-29]` NICo docs: Organization permissions (roles, IdP), https://docs.nvidia.com/infra-controller/documentation/configuration-day-1/organization-permissions (v2.4, accessed 2026-12-06)
- `[nico-30]` NICo docs: SSH console setup and access, https://docs.nvidia.com/infra-controller/documentation/configuration-day-1/ssh-console-setup-and-access (v2.4, accessed 2026-12-06)
- `[nico-34]` NICo docs: Metrics and dashboards, https://docs.nvidia.com/infra-controller/documentation/operations-day-2/observability/metrics-and-dashboards (v2.4, accessed 2026-12-06)
- `[nico-36]` NICo docs: Logging, https://docs.nvidia.com/infra-controller/documentation/operations-day-2/observability/logging (v2.4, accessed 2026-12-06)
- `[nico-37]` NICo docs: nicocli reference (incl. audit), https://docs.nvidia.com/infra-controller/documentation/operations-day-2/nicocli-reference (v2.4, accessed 2026-12-06)
- `[nico-38]` NICo docs: Ansible collection, https://docs.nvidia.com/infra-controller/documentation/automation/ansible-collection/getting-started (v2.4, accessed 2026-12-06)
- `[nico-40]` NICo docs: Leak detection and handling, https://docs.nvidia.com/infra-controller/documentation/operations-day-2/leak-detection-handling (v2.4, accessed 2026-12-06)
- `[nico-41]` NICo docs: NVLink partitioning, https://docs.nvidia.com/infra-controller/documentation/operations-day-2/nv-link-partitioning (v2.4, accessed 2026-12-06)
- `[nico-42]` NICo GitHub releases (v2.4.1), https://github.com/dsx-ai-factory/infra-controller/releases (v2.4.1 released 2026-12-04)
- `[nico-43]` NICo docs: Network security groups, https://docs.nvidia.com/infra-controller/documentation/operations-day-2/network-security-groups (v2.4, accessed 2026-12-06)
- `[nico-44]` NICo docs: VPC network virtualization, https://docs.nvidia.com/infra-controller/documentation/operations-day-2/managing-vp-cs/vpc-network-virtualization (v2.4, accessed 2026-12-06)
- `[nico-47]` NICo docs: Rack-level administration, https://docs.nvidia.com/infra-controller/documentation/operations-day-2/rack-level-administration (v2.4, accessed 2026-12-06)
- `[nico-48]` NICo docs: Tenant management, https://docs.nvidia.com/infra-controller/documentation/configuration-day-1/tenant-management (v2.4, accessed 2026-12-06)
- `[nico-51]` NICo docs: NICo MCP server, https://docs.nvidia.com/infra-controller/documentation/operations-day-2/ni-co-mcp-server (v2.4, accessed 2026-12-06)
- `[nico-54]` NICo docs: Traces (OpenTelemetry), https://docs.nvidia.com/infra-controller/documentation/operations-day-2/observability/traces (v2.4, accessed 2026-12-06)
- `[nico-57]` NICo docs: Repair workflows overview, https://docs.nvidia.com/infra-controller/documentation/operations-day-2/repair-workflows/overview (v2.4, accessed 2026-12-06)
- `[nn-1]` Cumulus Linux (latest) What's New, https://docs.nvidia.com/networking-ethernet-software/cumulus-linux/Whats-New/ (5.19.0 LTS, accessed 2026-12-06)
- `[nn-2]` Cumulus Linux 5.16 User Guide (contents: ZTP, ONIE, NVUE API, PTM, DHCP, RoCE, EVPN, AAA, OTEL, gNMI), https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-516/ (5.16, accessed 2026-12-06)
- `[nn-3]` Cumulus Linux 5.16 What's New, https://docs.nvidia.com/networking-ethernet-software/cumulus-linux-516/Whats-New/ (5.16.0-5.16.8, accessed 2026-12-06)
- `[nn-4]` NetQ 5.3 What's New, https://docs.nvidia.com/networking-ethernet-software/cumulus-netq/Whats-New/ (5.3.0, accessed 2026-12-06)
- `[nn-5]` NetQ 5.3 User Guide (contents), https://docs.nvidia.com/networking-ethernet-software/cumulus-netq-53/ (5.3, accessed 2026-12-06)
- `[nn-6]` NetQ 5.3: Before You Install (deployment types and scale), https://docs.nvidia.com/networking-ethernet-software/cumulus-netq-53/Installation-Management/Install-NetQ/Before-You-Install/ (5.3, accessed 2026-12-06)
- `[nn-7]` NetQ 5.3: Lifecycle Management, https://docs.nvidia.com/networking-ethernet-software/cumulus-netq-53/Lifecycle-Management/ (5.3, accessed 2026-12-06)
- `[nn-8]` NetQ 5.3: Validation Tests Reference, https://docs.nvidia.com/networking-ethernet-software/cumulus-netq-53/Validate-Operations/Validation-Checks/ (5.3, accessed 2026-12-06)
- `[nn-9]` NetQ 5.3: Cable Validations, https://docs.nvidia.com/networking-ethernet-software/cumulus-netq-53/Validate-Operations/Cable-Validations/ (5.3, accessed 2026-12-06)
- `[nn-10]` NetQ 5.1 What's New (Spectrum-X RA 2.1 validation), https://docs.nvidia.com/networking-ethernet-software/cumulus-netq-51/Whats-New (5.1, accessed 2026-12-06)
- `[nn-11]` NVIDIA guide: NVUE Automation with Ansible (nvidia.nvue collection), https://docs.nvidia.com/networking-ethernet-software/guides/Data-Center-Network-Automation-Ansible-Deployment-Guide/NVUE-Automation-with-Ansible (accessed 2026-12-06)
- `[nn-12]` Cumulus Linux Perpetual Licenses General Questions, https://docs.nvidia.com/networking-ethernet-software/knowledge-base/Support/Licensing/Perpetual-Licenses-General-Questions (accessed 2026-12-06)
- `[nn-13]` Cumulus Linux End User License Agreement, https://docs.nvidia.com/networking-ethernet-software/knowledge-base/Support/Licensing/Cumulus-Linux-EULA (accessed 2026-12-06)
- `[nn-15]` SHI reseller listing: Cumulus Linux License (third-party price), https://www.de.shi.com/product/44865022/Cumulus-Linux-License (accessed 2026-12-06)
- `[nvo-1]` GPU Operator Release Notes (latest), https://docs.nvidia.com/datacenter/cloud-native/gpu-operator/latest/release-notes.html (26.7.3, accessed 2026-12-06)
- `[nvo-2]` GPU Operator: About the Operator (overview, licence), https://docs.nvidia.com/datacenter/cloud-native/gpu-operator/latest/overview.html (26.7, accessed 2026-12-06)
- `[nvo-3]` GPU Operator: Platform Support, https://docs.nvidia.com/datacenter/cloud-native/gpu-operator/latest/platform-support.html (26.7, accessed 2026-12-06)
- `[nvo-4]` GPU Operator: GPU Driver Upgrades, https://docs.nvidia.com/datacenter/cloud-native/gpu-operator/latest/gpu-driver-upgrades.html (26.7, accessed 2026-12-06)
- `[nvo-5]` GPU Operator documentation index (MIG, time-slicing, DRA, KubeVirt, air-gapped, CDI), https://docs.nvidia.com/datacenter/cloud-native/gpu-operator/latest/index.html (26.7, accessed 2026-12-06)
- `[nvo-6]` NVIDIA/gpu-operator GitHub releases, https://github.com/NVIDIA/gpu-operator/releases (v26.7.3 published 2026-11-17)
- `[nvo-7]` Network Operator v26.10.0 Release Notes, https://docs.nvidia.com/networking/display/kubernetes26100/release-notes.html (v26.10.0, last updated 2026-11-22)
- `[nvo-8]` Network Operator v26.1.0 Release Notes, https://docs.nvidia.com/networking/display/kubernetes2610/release-notes.html (v26.1.0, last updated 2026-03-31)
- `[nvo-9]` Mellanox/nic-configuration-operator README, https://github.com/Mellanox/nic-configuration-operator (network-operator-v26.10.0 tag 2026-11-17)
- `[nvo-10]` DRA Driver for NVIDIA GPUs README, https://github.com/kubernetes-sigs/dra-driver-nvidia-gpu (v0.5.1 published 2026-10-12)
- `[nvo-11]` DRA Driver for NVIDIA GPUs v0.5.0 release notes, https://github.com/kubernetes-sigs/dra-driver-nvidia-gpu/releases/tag/v0.5.0 (2026-08-19)
- `[nvo-12]` NVIDIA/dcgm-exporter README and default-counters.csv, https://github.com/NVIDIA/dcgm-exporter (4.10.0 published 2026-11-30)
- `[nvo-13]` Mellanox/network-operator GitHub repository, https://github.com/Mellanox/network-operator (v26.10.0 2026-11-17; v26.10.1-rc.2 2026-12-02)
- `[openchami-1]` OpenCHAMI home, https://openchami.org/ (accessed 2026-12-06)
- `[openchami-2]` OpenCHAMI software architecture overview, https://openchami.org/docs/architecture/%EF%B8%8F-openchami-software-architecture-overview/ (accessed 2026-12-06)
- `[openchami-3]` OpenCHAMI tutorial (quadlet deployment, static discovery, iPXE + SquashFS live root, CoreDHCP/CoreDNS, step-ca), https://openchami.org/docs/tutorial/ (accessed 2026-12-06)
- `[openchami-4]` Magellan README (Redfish scan, inventory, firmware update, power, BMC settings, PDU inventory), https://github.com/OpenCHAMI/magellan (v0.10.0 2026-12-02)
- `[openchami-5]` SMD README (State Management Database; MIT), https://github.com/OpenCHAMI/smd (v2.20.5 2026-08-05)
- `[openchami-6]` BSS README (Boot Script Service), https://github.com/OpenCHAMI/bss (v1.32.4 2026-11-06)
- `[openchami-7]` OpenCHAMI cloud-init server README, https://github.com/OpenCHAMI/cloud-init (v1.4.15 2026-11-10)
- `[openchami-8]` coresmd README (CoreDHCP/CoreDNS plugins backed by SMD; MIT), https://github.com/OpenCHAMI/coresmd (v0.7.2 2026-10-26)
- `[openchami-9]` image-builder README (buildah layered images; base and Ansible layers), https://github.com/OpenCHAMI/image-builder (accessed 2026-12-06)
- `[openchami-10]` power-control (PCS) README, https://github.com/OpenCHAMI/power-control (v2.15.0 2026-11-30)
- `[openchami-12]` OpenCHAMI release (quadlet RPM) README and deployment methods, https://github.com/OpenCHAMI/release (v0.2.1 2026-11-03)
- `[openchami-13]` remote-console README (conman wrapper), https://github.com/OpenCHAMI/remote-console (accessed 2026-12-06)
- `[openchami-14]` firmware-updater README (campaigns, jobs, OCI firmware images), https://github.com/OpenCHAMI/firmware-updater (accessed 2026-12-06)
- `[openchami-16]` OpenCHAMI docs index (guides incl. Install Slurm, Deploy OpenHPC), https://openchami.org/docs/ (accessed 2026-12-06)
- `[rafay-1]` Rafay: GPU PaaS for Service Providers, https://rafay.co/platform/gpu-paas-for-service-providers (accessed 2026-12-06)
- `[rafay-2]` Rafay: Pricing, https://rafay.co/pricing (accessed 2026-12-06)
- `[rafay-3]` Rafay: Bare Metal GPUs as a Service (BMaaS), https://rafay.co/solutions/rafay-powered-bare-metal-gpus-as-a-service-bmaas (accessed 2026-12-06)
- `[rafay-4]` Rafay: Services you can launch, https://rafay.co/solutions/services-you-can-launch (accessed 2026-12-06)
- `[rafay-5]` Rafay: Slurm as a Service (Slinky on Kubernetes), https://rafay.co/solutions/rafay-powered-slurm-as-a-service (accessed 2026-12-06)
- `[rafay-6]` Rafay: GPU Platform as a Service, https://rafay.co/gpu-platform-as-a-service/ (accessed 2026-12-06)
- `[rafay-7]` NVIDIA partner-validated: Rafay Platform with the NVIDIA GPU Operator, https://docs.nvidia.com/datacenter/cloud-native/partner-validated/latest/rafay.html (Rafay MKS 3.1 + GPU Operator v26.3.1, validated June 2026)
- `[rafay-8]` Cisco white paper: Transform Cisco AI PODs into a self-service GPU cloud (Rafay), https://www.cisco.com/c/en/us/solutions/collateral/artificial-intelligence/infrastructure/ai-pods-rafay-wp.html (accessed 2026-12-06)
- `[rafay-9]` Rafay blog: Accelerating the AI Factory, Rafay and NVIDIA NCX Infra Controller (NICo), https://docs.rafay.co/blog/2026/03/17/accelerating-the-ai-factory-rafay--nvidia-ncx-infra-controller-nico/ (2026-03-17; docs.rafay.co login-gated on 2026-12-06, read via search excerpt)
- `[rafay-10]` Rafay docs: Self-hosted controller, air-gapped overview, https://docs.rafay.co/selfhosted/airgapped/overview/ (login-gated on 2026-12-06, read via search excerpt)
- `[rafay-11]` Rafay docs: SSO overview (SAML 2.0), https://docs.rafay.co/integrations/sso/overview (login-gated on 2026-12-06, read via search excerpt)
- `[rafay-12]` GitHub: RafaySystems/terraform-provider-rafay, https://github.com/RafaySystems/terraform-provider-rafay (v1.1.70, 2026-12-01)
- `[rafay-13]` Rafay docs: Architecture (RBAC, audit trail), https://docs.rafay.co/intro/architecture/ (login-gated on 2026-12-06, read via search excerpt)
- `[runai-1]` NVIDIA blog: NVIDIA Run:ai is now open source as part of NVIDIA DSX AI Factory Platform, https://developer.nvidia.com/blog/nvidia-runai-is-now-open-source-as-part-of-nvidia-dsx-ai-factory-platform/ (2026-10-13)
- `[runai-2]` GitHub: dsx-ai-factory/run-ai README, https://github.com/dsx-ai-factory/run-ai (release 3.0.26, 2026-11-16; Apache-2.0)
- `[runai-3]` NVIDIA Run:ai self-hosted support matrix, https://docs.nvidia.com/run-ai/self-hosted/documentation/installation-and-configuration/support-matrix (v3.0, accessed 2026-12-06)
- `[runai-4]` NVIDIA Run:ai service reference, https://docs.nvidia.com/run-ai/self-hosted/documentation/development/service-reference (v3.0, accessed 2026-12-06)
- `[runai-5]` GitHub: kai-scheduler/KAI-Scheduler, https://github.com/kai-scheduler/KAI-Scheduler (v0.19.1, 2026-12-01; Apache-2.0)
- `[runai-7]` Run:ai docs: Network topology-aware scheduling, https://run-ai-docs.nvidia.com/self-hosted/platform-management/aiinitiatives/resources/topology-aware-scheduling (accessed 2026-12-06)
- `[runai-10]` Run:ai docs: Reports (consumption reports), https://run-ai-docs.nvidia.com/self-hosted/2.25/platform-management/monitor-performance/reports (v2.25, accessed 2026-12-06)
- `[slurm-1]` Slurm 25.11 release notes, https://github.com/SchedMD/slurm/blob/slurm-25-11-0-1/RELEASE_NOTES.md (25.11.0, 2025-11-06)
- `[slurm-2]` Slurm 26.05 release notes, https://github.com/SchedMD/slurm/blob/slurm-26-05-6-1/RELEASE_NOTES.md (26.05.6, 2026-11-10)
- `[slurm-3]` Slurm 26.11 release notes, https://github.com/SchedMD/slurm/blob/slurm-26-11-0-1/RELEASE_NOTES.md (26.11.0, tagged 2026-11-24)
- `[slurm-4]` Slurm docs: Generic Resource (GRES) scheduling (GPU, MPS, MIG, sharding), https://slurm.schedmd.com/gres.html (26.11, accessed 2026-12-06)
- `[slurm-7]` Slurm docs: Power saving guide, https://slurm.schedmd.com/power_save.html (26.11, accessed 2026-12-06)
- `[slurm-10]` Slurm docs: acct_gather.conf (energy IPMI/XCC/GPU, OFED, InfluxDB), https://slurm.schedmd.com/acct_gather.conf.html (26.11, accessed 2026-12-06)
- `[slurm-11]` Slurm docs: Federated scheduling, https://slurm.schedmd.com/federation.html (26.11, accessed 2026-12-06)
- `[slurm-12]` Slurm docs: Quick Start Administrator Guide (backup controller HA), https://slurm.schedmd.com/quickstart_admin.html (26.11, accessed 2026-12-06)
- `[slurm-13]` Slurm docs: Upgrade guide (release cycle, compatibility window), https://slurm.schedmd.com/upgrades.html (26.11, accessed 2026-12-06)
- `[slurm-15]` Slurm docs: Platforms, https://slurm.schedmd.com/platforms.html (26.11, accessed 2026-12-06)
- `[slurm-16]` Slurm COPYING (licence), https://github.com/SchedMD/slurm/blob/master/COPYING (accessed 2026-12-06)
- `[slurm-17]` SchedMD: Slurm support and development services, https://www.schedmd.com/slurm-support/our-services/ (accessed 2026-12-06)
- `[slurm-18]` GitHub: SlinkyProject/slurm-operator README, https://github.com/SlinkyProject/slurm-operator (v1.3.0, 2026-11-19; Apache-2.0)
- `[slurm-19]` GitHub: SlinkyProject organisation (slurm-exporter, slurm-bridge, slurm-client, containers), https://github.com/SlinkyProject (accessed 2026-12-06)
- `[slurm-20]` GitHub: nebius/soperator README, https://github.com/nebius/soperator (4.1.18, 2026-11-05; Apache-2.0)
- `[slurm-21]` Soperator docs: limitations, https://github.com/nebius/soperator/blob/main/docs/limitations.md (accessed 2026-12-06)
- `[slurm-22]` Soperator docs: active checks, https://github.com/nebius/soperator/blob/main/docs/active-checks.md (accessed 2026-12-06)
- `[slurm-23]` Soperator docs: passive checks, https://github.com/nebius/soperator/blob/main/docs/passive-checks.md (accessed 2026-12-06)
- `[slurm-24]` Soperator docs: network topology, https://github.com/nebius/soperator/blob/main/docs/topology.md (accessed 2026-12-06)
- `[slurm-25]` Soperator helm chart: soperator-activechecks values (dcgmi-diag-r3, nccl-tests), https://github.com/nebius/soperator/blob/main/helm/soperator-activechecks/values.yaml (accessed 2026-12-06)
- `[spectro-1]` Palette release notes, https://docs.spectrocloud.com/release-notes/ (4.10.48 (2026-11-26), accessed 2026-12-06)
- `[spectro-3]` Palette docs: MAAS architecture, https://docs.spectrocloud.com/clusters/data-center/maas/architecture/ (accessed 2026-12-06)
- `[spectro-5]` Spectro Cloud: Palette editions and pricing models, https://spectrocloud.com/palette-editions (accessed 2026-12-06)
- `[spectro-7]` PaletteAI docs home, https://docs.palette-ai.com/ (v1.4.x, accessed 2026-12-06)
- `[spectro-8]` PaletteAI release notes, https://docs.palette-ai.com/docs/release-notes/ (1.4.3 (2026-11-06), accessed 2026-12-06)
- `[spectro-9]` PaletteAI docs: What is PaletteAI, https://docs.palette-ai.com/docs/what-is-paletteai/ (accessed 2026-12-06)
- `[spectro-10]` Palette docs: overview and sections, https://docs.spectrocloud.com/palette/ (accessed 2026-12-06)
- `[spectro-11]` Palette docs: Automation (CLI, Go SDK, Terraform, Crossplane, MCP), https://docs.spectrocloud.com/automation/ (accessed 2026-12-06)
- `[spectro-13]` Palette docs: AI workloads, https://docs.spectrocloud.com/ai-workloads/ (accessed 2026-12-06)
- `[spectro-14]` Palette docs: Edge, https://docs.spectrocloud.com/clusters/edge/ (accessed 2026-12-06)
- `[spectro-15]` Palette docs: Edge Trusted Boot, https://docs.spectrocloud.com/clusters/edge/trusted-boot/ (accessed 2026-12-06)
- `[spectro-16]` Palette docs: Audit logs, https://docs.spectrocloud.com/audit-logs/ (accessed 2026-12-06)
- `[spectro-17]` Palette docs (legacy 4.3): OS patching, https://version-4-3.legacy.docs.spectrocloud.com/clusters/cluster-management/os-patching (4.3 legacy docs, accessed 2026-12-06)
- `[spectro-20]` Palette docs (preview build): About Free Tier, https://deploy-preview-1828--docs-spectrocloud.netlify.app/getting-started/palette-freemium (docs preview build, accessed 2026-12-06)
- `[spectro-21]` Spectro Cloud docs landing (Palette, VerteX, PaletteAI, VMO, VM Launchpad), https://docs.spectrocloud.com/ (accessed 2026-12-06)
- `[spectro-22]` GitHub spectrocloud/cluster-api-provider-maas, https://github.com/spectrocloud/cluster-api-provider-maas (Apache-2.0, v0.9.0-fork-spectro-4.10.48.0 (2026-12-03))
- `[spectro-23]` GitHub spectrocloud/terraform-provider-spectrocloud, https://github.com/spectrocloud/terraform-provider-spectrocloud (MPL-2.0, v0.30.8 (2026-12-04))
- `[spectro-25]` AWS Marketplace: Spectro Cloud PaletteAI - SaaS pricing, https://aws.amazon.com/marketplace/pp/prodview-gapna2fkbyvys (accessed 2026-12-06)
- `[tinkerbell-1]` Tinkerbell repository README, https://github.com/tinkerbell/tinkerbell (main, accessed 2026-12-06)
- `[tinkerbell-2]` Tinkerbell v0.26.0 release notes, https://github.com/tinkerbell/tinkerbell/releases/tag/v0.26.0 (2026-11-13)
- `[tinkerbell-3]` Tinkerbell: Auto discovery, https://github.com/tinkerbell/tinkerbell/blob/main/docs/technical/AUTO_DISCOVERY.md (accessed 2026-12-06)
- `[tinkerbell-4]` Tinkerbell: Auto enrollment, https://github.com/tinkerbell/tinkerbell/blob/main/docs/technical/AUTO_ENROLLMENT.md (accessed 2026-12-06)
- `[tinkerbell-5]` Tinkerbell: Hardware inventory, https://github.com/tinkerbell/tinkerbell/blob/main/docs/technical/HARDWARE_INVENTORY.md (accessed 2026-12-06)
- `[tinkerbell-6]` Tinkerbell: Rufio, https://github.com/tinkerbell/tinkerbell/blob/main/docs/technical/rufio/README.md (accessed 2026-12-06)
- `[tinkerbell-7]` Tinkerbell Rufio Task API (task.go), https://github.com/tinkerbell/tinkerbell/blob/main/api/v1alpha1/bmc/task.go (accessed 2026-12-06)
- `[tinkerbell-8]` Tinkerbell Rufio Machine API (machine.go, providers), https://github.com/tinkerbell/tinkerbell/blob/main/api/v1alpha1/bmc/machine.go (accessed 2026-12-06)
- `[tinkerbell-9]` Tinkerbell: Second Star (serial over SSH), https://github.com/tinkerbell/tinkerbell/blob/main/docs/technical/SECONDSTAR.md (accessed 2026-12-06)
- `[tinkerbell-11]` Tinkerbell: Layer 3 provisioning (ISO boot), https://github.com/tinkerbell/tinkerbell/blob/main/docs/technical/L3_ISO_SUPPORT.md (accessed 2026-12-06)
- `[tinkerbell-12]` Tinkerbell: CaptainOS, https://github.com/tinkerbell/tinkerbell/blob/main/docs/technical/CAPTAINOS.md (accessed 2026-12-06)
- `[tinkerbell-13]` Tinkerbell: TLS termination, https://github.com/tinkerbell/tinkerbell/blob/main/docs/technical/TLS_TERMINATION.md (accessed 2026-12-06)
- `[tinkerbell-14]` Tinkerbell Smee: Use an existing DHCP service, https://github.com/tinkerbell/tinkerbell/blob/main/docs/technical/smee/DHCP.md (accessed 2026-12-06)
- `[tinkerbell-15]` Tinkerbell actions repository (image2disk, oci2disk, writefile, cexec...), https://github.com/tinkerbell/actions (last push 2026-10-21)
- `[tinkerbell-16]` Tinkerbell docs: Templates, https://tinkerbell.org/docs/v0.22/concepts/templates/ (docs v0.22)
- `[tinkerbell-17]` Tinkerbell Hook (HookOS), https://github.com/tinkerbell/hook (v0.11.1 2025-08-07; 'latest' 2026-02-03)
- `[tinkerbell-18]` Cluster API Provider Tinkerbell (CAPT), https://github.com/tinkerbell/cluster-api-provider-tinkerbell (accessed 2026-12-06)
- `[tinkerbell-19]` Tinkerbell RELEASING.md, https://github.com/tinkerbell/tinkerbell/blob/main/docs/RELEASING.md (accessed 2026-12-06)
- `[tinkerbell-20]` Tinkerbell UI README, https://github.com/tinkerbell/tinkerbell/blob/main/ui/README.md (accessed 2026-12-06)
- `[tinkerbell-21]` Tinkerbell docs: Cloud-init integration, https://tinkerbell.org/docs/v0.22/integrations/cloudinit/ (docs v0.22)
- `[tinkerbell-22]` Tinkerbell docs: Hardware, https://tinkerbell.org/docs/v0.22/concepts/hardware/ (docs v0.22)
- `[ufm-1]` NVIDIA UFM platform product page (Telemetry / Enterprise / Cyber-AI), https://www.nvidia.com/en-us/networking/infiniband/ufm/ (accessed 2026-12-06)
- `[ufm-2]` UFM Enterprise User Manual v6.26.1: Changes and New Features, https://networking-docs.nvidia.com/ufmenterpriseum/6.26.1/changes-and-new-features (v6.26.1, last updated 2026-08-27)
- `[ufm-3]` UFM Enterprise User Manual v6.24.1: Changes and New Features, https://networking-docs.nvidia.com/ufmenterpriseum/6241/Changes+and+New+Features (v6.24.1, last updated 2026-09-22)
- `[ufm-4]` UFM Enterprise User Manual v6.24.1 (contents, licensing/evaluation), https://networking-docs.nvidia.com/ufmenterpriseum/6241/ (v6.24.1, accessed 2026-12-06)
- `[ufm-6]` UFM Enterprise User Manual v6.24.1: UFM Plugins, https://networking-docs.nvidia.com/ufmenterpriseum/6241/UFM+Plugins (v6.24.1, accessed 2026-12-06)
- `[ufm-7]` UFM Enterprise REST API Guide v6.26.1 (contents), https://networking-docs.nvidia.com/ufmenterpriserestapi/6.26.1/ (v6.26.1, accessed 2026-12-06)
- `[ufm-8]` UFM Enterprise REST API Guide v6.26.1: Actions REST API, https://networking-docs.nvidia.com/ufmenterpriserestapi/6.26.1/actions-rest-api (v6.26.1, accessed 2026-12-06)
- `[ufm-9]` UFM Enterprise User Manual v6.26.1: Manage Users (roles), https://networking-docs.nvidia.com/ufmenterpriseum/6.26.1/manage-users (v6.26.1, accessed 2026-12-06)
- `[ufm-10]` UFM Enterprise User Manual v6.26.1: Authentication Methods, https://networking-docs.nvidia.com/ufmenterpriseum/6.26.1/authentication-methods (v6.26.1, accessed 2026-12-06)
- `[ufm-11]` UFM Enterprise User Manual v6.26.1: UFM-SLURM Integration, https://networking-docs.nvidia.com/ufmenterpriseum/6.26.1/ufm-slurm-integration (v6.26.1, accessed 2026-12-06)
- `[ufm-12]` UFM Enterprise User Manual v6.26.1: NDT Plugin, https://networking-docs.nvidia.com/ufmenterpriseum/6.26.1/ndt-plugin (v6.26.1, accessed 2026-12-06)
- `[ufm-13]` UFM Enterprise User Manual v6.26.1: NVLink Plugin, https://networking-docs.nvidia.com/ufmenterpriseum/6.26.1/nvlink-plugin (v6.26.1, accessed 2026-12-06)
- `[ufm-14]` UFM Cable Validation Tool: Introduction, https://networking-docs.nvidia.com/cablevalidationtool/191/introduction (v1.9.1 doc (releases to 2.1.1 listed), last updated 2026-06-08)
- `[ufm-15]` UFM Telemetry Documentation v1.25.1: Overview / Prometheus endpoint, https://networking-docs.nvidia.com/ufmtelemetryum/1251/prometheus-endpoint-support (v1.25.1, accessed 2026-12-06)
- `[ufm-16]` UFM Telemetry Documentation v1.24.2 (PDF), https://docs.nvidia.com/networking/display/nvidia-ufm-telemetry-documentation-v1-24-2.pdf (v1.24.2, accessed 2026-12-06)
- `[ufm-17]` UFM Cyber-AI Documentation v2.6.3: Cyber-AI Analytics, https://docs.nvidia.com/networking/display/ufmcyberaiv263/Cyber-AI+Analytics (v2.6.3 (latest seen v2.14.1), accessed 2026-12-06)
- `[ufm-18]` UFM Enterprise Appliance Gen 3.5 (XDR DC) Hardware User Manual, https://docs.nvidia.com/networking/display/ufmenterprisexdrdchwum (last updated 2025-12-01)
- `[ufm-19]` UFM Enterprise REST API Guide: Topology Compare REST API, https://networking-docs.nvidia.com/ufmenterpriserestapi/6200/topology-compare-rest-api (v6.20.0, accessed 2026-12-06)
- `[ufm-20]` UFM Enterprise REST API Guide v6.24.2: PKey GUIDs REST API, https://docs.nvidia.com/networking/display/ufmenterpriserestapiv6242/PKey-GUIDs-Rest-API (v6.24.2, accessed 2026-12-06)
- `[ufm-21]` Mellanox/ufm_sdk_3.0 GitHub repository (UFM SDK and plugins), https://github.com/Mellanox/ufm_sdk_3.0 (BSD-3-Clause, accessed 2026-12-06)
- `[ufm-22]` UFM Enterprise User Manual v6.23.11 LTS (2025 LTS U1), https://docs.nvidia.com/networking/display/ufmenterpriseumv62311/Appendix---UFM-SLURM-Integration (v6.23.11 LTS, accessed 2026-12-06)
- `[warewulf-1]` Warewulf User Guide (index, quickstarts EL/SUSE/Debian, wwctl command reference), https://warewulf.org/docs/main/ (main, accessed 2026-12-06)
- `[warewulf-2]` Warewulf: Feature status, https://warewulf.org/docs/main/getting-started/feature-status.html (main, accessed 2026-12-06)
- `[warewulf-3]` Warewulf: IPMI, https://warewulf.org/docs/main/nodes/ipmi.html (main, accessed 2026-12-06)
- `[warewulf-4]` Warewulf: Disks (tech preview, provision-to-disk), https://warewulf.org/docs/main/nodes/disks.html (main, accessed 2026-12-06)
- `[warewulf-5]` Warewulf: REST API, https://warewulf.org/docs/main/server/api.html (main, accessed 2026-12-06)
- `[warewulf-6]` Warewulf: Cluster nodes (discoverable, import/export YAML, ranges), https://warewulf.org/docs/main/nodes/nodes.html (main, accessed 2026-12-06)
- `[warewulf-7]` Warewulf: Introduction, https://warewulf.org/docs/main/getting-started/introduction.html (main, accessed 2026-12-06)
- `[warewulf-8]` Warewulf v4.7.0 release notes (TLS, mig overlay, wwctl upgrade), https://warewulf.org/docs/main/release/v4.7.0.html (v4.7.0)
- `[warewulf-9]` Warewulf: Node network (bonds, VLAN, IPoIB), https://warewulf.org/docs/main/nodes/network.html (main, accessed 2026-12-06)
- `[warewulf-11]` CIQ: Warewulf Pro, https://ciq.com/products/warewulf/ (accessed 2026-12-06)
- `[warewulf-12]` Warewulf GitHub releases, https://github.com/warewulf/warewulf/releases (v4.7.2 2026-11-04)
- `[warewulf-13]` Warewulf LICENSE.md (BSD-style, LBNL), https://github.com/warewulf/warewulf/blob/main/LICENSE.md (main, accessed 2026-12-06)
- `[xcat-1]` xcat.org home (2.20.0 released; Confluent successor), https://xcat.org/ (accessed 2026-12-06)
- `[xcat-2]` xcat-core README: 'The xCAT sunset was only a quick eclipse' (Consortium statement), https://github.com/xcat2/xcat-core (master, accessed 2026-12-06)
- `[xcat-3]` xCAT 2.20.0 release (IPv6-only provisioning, SELinux, upstream iPXE, UEFI Secure Boot on x86_64), https://github.com/xcat2/xcat-core/releases/tag/2.20.0 (2026-11-13)
- `[xcat-4]` xCAT docs: Features, https://xcat-docs.readthedocs.io/en/latest/overview/features.html (latest, accessed 2026-12-06)
- `[xcat-5]` xCAT docs: Differentiators (scale, EPL licence, IBM paid support, architectures), https://xcat-docs.readthedocs.io/en/latest/overview/differentiators.html (latest, accessed 2026-12-06)
- `[xcat-6]` xCAT docs: hardware management (rpower, rcons, rinv, rvitals, rflash, rspconfig, reventlog, rbeacon), https://xcat-docs.readthedocs.io/en/latest/guides/admin-guides/manage_clusters/ppc64le/management/index.html (latest, accessed 2026-12-06)
- `[xcat-7]` xCAT server plugins (redfish.pm, ipmi.pm, openbmc.pm, hpilo.pm, onie.pm, pdu.pm, toolscenter.pm, switchdiscover.pm), https://github.com/xcat2/xcat-core/tree/master/xCAT-server/lib/xcat/plugins (master, accessed 2026-12-06)
- `[xcat-8]` xCAT man: bmcdiscover, https://xcat-docs.readthedocs.io/en/latest/guides/admin-guides/references/man1/bmcdiscover.1.html (latest)
- `[xcat-10]` xCAT man: renergy, https://xcat-docs.readthedocs.io/en/latest/guides/admin-guides/references/man1/renergy.1.html (latest)
- `[xcat-12]` xCAT docs: NVIDIA GPU (CUDA node deploy, driver update, nvidia-smi management), https://xcat-docs.readthedocs.io/en/latest/advanced/gpu/nvidia/index.html (latest)
- `[xcat-13]` xCAT docs: InfiniBand (MLNX_OFED install, IB switch config, UFM config, firmware updates), https://xcat-docs.readthedocs.io/en/latest/advanced/networks/infiniband/index.html (latest)
- `[xcat-14]` xCAT docs: ONIE switches / Cumulus Linux (install, ZTP, manage, upgrade), https://xcat-docs.readthedocs.io/en/latest/advanced/networks/onie_switches/os_cumulus/index.html (latest)
- `[xcat-15]` xCAT docs: switch-based discovery, https://xcat-docs.readthedocs.io/en/latest/guides/admin-guides/manage_clusters/common/discover/switch_discovery.html (latest)
- `[xcat-16]` xCAT docs: High available management node, https://xcat-docs.readthedocs.io/en/latest/advanced/hamn/high_available_management_node.html (latest)
- `[xcat-17]` xCAT docs: Hierarchical clusters (service nodes), https://xcat-docs.readthedocs.io/en/latest/advanced/hierarchy/index.html (latest)
- `[xcat-20]` xCAT docs: PDU management, https://xcat-docs.readthedocs.io/en/latest/advanced/pdu/index.html (latest)
- `[xcat-23]` xCAT man: xdsh / updatenode, https://xcat-docs.readthedocs.io/en/latest/guides/admin-guides/references/man1/updatenode.1.html (latest)
- `[xcat-24]` xCAT man: genimage / packimage, https://xcat-docs.readthedocs.io/en/latest/guides/admin-guides/references/man1/genimage.1.html (latest)
- `[xcat-25]` xCAT man: rollupdate, https://xcat-docs.readthedocs.io/en/latest/guides/admin-guides/references/man1/rollupdate.1.html (latest)
- `[xcat-26]` Confluent GitHub repo (Apache-2.0), https://github.com/lenovo/confluent (4.0.0 2026-10-14; tags to 4.0.3)
- `[xcat-29]` xCAT docs: Security (SSL channel, policy table, auditlog), https://xcat-docs.readthedocs.io/en/latest/advanced/security/security.html (latest)
