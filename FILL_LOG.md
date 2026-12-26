# FILL_LOG — Structural Heart (split from coronary-specs 2026-10-13)

## Structural heart expansion — 34 families / 25 SH rows added (GUDID families via fam.py SH dict; therapy field; recall matching re-run)
## Pass SH01 — TAVI valves (/preview/ only, tag preview-passsh01). 65 values. Backup coronary-specs-verified.pre-passSH01.csv. Overall 73.6% (TAVI valve 81%).
Sources: Edwards combined S3/S3U/S3UR US IFU DOC-0251232B (pp.1–13); Abbott Navitor IFU ARTMT600163776_B (pp.3–5); Medtronic US Evolut FX+ HCP page ISI (shared PRO+/FX/FX+ labelling) + FX+ spec sheet UC202402378a; FDA SSED P250024 (Trilogy, approved 2026-03-17 for aortic REGURGITATION).
Gaps: Navitor Titan (separate IFU not found); Evolut PRO+/FX annulus + tissue/skirt (no exact-model US doc fetched; Medtronic PDFs block curl); Trilogy annulus table (SSED gives perimeter-diameter trial criteria only); S3 transapical/transaortic (Certitude) not captured.
## Pass SH02 — TEER + closure + submissions (/preview/ only, tag preview-passsh02). 33 values. Backup coronary-specs-verified.pre-passSH02.csv. Overall 76.0%.
Sources: SSED P220003 (PASCAL Precision), SSED P230007 (TriClip G4), SSED P180025 (MANTA), Abbott US MitraClip page + G4 US ISI PDF, openFDA PMA/510(k) records.
Findings: PASCAL has no US tricuspid indication (P220003 = degenerative MR, prohibitive risk) — no PASCAL tricuspid row created. TriClip SSED labels no transjugular route.
Gaps: wires/sheaths/Sentinel/valvuloplasty/Tempo/BRK/VersaCross/Agilis spec fields mostly unfilled (need OEM IFUs); Perclose closure range; independent grasping (only third-party JACC source for MitraClip G4 — declined).

## Split — 2026-10-13
Moved to standalone /workspace/structural-specs. Reprocessing attribute dropped (no reprocessed structural devices; TAVI etc). Not yet published; overall fill 65.0% (34 rows).

## 2026-10-21 weekly recall check (pass sh12)
- New openFDA recall: Amplatzer Amulet, Z-0191-2027 (event 99844), Class 2, initiated 2026-09-10, posted 2026-10-16, IFU update re pulmonary artery injury risk; 8 models 9-ACP2-* matched by catalog/GTIN. Source: https://api.fda.gov/device/recall.json?search=product_res_number:"Z-0191-2027" and https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfRES/res.cfm?id=222724
- New FDA Early Alert (not yet in openFDA): Edwards Commander M delivery system 9880CM29 for SAPIEN M3, lots 67718561/67804014/67887043/67887044, balloon burst, 1 death. Posted 2026-10-15. Stored in raw/recall_manual.csv (merged by recalls.py). Source: https://www.fda.gov/medical-devices/medical-device-recalls-and-early-alerts/early-alert-transcatheter-mitral-valve-delivery-system-issue-edwards-lifesciences
- Recall entries now show a Source link on the page.

## Pass SH13 — gap fill (2026-10-22, /preview/ only, tag preview-passsh13). 29 values applied, 2 conflicts logged (not applied). Backup structural-specs-verified.pre-passSH13.csv. Overall 69.9% → 75.0% (TAVI valve 83→91%, closure 67→93%, CEP 83→100%, valvuloplasty 46→58%, steerable 50→64%, LAAO device 94→97%).
Filled (sources/passSH13/values.csv, docs in sources/passSH13/docs/):
- Evolut PRO+ / Evolut FX: annulus table, leaflet tissue, skirt, delivery profile; Evolut FX+: tissue, skirt. Source: FDA-posted labeling P130021S174D.pdf, which holds three separate exact-model US IFUs (PRO+ pp.1–28, FX pp.29–56, FX+ pp.57–84). Page numbers are PDF pages.
- Navitor Titan: annulus range only (NVRO-35 row, Abbott US HCP Navitor page; NVRO-35 = Titan per FDA P190023/S023).
- Trilogy: annulus table (FDA-posted Trilogy IFU P250024D Table 2 p.4).
- Amplatzer Amulet: fda_submission P200049 (SSED P200049 p.1 + openFDA PMA record, original approval 2021-08-14). P160012 is NOT Amulet; it is a Physio-Control LIFEPAK AED PMA.
- Perclose ProStyle (IFU P960043S118C) and ProGlide (SSED P960043S118B): mechanism, closure range (artery 5–21F, vein 5–24F), sheath/wire, indications.
- Agilis NxT: curves, deflection type, inner diameter (Abbott US ordering + ISI pages).
- TRUE Dilatation: shaft length 110 cm, sheath 11–14 Fr, indication (510(k) summary K150667).
- Sentinel: 6 Fr, 95 cm working length (510(k) summary K192460 p.4).
Conflicts (sources/conflicts_passes.json, existing values kept):
- EVOQUE valve_sizes_mm: FDA PMA P230013/S004 (2024-10-03) approved the 56 mm size. New value 44/48/52/56 mm vs existing GUDID 44/48/52 mm. This resolves the passSH03 open question: 56 mm is US-approved. The updated IFU is not posted on accessdata.
- EVOQUE access_routes: P230013/S027 (2026-09-16) adds internal jugular venous access and revises the sizing table. New value vs existing "Transfemoral venous". Updated IFU not posted. The annulus/sizing table may also be out of date.
Gaps / declined:
- Navitor Titan: the only Titan-specific IFU found (ARTEN600158216 A, PRT-NG-35) is the IDE/investigational version, so it was declined. Navitor IFU rev D (ARTMT600163776_D) is OUS multilingual and has no NVRO-35. All other Titan fields still blank.
- Safari: the BSC US page covers SAFARI² (H74939406/407, 275 cm), a different model from the master Safari (H74939271/272, 260/300 cm), so nothing was copied. Confida, Lunderquist and Amplatz specs: no OEM US IFU fetched.
- TRUE nominal/RBP: not in the 510(k) summary, the BD sell sheet is blocked (403), and the BD US page gives no numbers. Z-MED II, eSheath+/Optima/Sentrant/DrySeal type/ID/OD, BRK, VersaCross, Tempo, WATCHMAN access sheaths: not attempted this pass.
- Agilis 13 F SI-1371 (US ordering page) is not in master/GUDID family: candidate for a future row.

## Pass SH14 — gap fill (2026-10-26, /preview/ only, tag preview-passsh14). 38 values applied (35 spec fields + 3 fda_submission numbers), 4 new held conflicts (not applied). Backup structural-specs-verified.pre-passSH14.csv. Overall 75.0% → 81.8% (Large-bore sheath 57→89%, Valve wire 44→62%, Temporary pacing 64→100%, Transseptal 45→55%, Valvuloplasty 58→62%, LAAO access sheath 59→77%).
Filled (sources/passSH14/values.csv, docs in sources/passSH14/docs/; page numbers are PDF pages):
- eSheath Optima: type, ID/OD (14000ES14 14F 4.5 mm / 6.3 mm; 14000ES16 16F 5.2 mm / 6.9 mm), compatible THVs, hydrophilic coating. Edwards US IFU DOC-0555495A Table 1 p.2.
- eSheath+: type (partially expandable), ID 14/16 F (US IFU states no OD), compatible THVs, coating. Edwards US IFU DOC-0254143A pp.1–2. Not used: K200258 (names 914ES/916ES, not ESP) and DOC-0215926A (OUS multilingual, has OD).
- Sentrant (K171866 p.5) and DrySeal Flex (K160254 p.5): construction/type, hydrophilic coating, compatible devices (generic: indication names no device). ID/OD still blank (no US IFU table fetched).
- Tempo (K160260 pp.3,5–7): bipolar 2 electrodes + balloon, active fixation, 6F introducer, indication (≤7 days temporary pacing).
- BRK / BRK-1 (K122587 p.1): beveled SS needle puncture, compatible with SJM transseptal introducer sets. Curves not stated.
- Z-MED II: indication only (K122012 p.1, BAV, cleared 2012-10-04). OCR'd burst table unreliable → pressures not used.
- Confida GWBC30 (K181001 p.5): 360° preformed curved tip, stainless steel 0.035"/260 cm, PTFE (Cr VI-free), heart chambers incl. TAVI; not coronary/cerebrovascular. Values prefixed "GWBC30:" (row also holds CES122230 sheath SKU).
- Lunderquist Extra Stiff (K251596 pp.5–6): tip configs by catalog family, "long and stiff" (no numeric), SS mandril+coil, PTFE, aortic/TEVAR/EVAR use (indication does not name TAVI).
- Amulet Steerable Delivery Sheath (K250426 p.5): dual 3-D curve, 120° CW / 0° CCW deflection; compatible with Amplatzer Amulet.
- WATCHMAN TruSeal (K180864 p.4), FXD Curve (K212228 p.4), TruSteer (K240018 p.4): compatible devices per indication + fda_submission numbers (openFDA 510(k) records).
Conflicts (held, hold=1, logged to sources/conflicts_passes.json, existing values kept):
- EVOQUE valve_sizes_mm (44/48/52/56), access_routes (TF or internal jugular), annulus_range_mm (new perimeter-derived sizing table): Edwards US eIFU DOC-0586345A (2026-06, pp.1–2). Not applied because the parent rule requires an FDA-POSTED updated IFU; accessdata P230013S004/S027 labeling PDFs still 404. Ready to apply if Jeff accepts the Edwards eIFU.
- Confida tip_config: K132623 (2013, original Brecker Curve) describes a 540° loop, 30 mm wide vs K181001 360° tip. Kept the newer K181001 value.
Tooling: passes_apply.py now honours an optional 'hold' column (hold=1 → logged as conflict, never applied).
Gaps / declined:
- Navitor Titan: still only the IDE IFU (PRT-NG-35) → declined again.
- Safari (H74939271/272): no exact-model US doc and no 510(k) in GUDID/openFDA by name; SAFARI² not copied. Amplatz Extra Stiff: not attempted.
- TRUE nominal/RBP, Z-MED II pressures/shaft/sheath/wire: no clean US source.
- VersaCross Access / Steerable Access Solution: K190688 covers "VersaCross Steerable Sheath" kit (S/M/L curves, 90° CCW/180° CW), not the exact "Access Solution" (RF wire kit) → not applied.
- WATCHMAN access sheath curves, Amulet sheath ID/OD, Sentrant/DrySeal ID/OD, BRK curves: not in 510(k) summaries.
- Agilis 13F SI-1371: not checked in GUDID this pass (time).
- MitraClip G5 / TriClip G5 fields: not attempted.

## Pass SH16 — gap fill (2026-10-29, /preview/ only, tag preview-passsh16). 16 values applied, 0 new conflicts. Backup structural-specs-verified.pre-passSH16.csv. Overall 81.8% → 84.6% (Tricuspid TEER 75→100%, Mitral TEER 70→82%, Transseptal 55→59%, LAAO access sheath 77→80%).
Filled (sources/passSH16/values.csv, docs in sources/passSH16/docs/; page numbers are PDF pages = printed pages):
- MitraClip G5 (US IFU EL2142805 Rev. C, 2025-07-15): implant sizes NT/NTW/XT/XTW CDS0801-xx (p.1/p.3/Table 1 p.4), independent grasping (§22.4 p.20, p.61), delivery system CDS0801 + SGC0801 + SZR08/LFT/PLT (p.1/p.3), guide 25 Fr shaft / 23 Fr tip, 78 cm (Table 1 p.4), transfemoral venous transseptal (p.15).
- TriClip G5 (US IFU EL2142807 Rev. D, 2025-07-15): implant sizes TCDS0801-xx, independent grasping (p.20, p.64), delivery system TCDS0801 + TSGC0801, guide 25 Fr / 78 cm (Table 1 p.4), transfemoral venous to RA (§16.1/16.3 p.15).
- MitraClip G4 (US IFU EL2141494 Rev. A): independent grasping (p.12, p.82), SGC0701 25 Fr / 23 Fr tip, 80 cm (Table 1 p.9).
- TriClip G4 (US IFU EL2140056 Rev. C): independent grasping (p.17, p.54), TSGC0201 25 Fr / 80 cm (Table 2 p.4).
- Amulet Steerable Delivery Sheath (US IFU ARTEN600317851 Rev. C, Table 2 p.2): STRBL-14F-075 ID 14 Fr 4.7 mm / OD 6.0 mm, 75 cm working / 93.9 cm total (column icons read from rendered page).
- BRK / BRK-1 (Abbott IFU ARTMT600239457 Rev. A, all 12 catalog numbers, Federal law (U.S.) caution, eIFU tagged US; p.3): sheath compat = Abbott transseptal sheath sets; max guidewire 0.014"/0.012".
Gaps / declined:
- Navitor Titan: openFDA P190023 supplements through S034 checked (S023 = NVRO-35 nitinol supplier change); accessdata labeling PDFs 404; Abbott US eIFU still only IDE IFU ARTEN600158216_A (PRT-NG-35). New ARTMT600403993_B (2026-09-21) lists NVRO-35 but is tagged OUS only → declined.
- BRK needle_curves: IFU and GUDID (OD 1.3 mm, 71/89/98 cm; BRK / BRK-1 / XS variants) give no curve geometry → blank.
- Agilis NxT Dual-Reach SI-1371-S/-M/-L: US-cleared K243493 (2024-12-13), GUDID in commercial distribution, 13 Fr, 71 cm (product code DYB). Only IFU found is OUS (ARTMT600338988_B) → candidate new row, not added (no US IFU for curves/ID/deflection).
- Safari exact model, Amplatz Extra Stiff, TRUE nominal/RBP, Z-MED II, Sentrant/DrySeal ID/OD, VersaCross Access Solution, WATCHMAN access sheath curves, PASCAL guide/grasping: not re-attempted this pass (no new sources beyond SH14 searches).

## Pass SH17 — gap fill (2026-11-02, /preview/ only, tag preview-passsh17). 21 values applied, 5 new conflicts (hold=1). Backup structural-specs-verified.pre-passSH17.csv. Overall 84.6% (478/565) → 87.7% (505/576; new row adds 11 cells) (TAVI valve 91→97%, Valve wire 62→73%, Steerable guide/sheath 64→76%, Mitral TEER 82→86%).
Filled (sources/passSH17/values.csv, docs in sources/passSH17/docs/; page numbers are PDF pages):
- Navitor Titan NVRO-35 (commercial US IFU ARTEN600249797_C, eIFU US/en, effective 2026-04-22; 'USA only: Federal law' p.65): expansion type, frame, leaflet tissue, NaviSeal skirt (p.6), delivery system FNAV-DS-LG + NVTR-LS-LG+ (Table 1 p.5, Table 3 p.6), delivery profile 15F equiv / 6.3 mm / ≥5.5 mm vessel (Table 3 p.6), sheath compat integrated or 19F introducer (pp.6–7, p.18), access TF / subclavian-axillary / transaortic (p.6), indication high-or-greater risk STS ≥8% (pp.8–9); annulus value re-sourced to US IFU Table 2 p.6 (same value).
- Agilis NxT (US IFU ARTMT600354396_A, pp.3–4): compatible devices, prefixed with the 7 catalog numbers the IFU covers.
- NEW ROW Agilis NxT Dual-Reach SI-1371-S/-M/-L (fam.py; GUDID SH_Agilis brand "Dual-Reach"; K241370/K243493; US IFU ARTEN600341730_B, Federal (USA) caution p.2): deflection CW ≥180°/CCW ≥90° (p.3), ID 13 F, 17.5 F OD requirement, 0.035" wire (pp.3–5), compatible devices BRK needle / Abbott dilators (pp.3–5). Curves blank (not in IFU).
- PASCAL Precision (PASCAL implant / PASCAL Ace implant): independent grasping = Yes (FDA-posted US labeling P220003D p.8, clasp lock Fig. 4 p.34).
- Amplatz Extra Stiff (Cook US IFU T_FCWG_REV2 p.3 via US IFU finder + Cook US product page spec table): core, coating, tip config, stiffness tier, use — all prefixed THSF-/THSCF-…-AES (other GUDID SKUs e.g. AES-0xx, -BH, other J radii not covered).
Conflicts (held, hold=1, existing values kept):
- Navitor (23–29) access_routes: US IFU adds transaortic (p.6) vs existing OUS-IFU value "Transfemoral; subclavian/axillary".
- Navitor (23–29) approval_indications: US IFU says "high or greater risk (STS ≥8%)" (pp.8–9) vs existing "high or extreme surgical risk" (OUS IFU).
- Agilis NxT deflection: US IFU "CW ≥180° / CCW ≥90°" (p.3) vs existing web-page value.
- PASCAL implant + PASCAL Ace approval_indications: FLAG — TCTMD (2026-10-21, citing Edwards) reports US FDA approval of PASCAL for T-TEER and clearance of PASCAL Ace with Capture Clarity; US tricuspid labeling not yet posted, so "No US tricuspid indication found" may be stale. No rows added.
Declined:
- PASCAL guide_size_fr: 22 Fr appears only in OUS Edwards eIFUs (DOC-0256159A/0244848A/0252962A/0215214A); US P220003D gives no French size.
- New US approvals since 2026-10-29: openFDA PMA data ends 2026-10-16 and 510(k) 2026-10-18 → window not checkable there; web search found nothing beyond PASCAL items above.
- Not attempted: Safari H74939271/272, TRUE, Z-MED II, Sentrant/DrySeal ID/OD, VersaCross, WATCHMAN curves, Perclose range, SAPIEN delivery profiles, Trilogy skirt, Confida stiffness.

## 2026-11-04 weekly recall check (pass sh18, preview only)
- openFDA recall API (last_updated 2026-10-31) re-run: no new or changed exact-model matches.
- Changed: SAPIEN M3 Commander M delivery system Early Alert is now classified — Class 1 recall Z-0287-2027 (event 100067), model 9880CM29A, UDI-DI 00690103219777, same 4 lots, initiated 2026-10-05, FDA posted 2026-11-02. Source: https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfRES/res.cfm?id=223232 . raw/recall_manual.csv row replaced (old row cited model "9880CM29"; FDA record gives 9880CM29A).
- FDA Recalls & Early Alerts list, Safety Communications, Letters to HCPs: nothing else for guide devices.

## Pass sh19 (2026-11-05)
- SAPIEN M3 delivery_profile: Commander M 9880CM29 16F shaft OD, 112 cm; 23F guide sheath 9880GS (ID 23F, OD 29F, 77 cm) - FDA P250019D pp.2, 44.
- WATCHMAN FLX Pro access_sheath: compatible with all WATCHMAN Access Systems, packaged separately - FDA P130013S074D pp.108, 196.
- Trilogy skirt: flared Sealing Ring (LVOT inflow to annular basal plane), material not stated - SSED P250024B p.2.
- FLAG: FDA approved PASCAL Precision for tricuspid TEER, PMA P220003/S029 (decision 2026-10-20, code NPS; https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpma/pma.cfm?id=P220003S029). Supplement labeling PDFs (P220003S029A-D) not yet posted (404). No tricuspid row added; existing "No US tricuspid indication found" values now outdated - awaiting Jeff's call / labeling. STANDING_DECISIONS "no PASCAL tricuspid row" superseded once labeling is posted.
- Unsourced still: SAPIEN 3 family delivery_profile (US IFU DOC-0251232B gives no numbers; FDA labeling PDFs 404).
- Fill 508/576 = 88.2% (was 505, 87.7%).

## Pass sh20 (2026-11-05, /preview/ only, tag preview-passsh20). Jeff-approved PASCAL T-TEER from PMA P220003/S029 + includes sh18 recall and sh19 gap-fill already on preview.
Backup structural-specs-verified.pre-passSH20.csv. Overall 88.2% (508/576) → 86.1% (520/604) — fill % drop is from 2 new Tricuspid TEER rows whose delivery/access/implant fields stay blank until US tricuspid labeling is posted.
Applied (sources/passSH20/values.csv; PMA HTML cached in sources/passSH20/docs/P220003S029_pma.html):
- NEW ROWS under Tricuspid TEER: PASCAL Precision T-TEER (PASCAL implant) and PASCAL Precision T-TEER (PASCAL Ace implant). Same GUDID SKUs as mitral (20000ISA / 20000ISMA). Fields from FDA PMA P220003/S029 record only: family=PASCAL, generation=Latest, fda_approval_date=2026-10-20, fda_submission=P220003/S029, product_code=NPS, approval_indications=Approval Order Statement (symptomatic severe TR despite OMT, intermediate+ surgical risk, heart-team appropriate for T-TEER). Source URL https://www.accessdata.fda.gov/scripts/cdrh/cfdocs/cfpma/pma.cfm?id=P220003S029. Supplement labeling PDFs still 404 — no delivery_system / access_routes / implant_sizes / guide_size_fr / independent_grasping copied from mitral.
- Mitral PASCAL implant + Ace: approval_indications updated to drop outdated "No US tricuspid indication found" (mitral text unchanged from P220003).
Jeff decision logged in STANDING_DECISIONS.md (PMA approval record may establish indication when labeling not yet posted, with Jeff's OK).

## Pass sh21 — gap fill (2026-11-09, /preview/ only, tag preview-passsh21). 4 values applied, 0 conflicts. Backup structural-specs-verified.pre-passSH21.csv. Overall 86.1% (520/604) → 86.8% (524/604) (Large-bore sheath 89→91%, LAAO access sheath 80→86%). Preview still also carries unreleased sh18–sh20.
Filled (sources/passSH21/values.csv, docs in sources/passSH21/docs/):
- DrySeal Flex sheath_id_od: min ID / nominal OD for all 11 sizes (10–26 Fr) — Gore U.S. Aortic Accessories Brochure 24AR1024-EN03 p.3 (GDSF table; footnote equates DSF numbers).
- WATCHMAN FXD Curve curves: M635TU80010 single, M635TU80020 double — BSC WATCHMAN FLX US product list p.1.
- WATCHMAN TruSteer curves: neutral double curve, bi-directional steering (superior–inferior) — BSC brochure SH-1659013-AA pp.3, 8 (US ordering). Brochure OD 17F (5.6 mm) vs existing OD 5.7 mm: rounding only, existing kept.
- WATCHMAN TruSeal curves: M635TU70010 SGL / 70020 DBL / 70040 ANT — FDA Recalls & Early Alerts page (Affected Product table, "US" rows). TruSeal EU sell sheet (M635TS codes, OUS) not used.
Declined / still blank:
- PASCAL T-TEER rows: P220003S029A–D labeling still 404. Edwards US IFU DOC-0553668A (effective 2026-04-01, Federal (USA) caution) is mitral-only and gives no guide sheath French size → PASCAL guide_size_fr and T-TEER delivery/access/implant fields stay blank.
- TRUE nominal/RBP/guidewire: BD US sell sheets (BD-32388v2, BD-110009) still 403 from the box; BD US product page gives no numbers.
- Sentrant ID/OD: Medtronic US page lists sheath size (Fr) and length only, no OD.
- Safari H74939271/272: only Taiwan-licence IFU (non-US) describes the original model → not used.

## Pass sh22 — gap fill (2026-11-12, /preview/ only, tag preview-passsh22). 15 values applied, 0 new conflicts. Backup structural-specs-verified.pre-passSH22.csv. Overall 86.8% (524/604) → 89.2% (539/604) (Valvuloplasty balloon 62→77%, Transseptal access 59→77%, Steerable guide/sheath 76→91%, Tricuspid TEER 71→75%; Shared accessories therapy 69→85%).
Filled (sources/passSH22/values.csv, docs cached in sources/passSH22/docs/):
- PASCAL Precision T-TEER (PASCAL implant) + (PASCAL Ace implant) independent_grasping = Yes: Edwards US T-TEER brochure PP--US-12658 v1.0 p.2 ("Secure leaflet capture during independent grasping"; US ISI with T-TEER indication p.1) + US T-TEER page PP--US-12569. System-level statement (brochure does not split PASCAL vs Ace). Brochure-level; yields to IFU once US tricuspid labeling is posted.
- VersaCross Access Solution (VXSK): puncture_mechanism (RF Wire + RFP-100A), needle_curves (RF wire J 9 mm / pigtail 24 mm; sheath 45/55/90°; dilator D0/D1), sheath_compat (8.5F 2.8 mm sheath 63/81 cm, ≥11 F introducer, 0.035"), compatible_devices (RFP-100A + supplied cable; not NRG needle) — BSC US HCP product page + US Indications/safety page (Federal law (USA) caution).
- VersaCross Steerable Access Solution (VSTK): curves S 17 / M 22 / L 50 mm, deflection 90° CCW / 180° CW, ID 8.5F (2.8 mm), 72 cm, compatible devices / indication — BSC US HCP page + US Indications page.
- Agilis NxT Dual-Reach curves: SI-1371-S 18.4 / -M 24.8 / -L 45.1 mm curl — Abbott US Agilis NxT Ordering Information page.
- Z-MED II rbp_atm, shaft_length_cm (usable), sheath_compat (introducer Fr), guidewire_compat_in — B. Braun Interventional Systems US BAV brochure BIS06_041823 pp.2–3 (Z-MED II™ rows only; 77 of 91 GUDID SKUs listed; cover carries a "DRAFT 031023" mark though it is the file posted on bisusa.com). Nominal pressure not stated (US IFU IFU-305BV Rev.02 says nominal/RBP on package label; its sizing chart marks nominal/RBP by print style only) → blank.
Checked / still blank:
- PASCAL T-TEER delivery/access/implant/guide: P220003S029A–D still 404; no US tricuspid IFU found on eifu.edwards.com (DOC-0252962A/0564808A/0256159A/0227332A/0215146A are OUS, mitral+tricuspid CE wording). Not copied from mitral.
- TRUE nominal/RBP/guidewire: values are in BD US sell sheet BD-110009 (search index shows 3 atm nominal / 6 atm RBP / 0.035") but bd.com still 403 to curl, browser and fetch → not cached, not applied.
- Sentrant ID/OD: Medtronic US page gives Fr + length only. Confida stiffness: US page has a bench stiffness chart image only (no stated value). Safari H74939271/272, SAPIEN 3 delivery profiles, BRK curves: no new sources.
- New US approvals 2026-10-10 → openFDA last_updated 2026-11-02: nothing new in guide scope. Noted only: P260019 Amplatzer Paraclose PVL Occluder (original PMA, 2026-10-27; PVL closure not a guide category — needs Jeff's call); P190023/S033 Navitor terminal liquid sterilization (no new model); K262917 reprocessed BRK (reprocessing excluded).

## Pass sh23 — Amplatzer Paraclose PVL Occluder, new PVL Closure category (2026-11-14, /preview/ only, tag preview-passsh23). Jeff approved adding it 2026-11-14 (card t34s21). 12 values applied + 6 GUDID fields, 0 new conflicts. Backup structural-specs-verified.pre-passSH23.csv. Overall 89.2% (539/604) → 89.5% (554/619); new row 15/15 fields.
New category: PVL occluder (therapy "PVL Closure"; dropdown "PVL Closure – Occluders", mobile "PVL – Occluders"), Abbott supplier column. fam.py SH_Paraclose; raw/udi/SH_Paraclose.json converted from AccessGUDID lookup API (openFDA UDI had no Paraclose records yet), 9 DIs, P260019/000, product code SJT, Outer Diameter 4–14 mm.
Sources (sources/passSH23/values.csv; docs cached in sources/passSH23/docs/):
- Abbott US IFU ARTEN600369435 Rev B (2026-10), manuals.eifu.abbott …/global/US/en/ARTEN600369435_B.PDF, US federal-law caution (p.18): implant_design (p.1, p.3, p.6), implant_sizes (Table 1 p.1: 9 catalog numbers, 4×2 … 14×5 mm), approved_positions + approval_indications (p.3), sizing_range (Table 2 p.2, p.5 note, contraindications p.3–4), delivery_system (p.1/p.3/p.6), access_sheath = delivery catheter requirements per catalog (Table 1 p.1, p.5), compatible_devices (p.5), access_routes (labeling states none — "Obtain appropriate access" p.5; PARADIGM access distribution quoted from Clinical Summary Table 6 p.11).
- FDA PMA record P260019 (accessdata, decision 10/27/2026, SJT; Approval Order Statement = IFU indication): family, generation (Latest — only model), fda_approval_date. PMA PDFs P260019/A–D still 404 (no SSED/approval letter posted).
Not used: Abbott press release / US product web pages (marketing only, no values beyond IFU); other Amplatzer devices (AVP, septal occluders) — nothing copied.

## Pass sh24 — gap fill (2026-11-16, /preview/ only, tag preview-passsh24). New row SAFARI2 (Valve wire), 4 values applied + GUDID fields, 0 conflicts. Backup structural-specs-verified.pre-passSH24.csv. Overall 89.5% (554/619) → 89.4% (564/631) (Valve wire 73→75%).
- NEW ROW SAFARI2 (fam.py SH_SAFARI2; raw/udi/SH_SAFARI2.json = 6 openFDA GUDID records H74939406XS0/S0/L0 + H74939407XS0/S0/L0, DQX, Lake Region Medical; supplier column Boston Scientific). GTINs match the US spec sheet order table. Excluded: SAFARI2 Extra Support (H74939597/598, different model), H74939661 "Safari2" (no US doc), H74939706/707JPN (Japan).
- Source: BSC SAFARI2 US spec sheet SH-322920-AC-US (MAR2018, Federal law (USA) caution p.3) — tip_config (3 curve sizes, height/width/distal grind, p.2; double curve p.3), core_material (stainless tapered core 0.027"→0.007", SS coil, p.2), coating (LUBRIGREEN PTFE, p.2), wire_use (indication p.2, contraindications/warnings p.3). Stiffness: not stated → blank. Nothing copied to/from original Safari (H74939271/272).
Checked / declined:
- PASCAL T-TEER: P220003S029A–D still 404. New Edwards eIFU DOC-0592914A (2026-07, English/French, P/N 10056529005 A) has a combined MR/TR indication for "prohibitive risk" patients (not the US T-TEER indication; Federal-law symbol appears only in the shared symbol legend) → treated as Canadian labeling, not used; it gives no guide French size anyway. PASCAL RA tech-spec table (22 Fr / 7.3 mm) has no US marker → not used.
- TRUE Dilatation nominal/RBP: K121083 (2012, Loma Vista original, 3 atm nominal / 6 atm max in bench criteria) is a predecessor configuration; K150667 says pressures are on the package label → not used. BD-110009 still 403.
- Sentrant ID/OD: K171866 / Medtronic US page give Fr only. openFDA PMA/510(k) still last_updated 2026-11-02 → no new approvals to check.

## Pass sh25 — gap fill (2026-11-19, /preview/ only, tag preview-passsh25). 4 values applied, 0 new conflicts. Backup structural-specs-verified.pre-passSH25.csv. Overall 89.4% (564/631) → 90.0% (568/631) (Transseptal access 77→86%, Steerable guide/sheath 91→97%).
Filled (sources/passSH25/values.csv; pages re-fetched and cached in sources/passSH25/docs/):
- VersaCross Access Solution french_sizes 8.5 Fr (2.8 mm) + length_cm 63, 81 cm sheath usable (dilator 67, 85 cm) — BSC US HCP page fp00000300 technical specifications (VersaCross Transseptal Sheath).
- VersaCross Steerable Access Solution french_sizes 8.5 Fr (2.8 mm) + length_cm 72 cm sheath usable (dilator 95 cm) — BSC US HCP page fp00000302 technical specifications (VersaCross Steerable Sheath).
Checked / still blank:
- VersaCross fda_submission: component 510(k)s exist (Transseptal Sheath K183655; Steerable Sheath + Dilator K190688; RF Wire K242076; Connect dilator K220414/K233647/K241720/K251325) but no kit-level clearance and the original RF Wire clearance isn't identified → left blank rather than assembling a kit list.
- PASCAL T-TEER: P220003S029A–D still 404.
- openFDA PMA/510(k) last_updated 2026-11-09: decisions 2026-10-25→11-09 in scope are process/labeling supplements only (Navitor S033, SAPIEN 3 S210, EVOQUE S034, Evolut FX/FX+ S188) plus already-added Paraclose P260019; SAPIEN 3 TPV (pulmonary) out of scope. No new devices.

## Pass sh26 — gap fill (2026-11-23, /preview/ only, tag preview-passsh26). 15 values applied, 0 new conflicts. Backup structural-specs-verified.pre-passSH26.csv. Overall 90.0% (568/631) → 92.4% (583/631) (Valve wire 75→83%, Large-bore sheath 91→98%, Valvuloplasty balloon 77→85%, Large-bore closure 93→97%, LAAO access sheath 86→95%; TAVI therapy 91→94%, LAAO 92→98%).
Size-column blanks filled from exact-model US documents already accepted in earlier passes (all re-fetched 2026-11-23, text identical to the earlier caches; cached in sources/passSH26/docs/):
- Amulet Steerable Delivery Sheath inner_diameter_mm: STRBL-14F-075 4.7 mm (0.184 in) — US IFU ARTEN600317851 Rev. C Table 2 p.2.
- eSheath+ french_sizes 914ESP 14 F / 916ESP 16 F (sheath ID) + length_cm 36 cm — Edwards US IFU DOC-0254143A model table p.1.
- eSheath Optima length_cm 36 cm sheath working length — Edwards US IFU DOC-0555495A Table 1 p.2.
- WATCHMAN TruSteer french_sizes 12F ID (4.2 mm) / 17F OD (5.6 mm) + length_cm 67 cm working length — BSC US brochure SH-1659013-AA p.3 + US ordering table p.8.
- WATCHMAN FXD Curve french_sizes 12F ID (4.2 mm) / 15F OD (5.0 mm) — BSC WATCHMAN FLX US product list p.1 (SGL US / DBL US rows).
- Perclose ProGlide french_sizes 6F — SSED P960043/S118 p.1 ("Perclose ProGlide 6F SMC System").
- Confida wire_diameter_in GWBC30 0.035 in — K181001 p.5.
- Lunderquist Extra Stiff wire_diameter_in 0.035 in (p.5) + length_cm by catalog family 90/145/180/260/300 cm, LESDC/E-LESDC 260/300 cm (p.6) — K251596.
- Amplatz Extra Stiff wire_diameter_in 0.025/0.032/0.035/0.038 in + length_cm 80/100/145/180/260/300 cm — Cook US product page spec table (21 US-listed THSF-/THSCF-…-AES SKUs; prefixed; other GUDID SKUs not covered).
- Z-MED II diameters_mm 4–30 mm (20 sizes) + lengths_mm 20–60 mm — B. Braun IS US BAV brochure BIS06_041823 pp.2–3 (Z-MED II™ rows only, 77 of 91 GUDID SKUs).
Checked / still blank:
- PASCAL T-TEER: P220003S029A–D still 404 (re-checked once). TRUE BD-110009 still 403.
- WATCHMAN TruSeal french_sizes/length: only EU sell sheets (M635TS…, OUS) give 14F / 75 cm → not used. Perclose ProStyle french_sizes: IFU/US pages give no device French size → blank.
- openFDA PMA/510(k) last_updated still 2026-11-09 → no new decisions to check beyond sh25. Candidate for Jeff's call (not added): PASCAL Ace with Capture Clarity implant (PMA P220003/S028, approved 2026-09-23, design supplement; M-TEER) — no US IFU or GUDID record found yet. Not in scope/investigational: Amulet 360 (US IDE only).

## Pass sh28 — PASCAL Ace with Capture Clarity (MR implant system) new row (2026-12-02, /preview/ only, tag preview-passsh28). Jeff approved adding the row 2026-12-02 (card t43s2). Built on released v1.2.9 (sh26l), NOT on the parked sh27 work (branch wip-passSH27 / bundle / stash). Backup structural-specs-verified.pre-passSH28.csv. Overall 92.4% (583/631) → 91.8% (592/645): 8 cells filled + family/generation etc.; the drop is from the new row's 5 blank cells (implant_sizes, guide_size_fr, clip/arm/grasping width).
New row under Mitral TEER only: FDA PMA P220003/S028 (decision 2026-09-23, product code NKM, trade name "PASCAL Ace with Capture Clarity Valve Repair System – MR Implant System", Approval Order Statement "Approval for the PASCAL Ace with Capture Clarity Valve Repair System."). The record is mitral-only (NKM, MR implant system) → NO Tricuspid TEER row (tricuspid is covered by S029 on the PASCAL Precision T-TEER rows).
Sources (sources/passSH28/values.csv; docs cached in sources/passSH28/docs/):
- FDA PMA record P220003S028 (+ openFDA PMA JSON): family PASCAL, generation Latest, fda_approval_date 2026-09-23, fda_submission P220003/S028 (approved column: GUDID lists only base P220003/000).
- AccessGUDID DI 00690103221664 (published 2026-09-24; openFDA UDI not yet indexed): manufacturer Edwards Lifesciences LLC, catalog 30000ACEMRA (model 30000ACEMR), 1 SKU, product code NKM. No device sizes in GUDID.
- Edwards IFU DOC-0574696A (60058379001 A, 2026-03; eifu.edwards.com tmtt-production-eifus; English-only, "Caution: Federal (USA) law restricts…" in symbol legend p.28; indication matches a US-type prohibitive-risk degenerative-MR statement): approval_indications (p.2 §1.0), delivery_system (p.1–2), access_routes (p.1, p.6, p.9), independent_grasping (p.7 step 16). Treated as US labeling under the Oct-31 rule (US federal-law caution) — flagged for Jeff's review; the IFU-sourced cells can be blanked if he disagrees.
Left blank (not stated in the FDA record / IFU, nothing copied from PASCAL/PASCAL Ace/PASCAL Precision): implant_sizes (IFU states no implant sizes), guide_size_fr (IFU gives no guide-sheath French size), clip_width_mm, arm_length_mm, grasping_width_mm (no GUDID sizes, none in IFU). PMA labeling PDFs P220003S028A–D 404.

## Pass sh30 — PASCAL Precision T-TEER implant_sizes / delivery_system / access_routes (2026-12-06, /preview/ only, tag preview-passsh30). Jeff approved adding the 6 parked sh27 cells as written (card t46s281). Applied on current master; wip-passSH27 was not merged. Backup structural-specs-verified.pre-passSH30.csv. Overall 91.8% (592/645) → 92.7% (598/645). Tricuspid TEER 75% → 86%. 0 new conflicts (12 existing holds unchanged).
Filled (sources/passSH30/values.csv; IFU cached in sources/passSH30/docs/P220003S029D.pdf, matches the FDA file fetched 2026-12-06):
- PASCAL Precision T-TEER (PASCAL implant) and (PASCAL Ace implant): implant_sizes (two sizes, 20000IS and smaller-size 20000ISM; nitinol spacer/paddles/clasps, PET) from US IFU S029D p.1–2; delivery_system (20000IS or 20000ISM + guide sheath 20000GS + stabilizer 20000ST recommended) from p.1–2; access_routes (common femoral vein to right atrium, guide sheath tip in the right atrium, no transseptal crossing) from p.2 and p.8 §8.4.2 tricuspid steps.
Source is the FDA-posted Edwards PASCAL Precision System US IFU P220003/S029 labeling D (https://www.accessdata.fda.gov/cdrh_docs/pdf22/P220003S029D.pdf; Federal (USA) caution p.63; combined MR+TR indications p.3). Re-verified against the live PDF before applying. Values not copied from mitral PASCAL rows. guide_size_fr and clip/arm/grasping widths still blank (not stated in the IFU).

## Pass sh31 — align visual chrome with CRM Compare (2026-12-06, /preview/ only, tag preview-passsh31). Relayed Jeff request; not released to root. No data-cell changes. Fill unchanged at 92.7% (598/645).
Chrome only: drop trailing slash on live canonical/og:url and Guides self-URL (https://sh.cardiocrossreference.com; preview canonical keeps /preview/); add CRM apple-touch-icon (180×180 from SH favicon) and PWA/head meta with SH names; CRM body font-family + antialiased; Guides label "Structural Heart (TAVI/TEER)", links baked into HTML (CRM, Coronary, Structural, EP, Endovascular; apex/ci/sh/ep/evar, no trailing slashes); #gd computed style matched; #cat/#q SH-only control overrides removed (16px mobile search font kept to avoid iOS zoom); comparison table wrapped in CRM .wrap (card, overflow-x, min-width 900/760); main padding 14px / max-width 1400px; CRM-style footer with version, dataset pass and build date (no N/A-rows text).

## Pass sh32 — CRM-style view modes and one integrated comparison table (2026-12-06, /preview/ only, tag preview-passsh32). Relayed request (Coronary Bot, from Jeff); not released to root. No data-cell changes. Fill unchanged at 92.7% (598/645).
UI only: View dropdown (#view, label "View": Table view / Compact view / Stacked view, same order as CRM; default Compact under 600px else Table; explicit pick kept in the address as &v=t|c|s); replaces the old #vw Compact/Stacked/Desktop select and the sh-view localStorage key. The two-column supplier selector grid above the table is removed; each device column header now holds its device dropdown, Clear ✕, Quick info card (approval date, PMA/510(k), recalls matched, manufacturer; existing fields only) and Family ▸ (only where the dataset has 2+ models of the same family/supplier/category: 7 families; drawer lists them from existing fields with Swap into comparison; no family data added). Sticky left Attribute column (180px desktop, 120px phone) with Expand all / Collapse all; columns >=165px; header row is not pinned (as CRM); CRM floating model-name bar and column dots in Compact; section rows use CRM dark bars; table stays inside the sh31 .wrap overflow-x container. Tests moved from the removed selector grid to the header dropdowns (#hd .dsel / .clr / th.dh) with the same assertions; new tools/tview.py covers the view modes (wired into tui.py). tfeat now sends a browser User-Agent (Cloudflare 403 otherwise).

## Pass sh33 — TRUE Dilatation nominal / RBP / guidewire from Jeff's 2026-12-20 Drive uploads (2026-12-21, /preview/ only, tag preview-passsh33). Not released to root. Overall 92.7% (598/645) → 93.2% (601/645). Valvuloplasty balloon 85% → 96%. 0 new conflicts (12 existing holds unchanged).
Filled (sources/passSH33/values.csv; sell sheet cached in sources/passSH33/docs/BD-110009_True_Dilatation_Precision_Sell_Sheet.pdf):
- TRUE Dilatation nominal_pressure_atm: 3 atm; rbp_atm: 6 atm; guidewire_compat_in: 0.035 in (recommended) — BD True™ Dilatation Balloon Catheter "Precision" sell sheet BD-110009 p.2 ordering table (Recommended Guidewire 0.035"; Nominal 3 atm and RBP 6 atm for all listed sizes 18–28 mm, order codes 0184511–0284514, which match the GUDID TRUE DILATATION catalogs). BD, Tempe, AZ, USA; © 2024. No official URL on file (bd.com returned 403 on earlier passes; not re-fetched). Source file: Jeff Drive upload staged at /workspace/drive-staging-2026-12-21/endovascular/BD-110009 True Dilatation Precision Sell Sheet.pdf.
Checked, no fill:
- Same sheet p.2: balloon length 4.5 cm (= existing 45 mm), shaft 110 cm, sheath 11–14 Fr, diameters 18–28 mm, indication balloon aortic valvuloplasty — consistent with existing cells.
- SAFARI2 US product brochure (filename SH-322921-AF-US; printed footer code SH-2111512-AA; © 2025 Boston Scientific; Federal law (USA) caution p.6): curve dimensions, distal grind, taper 0.027" to 0.007", 0.035 in, 275 cm, catalogs and indications agree with existing cells. Open gaps family, generation, fda_approval_date, fda_submission, stiffness are not stated (p.3 "Wire stiffness optimizes rail support" is a marketing phrase, not a stiffness specification). Cached sources/passSH33/docs/.
- BD True™ Flow Valvuloplasty Perfusion Catheter brochures BD-32391v2 and BD-32397v2: different product (order codes TF0183511–TF0263516), not a guide row. Its 3 atm / 6 atm values were not copied to TRUE Dilatation.
- Out of scope: Abbott Trifecta GT surgical valve IFU ARTEN600065187 A; Trifecta Valve Series Sizer Set IFU ARTMT600085836 A; Amplatzer Septal Occluder IFU ARTEN600196097 B.

## Pass sh34 — US blank search (2026-12-25, /preview/ only, tag preview-passsh34). Not released to root. Overall 93.2% (601/645) → 94.1% (607/645). 6 cells filled, 0 new conflicts (12 existing holds unchanged).
Filled (sources/passSH34/values.csv; sources cached in sources/passSH34/docs/):
- Safari tip_config — Boston Scientific US product page "Safari Pre-Shaped TAVI Guidewire" (en-US), specifications figure "Specifications for 260 cm and 300 cm Safari Guidewire": pre-shaped double curve; Small curve 1.7"/4.2 cm and 1.7"/4.25 cm, distal grind 16 cm; Large curve 1.9"/4.8 cm and 2.0"/5.05 cm, distal grind 18 cm. https://www.bostonscientific.com/en-US/products/guidewires/safari.html
- Safari coating — same page, Product Details: LUBRIGREEN™ PTFE coating.
- PASCAL Precision (PASCAL implant), PASCAL Precision (PASCAL Ace implant), PASCAL Precision T-TEER (PASCAL implant), PASCAL Precision T-TEER (PASCAL Ace implant): guide_size_fr — Edwards PASCAL Precision US Technical Specifications PP-US-7498 v6.0 p.2 ("CAUTION: US law restricts…"; lists 20000ISA PASCAL MR or TR, 20000ISMA PASCAL Ace MR, 20000ISMTA PASCAL Ace TR; guide sheath 20000GSA): proximal shaft OD 7.3 mm / 22F, proximal shaft ID 5.8 mm / 17F, working length 79 cm. Not applied to PASCAL Ace with Capture Clarity (30000ACEMRA), which this sheet does not name.
Checked, left blank: implant dimension drawings on PP-US-7498 p.1 are unlabeled, so clip width / arm length / grasping width were not assigned. Safari fda_submission, stiffness, core_material, wire_use; SAFARI2 fda_submission and stiffness; Confida stiffness; Amplatz Extra Stiff fda_submission (K171764 is "Fixed Core Wire Guides", not named Amplatz Extra Stiff); Sentrant sheath_id_od; Z-MED II nominal pressure; Perclose ProStyle french_sizes; BRK french_sizes and needle_curves; VersaCross kit-level fda_submission; TruSeal french_sizes and length; SAPIEN 3 valve_position and SAPIEN 3 family delivery_profile. No official US exact-model statement found.
