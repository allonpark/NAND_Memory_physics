# i1 notes (W49 item 1, w49-s1) - writer notes, not published
Source: arXiv:2612.07765 v1, full_text, new_this_week, online 2026-12-04 UTC / 12-05 KST.
Existing quarantine copy used (not re-downloaded), sha256 35ddf5122532beba73a0bd734b4bec2977f74e3e71381932209a411ec76d2cf5.

## Read
- All 8 pages of text incl. reference list. Pages 2-7 (Eqs. 1-5, Tables I-III, Figs. 1-6) rendered and viewed. Pages 1 and 8: text only.
- NOT read: cited originals (incl. the authors' earlier paper arXiv:2603.06881), any later version.

## Files
- i1_figread.py <pdf> <out.json> -> i1_figread_out.json, i1_figread_out.txt (system Python, pymupdf; vector coordinates)
- i1_checks.py -> i1_checks_out.txt (sympy 1.14.0 venv; reads the json). Last run: FAILED none.

## Points for the critic
1. F3: PGM sign at 410 K from Fig. 5(a) (stars, 5-point-star centre correction) and polyline vertices; both agree. Initial value -0.717 V from Fig. 1(c).
2. F6: Nit lower bound assumes (a) bounded mapping also in the data-only FNO ("same architecture", p.4), (b) no fixed charge at IFtop, (c) Fig. 3(c) "27.7" is a gate mean. Nit itself is not printed.
3. F7/F5: 300 K, 1e5 s profile used as proxy for the initial state (300 K ERS loss 2 mV). At 350 K the added charge is only 0.07, so 732 is the least certain ratio.
4. F8: assumes one read per trajectory; read/retention time split not given; numerical-model setup cost not listed in the source.
5. F9: one time point per decade; interpolation is log-log.
6. F1 argument that wrong physics would give equally small error is inference, not tested (DOE arm E).

## Manifest vs source
- Manifest: cylindrical or not = unknown. Source: planar 2D Si FeFET, 26 nm gate (p.2 text and Fig. 1a). Resolved: planar.
- Manifest: figures not viewed. Superseded.
- Manifest wording "detrapping" kept as author interpretation, but the IFtop charge of ERS grows (+1.7 to 3.0 uC/cm2), it does not decay.
- Manifest omits: I-V stage fitted with numerical-model states up to 1e5 s; ERS = high Vth here.
- Numbers in the manifest match the source.

AI tool name in the acknowledgment omitted from the HTML by rule. Supplementary Table 1 is a temporary number. Independent review pending.
