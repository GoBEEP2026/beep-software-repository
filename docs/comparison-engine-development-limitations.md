
# B.E.E.P. Software Consistency Repository
## Comparison Engine Development Limitations

| Document Control | Value |
|---|---|
| Document Version | 1.0.0 |
| Document Status | DEVELOPMENT |
| Initial Publication Date | 2026-12-15 |
| Governance Authority | B.E.E.P. Board of Directors |
| Technical Findings | CE-001 through CE-024 |
| Originating Review | Step 18.9E-4E-2 |
| Operational Approval | Not Granted |

---

## 1. Purpose

This document records known technical limitations, testing gaps,
and future development requirements associated with the B.E.E.P.
Software Consistency Repository comparison engine and reporting
framework.

The purpose of this document is to:

- Preserve identified technical findings.
- Establish traceable corrective development requirements.
- Distinguish diagnostic comparisons from formal technical assessments.
- Prevent incomplete comparison results from being interpreted as
  comprehensive software consistency determinations.
- Establish operational readiness requirements.
- Support future technical review and Board authorization.

This document is a development record. It does not constitute
formal Board adoption, software certification, or authorization
to conduct operational vendor assessments.

## 2. Scope

The originating technical review included the following files:

- comparison-engine/compare.py
- comparison-engine/integrated_compare.py
- comparison-engine/report_generator.py
- comparison-engine/test_report_generator.py
- comparison-engine/test_integrated_compare.py

The review also considered the reported HPXML parser workflow
results and generated sample comparison report.

The review was conducted through static source inspection and
examination of reported workflow evidence.

This document does not represent a comprehensive assessment of
every repository component.

## 3. Current Comparison Architecture

### 3.1 Basic Diagnostic Comparison

The basic comparison engine:

- Loads data through the advanced HPXML parser.
- Normalizes component ordering using available identifiers.
- Converts structured data into flattened field paths.
- Compares extracted field values using exact equality.
- Returns individual field differences.
- Returns the total number of compared fields.
- Returns the number of detected differences.

The basic comparison engine is intended to support diagnostic
investigation of extracted HPXML data.

Its results must not automatically be interpreted as meaningful
energy performance or energy code compliance discrepancies.

### 3.2 Integrated Technical Comparison

The integrated comparison engine currently:

- Extracts building information.
- Matches wall components using the component matching engine.
- Compares nominal wall insulation R-values.
- Compares assembly wall R-values.
- Identifies ambiguous wall matches.
- Identifies unmatched wall components.
- Returns building characteristics for both input files.

The current integrated comparison engine does not provide
comprehensive building or system comparisons.

### 3.3 Standardized JSON Reporting

The current report generator:

- Uses the integrated comparison engine.
- Reports matched wall counts.
- Reports wall insulation differences.
- Reports ambiguous and unmatched wall components.
- Includes building characteristics from both input files.
- Assigns an initial review status of UNREVIEWED.

The current report summary is limited to integrated wall
comparison results.

The report does not establish comprehensive equivalence between
two energy modeling software submissions.

## 4. Originating Investigation

During workflow security hardening, the following results
were observed:

| Verification Item | Result |
|---|---|
| HPXML parser workflow execution | Successful |
| Basic diagnostic comparison differences | 3 |
| Integrated report input differences | 1 |
| Integrated wall nominal R-value difference | R-15 versus R-13 |
| Report review status | UNREVIEWED |
| Report schema version | 1.0 |

The difference in reported counts is explained by the different
comparison scopes of the basic and integrated engines.

The basic comparison engine evaluates flattened extracted fields.

The integrated comparison engine evaluates matched wall insulation
properties.

The report generator counts differences returned by the integrated
wall comparison.

The two difference counts are therefore not directly equivalent.

The exact identity of the third basic diagnostic difference
remains subject to verification.

No evidence was identified during this investigation establishing
that the difference in counts was introduced by workflow
security hardening.

## 5. Technical Findings Register

Priority classifications are preliminary development
recommendations and are subject to technical review.

| ID | Finding | Priority | Status |
|---|---|---|---|
| CE-001 | Basic engine includes component identifiers in field comparisons. | HIGH | OPEN |
| CE-002 | Basic engine does not establish physical component equivalence. | HIGH | OPEN |
| CE-003 | Technical field comparisons lack field-specific numerical tolerances. | MEDIUM | OPEN |
| CE-004 | Missing fields and explicit null values may be indistinguishable. | HIGH | OPEN |
| CE-005 | Empty component structures may not be represented in flattened results. | MEDIUM | OPEN |
| CE-006 | Basic and integrated comparison scopes differ. | HIGH | CONFIRMED |
| CE-007 | Integrated comparison does not evaluate windows. | HIGH | OPEN |
| CE-008 | Integrated wall comparisons evaluate only nominal and assembly R-values. | HIGH | OPEN |
| CE-009 | Building-level differences are not included in report difference counts. | HIGH | OPEN |
| CE-010 | Geometry-based component matching criteria require dedicated review. | HIGH | REVIEW REQUIRED |
| CE-011 | Report summary terminology may imply broader comparison coverage than implemented. | HIGH | OPEN |
| CE-012 | Report reference home identification is hardcoded. | HIGH | OPEN |
| CE-013 | Report reference home version identification is absent. | HIGH | OPEN |
| CE-014 | Report input and software traceability is limited. | HIGH | OPEN |
| CE-015 | Report tests do not verify expected technical difference counts. | HIGH | OPEN |
| CE-016 | Report tests do not verify individual technical findings. | HIGH | OPEN |
| CE-017 | Report tests lack multi-reference-home and version coverage. | HIGH | OPEN |
| CE-018 | Report tests verify only partial serialization consistency. | MEDIUM | OPEN |
| CE-019 | Report tests lack formal unit test count enforcement. | MEDIUM | OPEN |
| CE-020 | Assembly R-value differences are not exercised in the reviewed integrated test. | HIGH | OPEN |
| CE-021 | Ambiguous and unmatched scenarios are not exercised in the reviewed integrated test. | MEDIUM | OPEN |
| CE-022 | Equivalent numerical representations may produce technical differences. | HIGH | OPEN |
| CE-023 | The reviewed integrated test does not exercise complete HPXML file comparison. | HIGH | OPEN |
| CE-024 | Integrated comparison tests lack formal unit test count enforcement. | MEDIUM | OPEN |

Confirmation of a finding does not constitute corrective
resolution or formal acceptance.

## 6. Comparison Classification Framework

Future development should distinguish the following
comparison classifications.

### 6.1 Level 1 - Diagnostic Field Comparison

Diagnostic comparison identifies differences between extracted
HPXML fields.

Diagnostic differences may include:

- Component identifiers.
- Numerical representations.
- Missing fields.
- Structural differences.
- Building characteristics.
- Technical input values.

Diagnostic findings require interpretation before being
classified as meaningful technical discrepancies.

### 6.2 Level 2 - Technical Component Comparison

Technical comparison evaluates meaningful differences between
corresponding building components and systems.

Technical comparisons should incorporate:

- Physical component matching.
- Standardized numerical representations.
- Consistent measurement units.
- Field-specific comparison requirements.
- Approved technical tolerances.
- Missing-data identification.
- Ambiguous component identification.
- Unmatched component identification.

Technical comparisons must distinguish differences that have
potential performance or compliance implications from
differences that are solely representational.

### 6.3 Level 3 - Formal Consistency Assessment

Formal consistency assessment associates technical comparison
results with verified governance and submission information.

Required information should include:

- Reference home identification.
- Reference home version.
- Reference home production eligibility.
- Authorized compliance pathway.
- Assigned test cycle.
- Vendor submission identification.
- Software product identification.
- Software product version.
- Calculation engine version.
- Input file integrity verification.
- Comparison methodology identification.
- Technical review findings.
- Applicable approval records.

Formal consistency assessments require applicable technical
review and governance authorization.

Report generation alone does not establish formal acceptance.

## 7. Technical Comparison Expansion Requirements

Future comparison capabilities should be developed and
evaluated for the following residential building categories.

### 7.1 Building Characteristics

- Conditioned floor area.
- Conditioned building volume.
- Number of bedrooms.
- Building configuration.
- Applicable climate zone.
- Other required reference building characteristics.

### 7.2 Building Thermal Envelope

- Above-grade walls.
- Below-grade walls.
- Windows and glazed doors.
- Opaque doors.
- Ceilings and roofs.
- Floors.
- Foundations and slabs.
- Thermal boundary locations.
- Insulation characteristics.
- Assembly thermal performance.
- Component area and orientation.
- Applicable adjacency conditions.

### 7.3 Fenestration

- Window area.
- Window orientation.
- U-factor.
- Solar heat gain coefficient.
- Applicable shading characteristics.
- Component association and matching.

### 7.4 Air Infiltration

- Infiltration measurement values.
- Measurement units.
- Reference pressure.
- Conditioned volume assumptions.
- Applicable infiltration modeling inputs.

### 7.5 Mechanical Systems

- Heating equipment.
- Cooling equipment.
- Equipment capacity.
- Equipment efficiency.
- Distribution systems.
- Duct insulation.
- Duct leakage.
- Equipment and distribution system location.
- Applicable system controls.

### 7.6 Mechanical Ventilation

- Ventilation system type.
- Required and modeled airflow.
- Fan energy.
- System controls.
- Applicable heat or energy recovery characteristics.

### 7.7 Domestic Hot Water

- Equipment type.
- Equipment efficiency.
- Fuel type.
- Distribution characteristics.
- Applicable controls.

### 7.8 Energy Modeling Outputs

- Annual energy consumption.
- Annual energy consumption by end use.
- Heating loads.
- Cooling loads.
- Energy Rating Index results.
- Applicable simulated performance results.
- Other authorized compliance pathway results.

These categories represent proposed future development
requirements, not currently implemented comparison capabilities.

## 8. Numerical Comparison Requirements

Future technical comparison procedures should distinguish:

- Exact numerical equality.
- Equivalent numerical representations.
- Unit conversion.
- Measurement precision.
- Approved rounding requirements.
- Field-specific absolute tolerances.
- Field-specific relative tolerances.
- Missing values.
- Explicit null values.
- Invalid numerical values.

Numerical normalization must occur before applicable technical
tolerance evaluation.

Technical tolerances must be documented, justified, tested,
and authorized through applicable B.E.E.P. governance procedures.

A universal numerical tolerance must not be adopted without
evaluating its suitability for individual technical fields.

## 9. Component Matching Requirements

Future component matching procedures should establish:

- Documented matching criteria.
- Applicable geometry attributes.
- Component type compatibility.
- Orientation comparison requirements.
- Area comparison requirements.
- Adjacency comparison requirements.
- Treatment of different vendor identifiers.
- Treatment of component ordering.
- Treatment of duplicate components.
- Treatment of ambiguous matches.
- Treatment of unmatched components.
- Treatment of subdivided or aggregated components.

Different vendor identifiers alone should not establish
a technical performance discrepancy.

Ambiguous matches must not be silently accepted.

Unmatched components must remain visible in comparison results.

The current component matching implementation requires
additional dedicated source review.

## 10. Report Scope and Traceability Requirements

Future comparison reports should explicitly identify:

- Report schema version.
- Report identifier.
- Report generation timestamp.
- Comparison classification.
- Comparison scope.
- Evaluated component categories.
- Unevaluated component categories.
- Reference home identifier.
- Reference home version.
- Applicable reference file checksums.
- Vendor submission identifiers.
- Input filenames.
- Input file SHA-256 checksums.
- Software product and version.
- Calculation engine version.
- Comparison engine version.
- Repository commit identifier.
- Applicable comparison methodology.
- Applicable technical tolerance policy.
- Technical review status.

Reference home identification must not depend on a hardcoded
identifier when multiple reference homes or versions are supported.

Report metadata must be derived from or verified against
appropriate authoritative repository and submission records.

Reports must distinguish verified metadata from
vendor-provided or unverified metadata.

## 11. Report Summary Requirements

Future report summaries should distinguish:

- Diagnostic field differences.
- Technical component differences.
- Building characteristic differences.
- Matched components.
- Ambiguous component matches.
- Unmatched components.
- Missing required information.
- Invalid information.
- Unevaluated component categories.

Summary counts must reconcile with their corresponding
detailed report sections.

Different comparison classifications must not be combined
without an explicitly documented counting methodology.

A zero-difference result must not be interpreted as
comprehensive equivalence when required comparison
categories have not been evaluated.

## 12. Automated Testing Requirements

Future comparison and reporting tests should include:

- Equivalent components with different identifiers.
- Equivalent components in different orders.
- Nominal R-value differences.
- Assembly R-value differences.
- Window U-factor differences.
- Window SHGC differences.
- Building characteristic differences.
- Equivalent numerical representations.
- Approved tolerance boundary conditions.
- Missing fields and explicit null values.
- Invalid numerical values.
- Empty component structures.
- Ambiguous component matches.
- Unmatched components.
- Multiple reference homes.
- Multiple reference home versions.
- Input file integrity verification.
- Report metadata accuracy.
- Expected technical difference counts.
- Individual technical finding accuracy.
- Complete report serialization consistency.
- Explicit comparison scope.
- Invalid input rejection.
- Complete HPXML-to-report integration.
- Preservation of unreviewed status.

Future development should establish formal unit test suites
and explicit test count enforcement consistent with the
repository's existing validation framework.

Printed success messages must not be represented as
independently executed unit tests.

Existing successful comparison behavior must be preserved
unless a documented and authorized change establishes
different requirements.

## 13. Corrective Development Sequence

### Phase 1 - Repository Security Hardening

Complete the existing repository security and governance
hardening roadmap.

This includes applicable workflow dependency controls,
execution restrictions, dependency integrity controls,
and regression verification.

### Phase 2 - Technical Comparison Expansion

- Review the advanced HPXML parser.
- Review component matching implementation.
- Establish comparison field requirements.
- Establish numerical normalization requirements.
- Develop technical tolerance requirements.
- Expand building and component comparison coverage.
- Develop comprehensive automated tests.

### Phase 3 - Reporting Integrity and Traceability

- Establish explicit comparison scope.
- Expand report metadata.
- Establish reference home version identification.
- Associate reports with verified vendor submissions.
- Establish input file integrity verification.
- Reconcile summary counts with detailed findings.
- Establish report schema evolution requirements.
- Expand report validation and automated testing.

### Phase 4 - Operational Readiness

- Complete technical findings resolution.
- Verify required automated test coverage.
- Complete controlled acceptance and rejection demonstrations.
- Verify applicable production governance controls.
- Complete required technical review.
- Obtain applicable Board authorization.

The development sequence may be revised through documented
technical review and applicable governance procedures.

## 14. Technical Findings Resolution

Each technical finding should retain its original identifier.

Corrective resolution records should include:

- Finding identifier.
- Description of corrective action.
- Affected repository files.
- Associated commit or pull request.
- Verification requirements.
- Automated test evidence.
- Technical review disposition.
- Remaining limitations.
- Resolution date.

Findings must not be considered resolved solely because
source code has been modified.

Resolution requires appropriate verification evidence.

A finding may be deferred or accepted as a documented
limitation only through applicable technical review and
governance procedures.

## 15. Operational Readiness Restrictions

The current comparison engine and report generator remain
development capabilities.

Current reports must not be represented as:

- Comprehensive software consistency determinations.
- Formal vendor acceptance decisions.
- Energy modeling software certifications.
- Independent confirmation of energy code compliance.
- Complete technical equivalence determinations.
- Board-approved consistency assessments.

Formal operational use requires resolution or authorized
disposition of applicable technical findings, verified
comparison coverage, appropriate report traceability,
and satisfaction of applicable governance requirements.

The reference home and vendor submission governance
validators do not independently establish the completeness
or accuracy of comparison engine results.

## 16. Outstanding Investigation Items

The following items remain subject to verification:

1. Identify the exact third difference returned by the
   basic diagnostic comparison engine.

2. Review the advanced HPXML parser extraction scope.

3. Review the component matching algorithm and its
   matching criteria.

4. Review component matching and component ordering
   test coverage.

5. Confirm the required pull request checks associated
   with the HPXML workflow hardening changes.

6. Establish detailed corrective development requirements
   for each applicable technical finding.

These items must not be represented as completed until
supporting evidence has been reviewed.

## 17. Governance and Administration

The B.E.E.P. Board of Directors retains applicable
governance and final approval authority.

Technical development, testing, and documentation do not
independently establish Board approval.

This document remains in DEVELOPMENT status until
appropriately reviewed and adopted.

Changes to this document should be maintained through
repository version control.

## 18. Revision History

| Version | Date | Status | Description |
|---|---|---|---|
| 1.0.0 | 2026-12-15 | DEVELOPMENT | Initial documentation of comparison engine limitations, technical findings CE-001 through CE-024, corrective development requirements, and operational readiness restrictions. |

---

Building Energy Efficiency Professionals (B.E.E.P.)

"The Professionals Behind the Performance"
