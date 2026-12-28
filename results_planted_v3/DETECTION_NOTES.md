# Testbed v3: planting and detection (run 2026-12-02 on the Mac; settings fixed in testbed_v3/README.md beforehand)

NOT for the paper yet: v3 enters the paper only after sessions 4-5 (P5) and the impact runs. Base = balanced sessions
1-3 (1,911,866 nfstream / Zeek flows similar; attack share 0.0125; twin share 0.961, v2 0.962).
- Planting: 27 files per exporter, every one verified by plant.py (cell/row checks), both exporters.
- Detection: same three tools, same rules (planting/detect.py score). Matrices: `{nfstream,zeek}/detect_matrix.csv`.

## Comparison with strand E (testbed v2): 75 tool x file cells
Identical across v2, v3-nfstream and v3-Zeek except three cells:
1. P2_s40, DataBadSmells: v2 no (max per-family F1 of IPV4_SRC_ADDR 0.821), v3 yes in both exporters (1.000).
   P2_s10 no and P2_s100 yes everywhere. So the strength at which DataBadSmells sees the identifier differs by base.
2. P4 (twins), leakdepth: base duplicate overlap is about 95% everywhere. v2 (95.1%) and v3-Zeek (95.7%) are "not
   assessable (ceiling)"; v3-nfstream's base (95.0%) is exactly at the ceiling rule's edge, so it is scored, and
   scored "no" (95.6 / 97.8% planted). Same substance: twins cannot be seen against an already twin-saturated base.
3. P7_c3, leakdepth: v2 yes and v3-nfstream yes (capture-encoding column TCP_FLAGS); v3-Zeek no (no column flagged).
   An exporter-dependent miss: with Zeek's flag mapping, the TCP_FLAGS change in one session is not flagged.
   Explained (2026-12-02): not a tool miss; the planted problem is far weaker in the Zeek file.
   - leakdepth's rule (audit.py capture_checks): a column is flagged when its missing share differs by >= 50
     points between capture units. P7 blanks a column's zeros in session 3, so it is flagged only where >= 50% of
     that column is zero.
   - Zero shares, sessions 1-3, both exporters alike for OUT_BYTES / OUT_PKTS (0.3-0.4%). TCP_FLAGS: nfstream 66.0%
     (every non-TCP flow is 0), Zeek 0.0%: our Zeek mapping (testbed_v3/capture/zeek_flows.py) ORs flags over Zeek's
     `history` letters for every protocol, and UDP flows have history D/d (data) -> PSH 8 (s1: 420,207 of 420,214
     non-TCP flows have TCP_FLAGS 8).
   - Hence P7_c3 changed 428,022 cells in nfstream but 4,732 in Zeek (OUT_BYTES / OUT_PKTS only): leakdepth reports
     the strong one and not the weak one, consistent with its rule. Same for P7_c1 (2,370 / 2,362 cells, neither
     flagged, as on v2).
   - Side finding: setting TCP_FLAGS for UDP is not NetFlow practice (nfstream and the NF datasets write 0 for
     non-TCP). Our Zeek mapping's documented approximation did not say this. Decision needed (user) whether to keep
     it as an exporter difference or re-derive the Zeek flows with TCP_FLAGS = 0 for non-TCP (a dated change, before
     any impact run on v3).
Clean-base flags: leakdepth overlap-5tuple/dup/hostpair/session (both); DataBadSmells FLOW_DURATION, IN_BYTES,
OUT_BYTES and OUT_PKTS (nfstream) / L4_DST_PORT instead of OUT_PKTS (Zeek).

## After the Zeek TCP_FLAGS fix (rerun 2026-12-02 15:23-16:13 on data/testbed_v3/zeek_fixed; testbed_v3/README.md)
- 27 files planted and verified; P7_c3 now changes 428,085 cells in Zeek (before the fix 4,732; nfstream 428,022).
- Only one cell changed against the pre-fix Zeek run: P7_c3 leakdepth no -> yes (TCP_FLAGS flagged), as predicted
  from the tool's rule. The pre-fix run stays in results_planted_v3/zeek_pre_fix/ (disclosed).
- v2 vs v3-nfstream vs v3-Zeek now differ in two places only: P2_s40 DataBadSmells (v2 no, v3 yes in both
  exporters) and P4 leakdepth on nfstream (scored "no" at the ceiling edge where v2 and Zeek are "not assessable").
  73 of 75 cells identical across the three; no difference is an exporter difference any more.
