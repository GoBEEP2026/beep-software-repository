# B.E.E.P. Python Dependency Review Log

## Document Control

| Field | Value |
|---|---|
| Organization | Building Energy Efficiency Professionals (B.E.E.P.) |
| Repository | B.E.E.P. Software Consistency Repository |
| Document Identifier | BEEP-PYDEP-LOG-001 |
| Document Version | 1.0.0 |
| Established Date | 2026-12-16 |
| Status | DEVELOPMENT |
| Governing Policy | BEEP-PYDEP-POL-001 |
| Governing Procedure | BEEP-PYDEP-PROC-001 |
| Initial Dependency Baseline | BEEP-PYDEP-001 |
| Approval Authority | B.E.E.P. Board of Directors |
| Operational Approval | Not Granted |
| Record Maintenance | Continuing |

---

## 1. Purpose

This document establishes the permanent historical
record of Python dependency security reviews conducted
for the B.E.E.P. Software Consistency Repository.

The review log shall support:

- Dependency inventory traceability.
- Vulnerability assessment documentation.
- Package distribution integrity verification.
- Runtime compatibility assessments.
- Security finding identification.
- Corrective action tracking.
- Dependency baseline change history.
- Regression testing documentation.
- Technical review traceability.
- Governance authorization traceability.
- Historical evidence preservation.
- Continuing security review scheduling.

This document shall remain consistent with:

- BEEP-PYDEP-POL-001.
- BEEP-PYDEP-PROC-001.

Where a conflict exists, the applicable authorized
governing policy shall take precedence.

---

## 2. Record Maintenance Requirements

The dependency review log shall be maintained as
a continuing historical record.

Each completed review shall receive a unique
review identifier.

Review identifiers shall follow the format:

BEEP-PYDEP-REV-YYYY-NNN

Example:

BEEP-PYDEP-REV-2026-001

Review identifiers shall not be reused.

Each security finding shall receive a unique
finding identifier.

Finding identifiers should follow the format:

BEEP-PYDEP-FIND-YYYY-NNN

Example:

BEEP-PYDEP-FIND-2026-001

Previously established development finding identifiers
may be retained as cross-references.

Historical review entries shall not be silently
deleted, overwritten, or replaced.

Corrections shall identify:

- Original review or finding identifier.
- Correction date.
- Person responsible for the correction.
- Reason for the correction.
- Corrected information.
- Supporting evidence.
- Applicable authorization, where required.

The review log shall distinguish between:

- Directly verified evidence.
- Administrator-reported results.
- Independently reviewed evidence.
- Unverified information.
- Incomplete assessments.
- Outstanding implementation requirements.
- Formal authorization decisions.

Successful development activities shall not be
represented as operational authorization.

---

## 3. Applicable Dependency Baseline

### 3.1 Initial Baseline Identification

| Field | Value |
|---|---|
| Baseline Identifier | BEEP-PYDEP-001 |
| Baseline Version | 1.0.0 |
| Established Date | 2026-12-16 |
| Status | DEVELOPMENT |
| Operational Approval | Not Granted |
| Supported Python Runtime | CPython 3.11 |
| Supported Platform | Linux x86-64 |
| Execution Environment | GitHub Actions |
| Distribution Type | Binary wheels |
| Authorized Package Index | https://pypi.org/simple |
| Authorized Distribution Host | files.pythonhosted.org |

### 3.2 Authoritative Dependency Lock File

vendor-submissions/requirements.lock.txt

### 3.3 Initial Dependency Inventory

| Package | Version | Classification |
|---|---|---|
| jsonschema | 4.26.0 | Direct |
| attrs | 26.1.0 | Transitive |
| jsonschema-specifications | 2025.9.1 | Transitive |
| referencing | 0.37.0 | Transitive |
| rpds-py | 2026.9.1 | Transitive |
| typing-extensions | 4.16.0 | Transitive |

Initial inventory totals:

- Direct dependencies: 1.
- Transitive dependencies: 5.
- Total dependencies: 6.

This inventory records the initial development baseline.

Future reviews shall reference the applicable
authoritative lock file and baseline version.

---

## 4. Review Type Classification

| Review Type | Description |
|---|---|
| INITIAL_BASELINE | Establishment of a dependency baseline |
| MONTHLY_SECURITY | Routine vulnerability and package maintenance review |
| QUARTERLY_RUNTIME | Runtime and execution environment review |
| ANNUAL_POLICY | Policy and procedure effectiveness review |
| DEPENDENCY_CHANGE | Proposed dependency baseline modification |
| EVENT_DRIVEN | Review initiated by a relevant security event |
| INCIDENT_RESPONSE | Suspected or confirmed security incident |
| FOLLOW_UP | Review of previously identified findings |

A review may address more than one review type
when the applicable scope is documented.

---

## 5. Assessment Source Classification

Each applicable assessment source shall receive
one of the following classifications.

| Classification | Meaning |
|---|---|
| COMPLETED | Applicable assessment completed |
| PARTIALLY_COMPLETED | Assessment completed with material limitations |
| UNAVAILABLE | Source could not be accessed or evaluated |
| NOT_APPLICABLE | Source not applicable to the documented review scope |

Unavailable or incomplete assessment sources
shall not be represented as returning zero
known vulnerabilities.

Assessment limitations shall be documented.

---

## 6. Vulnerability Applicability Classification

| Classification | Meaning |
|---|---|
| CONFIRMED_APPLICABLE | Available evidence establishes applicability |
| POTENTIALLY_APPLICABLE | Additional investigation is required |
| NOT_APPLICABLE | Evidence supports non-applicability |
| UNRESOLVED | Available information is insufficient |

Each identified vulnerability shall include
a documented applicability determination.

A finding of zero known vulnerabilities shall
be limited to the assessed packages, versions,
sources, and assessment date.

---

## 7. Security Finding Status

| Status | Meaning |
|---|---|
| OPEN | Finding identified and unresolved |
| UNDER_REVIEW | Finding is being evaluated |
| REMEDIATION_PROPOSED | Corrective action has been proposed |
| REMEDIATION_IN_PROGRESS | Corrective action is underway |
| RESOLVED | Resolution supported by evidence |
| NOT_APPLICABLE | Evidence supports non-applicability |
| EXCEPTION_AUTHORIZED | Applicable exception formally authorized |

Historical finding status changes shall remain
traceable.

An unresolved finding shall not be removed
solely because a subsequent review has begun.

---

## 8. Review Disposition Classification

| Disposition | Meaning |
|---|---|
| DEVELOPMENT_ACCEPTABLE | Acceptable for continued development |
| REMEDIATION_REQUIRED | Corrective action is required |
| ADDITIONAL_REVIEW_REQUIRED | Available evidence is insufficient |
| TECHNICAL_REVIEW_PENDING | Independent technical review is outstanding |
| AUTHORIZATION_PENDING | Applicable governance authorization is outstanding |
| OPERATIONALLY_AUTHORIZED | Formal operational authorization is documented |
| SUSPENDED | Affected operational activities are suspended |

Review dispositions shall be supported by
documented evidence.

Only applicable formal Board authorization
may establish an OPERATIONALLY_AUTHORIZED
disposition.

---

## 9. Evidence Verification Classification

The following classifications shall be used
to describe the basis of recorded results.

| Classification | Meaning |
|---|---|
| DIRECTLY_VERIFIED | Supporting evidence was directly examined |
| ADMINISTRATOR_REPORTED | Result confirmed by the repository administrator |
| INDEPENDENTLY_REVIEWED | Evidence examined by an independent technical reviewer |
| UNVERIFIED | Result has not been sufficiently verified |
| NOT_PERFORMED | Assessment or verification was not conducted |
| NOT_APPLICABLE | Verification is outside the applicable review scope |

These classifications describe the evidence basis.

They shall not substitute for assessment results,
technical recommendations, or authorization decisions.

Evidence may be directly verified without having
received independent technical review.

---

## 10. Continuing Review Schedule

The initial development review schedule is based
on the requirements established in
BEEP-PYDEP-POL-001 and BEEP-PYDEP-PROC-001.

| Review Activity | Frequency | Initial Target Date | Status |
|---|---|---|---|
| Dependency vulnerability review | Monthly | 2027-01-16 | Scheduled |
| Package withdrawal review | Monthly | 2027-01-16 | Scheduled |
| Package maintenance review | Monthly | 2027-01-16 | Scheduled |
| Python runtime review | Quarterly | 2027-03-16 | Scheduled |
| Package installer review | Quarterly | 2027-03-16 | Scheduled |
| GitHub Actions runner review | Quarterly | 2027-03-16 | Scheduled |
| Policy and procedure review | Annually | 2027-12-16 | Scheduled |
| Security incident review | Event-driven | As required | Continuing |
| Dependency change review | Before authorization | As required | Continuing |

Scheduled dates represent documented review targets.

Automated monitoring and reminder mechanisms
have not yet been established.

Future review dates shall be updated following
completion of the applicable review.

Overdue reviews shall be documented and addressed.

---

## 11. Historical Review Register

| Review Identifier | Review Date | Review Type | Baseline Version | Disposition |
|---|---|---|---|---|
| BEEP-PYDEP-REV-2026-001 | 2026-12-16 | INITIAL_BASELINE | 1.0.0 | Review in progress |

The initial historical dependency review has
been established for the development baseline.

Supporting assessment evidence, security findings,
corrective actions, and the final development
review disposition shall be recorded in the
applicable historical review entry.

Establishment of this review entry does not
constitute completion of the review or
operational authorization.

---

## 12. Historical Review Entry Template

The following template shall be used when
recording dependency security reviews.

### Review Identification

| Field | Value |
|---|---|
| Review Identifier | Pending |
| Review Type | Pending |
| Review Date and Time | Pending |
| Reviewer | Pending |
| Reviewer Role | Pending |
| Repository Branch | Pending |
| Repository Commit | Pending |
| Pull Request | Pending |
| Dependency Baseline | Pending |
| Baseline Version | Pending |
| Policy Version | Pending |
| Procedure Version | Pending |
| Review Scope | Pending |

### Dependency Inventory Results

| Package | Version | Classification | Verification Result | Evidence Basis |
|---|---|---|---|---|
| Pending | Pending | Pending | Pending | Pending |

### Vulnerability Assessment Sources

| Source | Assessment Date | Assessment Status | Findings | Evidence Reference |
|---|---|---|---|---|
| Open Source Vulnerabilities | Pending | Pending | Pending | Pending |
| GitHub Advisory Database | Pending | Pending | Pending | Pending |
| National Vulnerability Database | Pending | Pending | Pending | Pending |
| Python Package Index | Pending | Pending | Pending | Pending |
| Official package advisories | Pending | Pending | Pending | Pending |
| Official maintainer announcements | Pending | Pending | Pending | Pending |

### Package-Specific Vulnerability Results

| Package | Version | Source | Advisory Identifier | Applicability | Severity |
|---|---|---|---|---|---|
| Pending | Pending | Pending | Pending | Pending | Pending |

### Package Withdrawal and Maintenance Results

| Package | Version | Distribution Available | Yanked | Maintenance Concerns |
|---|---|---|---|---|
| Pending | Pending | Pending | Pending | Pending |

### Distribution Integrity Verification

| Package | Version | Distribution Filename | SHA-256 Match | Size Match | Result |
|---|---|---|---|---|---|
| Pending | Pending | Pending | Pending | Pending | Pending |

Supporting evidence shall preserve the complete
published and independently calculated SHA-256
digests, distribution sizes, download source,
verification date, and applicable yanking status.

### Runtime Compatibility Assessment

| Environment Component | Verified Value | Assessment Result |
|---|---|---|
| Python implementation | Pending | Pending |
| Python version | Pending | Pending |
| pip version | Pending | Pending |
| Operating system | Pending | Pending |
| Processor architecture | Pending | Pending |
| GitHub Actions runner | Pending | Pending |
| Binary wheel compatibility | Pending | Pending |
| Dependency compatibility | Pending | Pending |

### Regression Testing Results

| Validation Category | Required Count | Verified Count | Result |
|---|---|---|---|
| Reference unit test suites | Pending | Pending | Pending |
| Vendor unit test suites | Pending | Pending | Pending |
| Reference unit tests | Pending | Pending | Pending |
| Vendor unit tests | Pending | Pending | Pending |
| Technical review demonstrations | Pending | Pending | Pending |
| Audit history demonstrations | Pending | Pending | Pending |
| Production governance demonstrations | Pending | Pending | Pending |
| Dependency security demonstrations | Pending | Pending | Pending |
| Required pull request checks | Pending | Pending | Pending |

Additional applicable workflow executions and
artifact review results shall be documented.

Record the actual execution identifiers,
repository commits, evidence basis, and
supporting evidence references.

### Identified Findings

| Finding Identifier | Description | Priority | Status |
|---|---|---|---|
| Pending | Pending | Pending | Pending |

### Recommended Actions

| Action Identifier | Description | Responsible Party | Target Date | Status |
|---|---|---|---|---|
| Pending | Pending | Pending | Pending | Pending |

### Assessment Limitations

Record unavailable sources, incomplete reviews,
unverified results, unsupported environments,
and other material assessment limitations.

### Supporting Evidence Register

| Evidence Identifier | Description | Location or Reference | Verification Basis |
|---|---|---|---|
| Pending | Pending | Pending | Pending |

### Review Disposition

| Field | Value |
|---|---|
| Review Disposition | Pending |
| Disposition Justification | Pending |
| Independent Technical Review | Pending |
| Technical Reviewer | Pending |
| Board Authorization | Pending |
| Authorization Record | Pending |
| Next Scheduled Review | Pending |

---
## 12A. Historical Review — BEEP-PYDEP-REV-2026-001

### 12A.1 Review Identification

| Field | Value |
|---|---|
| Review Identifier | BEEP-PYDEP-REV-2026-001 |
| Review Type | INITIAL_BASELINE |
| Review Date | 2026-12-16 |
| Review Status | IN_PROGRESS |
| Reviewing Authority | Repository Administrator |
| Reviewer Identity | Pending confirmation |
| Reviewer Role | Development repository administration |
| Repository Branch | reference-home-versioning |
| Pull Request | 16 |
| Repository Commit | Pending evidence reconciliation |
| Pre-Locking Regression Commit | 3ae0fdb |
| Dependency Baseline | BEEP-PYDEP-001 |
| Baseline Version | 1.0.0 |
| Policy Identifier | BEEP-PYDEP-POL-001 |
| Policy Version | 1.0.0 |
| Procedure Identifier | BEEP-PYDEP-PROC-001 |
| Procedure Version | 1.0.0 |
| Review Log Identifier | BEEP-PYDEP-LOG-001 |
| Review Log Version | 1.0.0 |
| Baseline Status | DEVELOPMENT |
| Operational Approval | Not Granted |

The review encompasses the initial Python dependency
security implementation conducted on December 16,
2026.

The governing policy, procedure, and review log
were established during the same development
milestone.

This historical entry consolidates the available
development evidence. It does not represent an
independent technical review.

The pre-locking regression commit shall not be
represented as the post-locking validation commit.

### 12A.2 Review Objectives

The objectives of this initial review are to:

1. Establish the authoritative dependency inventory.
2. Identify direct and transitive dependencies.
3. Assess known dependency vulnerabilities.
4. Verify authorized package distribution availability.
5. Verify package distribution yanking status.
6. Verify published package SHA-256 digests.
7. Independently calculate package SHA-256 digests.
8. Establish an exact dependency version baseline.
9. Establish the authoritative dependency lock file.
10. Verify locked dependency installation controls.
11. Verify installed dependency compatibility.
12. Verify installed dependency versions.
13. Demonstrate rejection of invalid package hashes.
14. Demonstrate rejection of missing package hashes.
15. Demonstrate rejection of unpinned dependencies.
16. Demonstrate rejection of modified distributions.
17. Verify authoritative lock file preservation.
18. Document applicable regression results.
19. Identify remaining security implementation gaps.
20. Establish continuing dependency review requirements.

### 12A.3 Dependency Inventory Results

| Package | Version | Classification | Verification Result | Evidence Basis |
|---|---|---|---|---|
| jsonschema | 4.26.0 | Direct | Matches established lock file | DIRECTLY_VERIFIED |
| attrs | 26.1.0 | Transitive | Matches established lock file | DIRECTLY_VERIFIED |
| jsonschema-specifications | 2025.9.1 | Transitive | Matches established lock file | DIRECTLY_VERIFIED |
| referencing | 0.37.0 | Transitive | Matches established lock file | DIRECTLY_VERIFIED |
| rpds-py | 2026.9.1 | Transitive | Matches established lock file | DIRECTLY_VERIFIED |
| typing-extensions | 4.16.0 | Transitive | Matches established lock file | DIRECTLY_VERIFIED |

Inventory totals:

| Inventory Category | Count |
|---|---:|
| Direct dependencies | 1 |
| Transitive dependencies | 5 |
| Total locked dependencies | 6 |

Authoritative dependency lock file:

vendor-submissions/requirements.lock.txt

The supplied dependency lock file contents were
reviewed against the established development
dependency baseline.

This verification does not establish that every
package installed in the execution environment
has been independently inventoried.

### 12A.4 Applicable Execution Environment

| Environment Component | Established Requirement | Verification Status |
|---|---|---|
| Python implementation | CPython | Configured baseline |
| Python major and minor version | 3.11 | Configured baseline |
| Python patch version | Not fixed | Exact executed version pending |
| Operating system | Linux | Configured baseline |
| Processor architecture | x86-64 | Supported distribution target |
| Execution environment | GitHub Actions | Configured baseline |
| Runner image | ubuntu-latest | Mutable runner selection |
| Package installer | pip | Exact executed version pending |
| Package distribution | Binary wheels | Required |
| Package index | https://pypi.org/simple | Explicitly configured |
| Distribution hosting domain | files.pythonhosted.org | Authorized source |
| Dependency environment | Fresh Python virtual environment | Administrator reported |
| Dependency compatibility | pip check | Administrator reported successful |

The configured execution environment shall not
be represented as a completely reproducible
runtime environment.

Exact Python patch versions, pip versions, and
GitHub Actions runner image information remain
subject to additional verification.

### 12A.5 Vulnerability Assessment

#### 12A.5.1 Assessment Identification

| Field | Value |
|---|---|
| Review Identifier | BEEP-PYDEP-REV-2026-001 |
| Assessment Date | 2026-12-16 |
| OSV Recorded Timestamp | 2026-12-16T15:14:02.9098851Z |
| Assessment Scope | Six locked Python dependencies |
| Dependency Baseline | BEEP-PYDEP-001 v1.0.0 |
| Package Ecosystem | PyPI |
| Primary Evidence | BEEP-PYDEP-EVD-2026-002 |
| Evidence Basis | DIRECTLY_VERIFIED |

The recorded OSV assessment results are based
on the supplied PowerShell execution transcript.

The original queries were executed by the
repository administrator.

Direct verification refers to examination of
the supplied transcript and does not represent
independent repetition of the vulnerability queries.

#### 12A.5.2 Assessment Source Results

| Assessment Source | Assessment Status | Result |
|---|---|---|
| Open Source Vulnerabilities | COMPLETED | Six successful queries; zero vulnerabilities returned |
| GitHub Advisory Database | PARTIALLY_COMPLETED | No applicable findings previously reported; supporting evidence incomplete |
| National Vulnerability Database | PARTIALLY_COMPLETED | Inconclusive applicability assessment |
| Python Package Index | PARTIALLY_COMPLETED | Distribution metadata verified; comprehensive security assessment incomplete |
| Official package security advisories | UNVERIFIED | Completion not established |
| Official maintainer announcements | UNVERIFIED | Completion not established |

UNVERIFIED identifies the evidence status
of an assessment whose completion has not
been established.

Additional assessment is required before
these sources may be classified as COMPLETED.

The incomplete assessment sources shall not
be represented as returning zero vulnerabilities.

#### 12A.5.3 OSV Query Method

The assessment used the following endpoint:

https://api.osv.dev/v1/query

Each dependency was queried using its exact
package name, exact package version, and
the PyPI ecosystem designation.

The assessment was conducted using HTTP POST
requests containing the applicable package
identification and version.

#### 12A.5.4 Package-Specific OSV Results

| Package | Version | Query Result | Vulnerabilities Returned |
|---|---|---|---:|
| jsonschema | 4.26.0 | Successful | 0 |
| attrs | 26.1.0 | Successful | 0 |
| jsonschema-specifications | 2025.9.1 | Successful | 0 |
| referencing | 0.37.0 | Successful | 0 |
| rpds-py | 2026.9.1 | Successful | 0 |
| typing-extensions | 4.16.0 | Successful | 0 |

#### 12A.5.5 Aggregate OSV Results

| Assessment Category | Result |
|---|---:|
| Required package queries | 6 |
| Successful package queries | 6 |
| Failed package queries | 0 |
| Vulnerability records returned | 0 |

OSV assessment result:

COMPLETED

The six exact package versions returned
zero known vulnerability records from OSV
at the recorded assessment time.

This result does not establish that the
dependencies are free from vulnerabilities,
malicious code, or future security advisories.

#### 12A.5.6 Vulnerability Assessment Limitations

The following limitations remain applicable:

- Raw OSV JSON responses have not been
  confirmed as durably archived.
- GitHub Advisory Database supporting
  evidence remains incomplete.
- National Vulnerability Database
  applicability remains inconclusive.
- Comprehensive official package advisory
  review has not been established.
- Comprehensive maintainer announcement
  review has not been established.
- Automated vulnerability monitoring
  has not been implemented.
- Independent technical review has not
  been performed.

No repository-wide declaration of zero
vulnerabilities is established by this review.

### 12A.6 Package Withdrawal and Maintenance Assessment

#### 12A.6.1 Assessment Identification

| Field | Value |
|---|---|
| Assessment Date | 2026-12-16 |
| Recorded Verification Timestamp | 2026-12-16T15:19:04.3588525Z |
| Metadata Source | Python Package Index |
| Authorized Distribution Host | files.pythonhosted.org |
| Primary Evidence | BEEP-PYDEP-EVD-2026-003 |
| Evidence Basis | DIRECTLY_VERIFIED |

Package availability and yanking status
were examined through the supplied package
distribution verification transcript.

#### 12A.6.2 Package Availability Results

| Package | Version | Authorized Distribution Available | Yanked |
|---|---|---|---|
| jsonschema | 4.26.0 | Yes | No |
| attrs | 26.1.0 | Yes | No |
| jsonschema-specifications | 2025.9.1 | Yes | No |
| referencing | 0.37.0 | Yes | No |
| rpds-py | 2026.9.1 | Yes | No |
| typing-extensions | 4.16.0 | Yes | No |

#### 12A.6.3 Aggregate Distribution Availability Results

| Assessment Category | Result |
|---|---:|
| Required distributions | 6 |
| Available distributions | 6 |
| Unavailable distributions | 0 |
| Yanked distributions | 0 |

Distribution availability and withdrawal
verification result:

COMPLETED

These results apply to the authorized
distributions at the recorded verification time.

#### 12A.6.4 Package Maintenance Assessment

| Assessment Activity | Evidence Status |
|---|---|
| Exact release availability | DIRECTLY_VERIFIED |
| Distribution yanking status | DIRECTLY_VERIFIED |
| Comprehensive package maintenance review | UNVERIFIED |
| Maintainer announcement review | UNVERIFIED |
| Ownership and provenance change review | UNVERIFIED |
| Comprehensive security update review | UNVERIFIED |

Overall package maintenance assessment:

PARTIALLY_COMPLETED

Distribution availability does not independently
establish active maintenance, package security,
maintainer trustworthiness, or long-term
distribution availability.

Outstanding maintenance assessments shall
remain subject to continuing review.

### 12A.7 Package Distribution Integrity Verification

#### 12A.7.1 Verification Identification

| Field | Value |
|---|---|
| Verification Date | 2026-12-16 |
| Recorded Verification Timestamp | 2026-12-16T15:19:04.3588525Z |
| Dependency Baseline | BEEP-PYDEP-001 |
| Baseline Version | 1.0.0 |
| Metadata Source | pypi.org |
| Distribution Source | files.pythonhosted.org |
| Distribution Type | Binary wheels |
| Hash Algorithm | SHA-256 |
| Verification Method | Independent local hash calculation |
| Primary Evidence | BEEP-PYDEP-EVD-2026-003 |
| Evidence Basis | DIRECTLY_VERIFIED |

The repository administrator retrieved the
applicable package release metadata, identified
the exact authorized wheel distributions,
downloaded the distributions, and calculated
their SHA-256 digests.

The recorded results are based on examination
of the supplied PowerShell transcript.

The distributions were not independently
downloaded again during this document review.

#### 12A.7.2 Verification Controls

The supplied verification transcript documents
the following controls:

- Exact package name verification.
- Exact package version verification.
- Exact distribution filename verification.
- Binary wheel distribution verification.
- Distribution yanking status verification.
- Published SHA-256 digest retrieval.
- HTTPS distribution source verification.
- Authorized distribution host verification.
- Download redirect rejection.
- Independent local SHA-256 calculation.
- Published and calculated digest comparison.
- Published and downloaded file size comparison.

#### 12A.7.3 Authorized Distribution Inventory

| Package | Authorized Wheel Filename |
|---|---|
| jsonschema | jsonschema-4.26.0-py3-none-any.whl |
| attrs | attrs-26.1.0-py3-none-any.whl |
| jsonschema-specifications | jsonschema_specifications-2025.9.1-py3-none-any.whl |
| referencing | referencing-0.37.0-py3-none-any.whl |
| rpds-py | rpds_py-2026.9.1-cp311-cp311-manylinux_2_17_x86_64.manylinux2014_x86_64.whl |
| typing-extensions | typing_extensions-4.16.0-py3-none-any.whl |

The authorized rpds-py distribution is
specific to the applicable CPython 3.11
Linux x86-64 execution environment.

The initial baseline does not authorize
arbitrary replacement wheel distributions.

#### 12A.7.4 Complete SHA-256 Verification Records

##### jsonschema 4.26.0

Published SHA-256:

d489f15263b8d200f8387e64b4c3a75f06629559fb73deb8fdfb525f2dab50ce

Independently calculated SHA-256:

d489f15263b8d200f8387e64b4c3a75f06629559fb73deb8fdfb525f2dab50ce

Result: MATCH

##### attrs 26.1.0

Published SHA-256:

c647aa4a12dfbad9333ca4e71fe62ddc36f4e63b2d260a37a8b83d2f043ac309

Independently calculated SHA-256:

c647aa4a12dfbad9333ca4e71fe62ddc36f4e63b2d260a37a8b83d2f043ac309

Result: MATCH

##### jsonschema-specifications 2025.9.1

Published SHA-256:

98802fee3a11ee76ecaca44429fda8a41bff98b00a0f2838151b113f210cc6fe

Independently calculated SHA-256:

98802fee3a11ee76ecaca44429fda8a41bff98b00a0f2838151b113f210cc6fe

Result: MATCH

##### referencing 0.37.0

Published SHA-256:

381329a9f99628c9069361716891d34ad94af76e461dcb0335825aecc7692231

Independently calculated SHA-256:

381329a9f99628c9069361716891d34ad94af76e461dcb0335825aecc7692231

Result: MATCH

##### rpds-py 2026.9.1

Published SHA-256:

136a1c3fe4402b7008bc81cb62ee538481795b61a7e83df88dff3b3f02b726ff

Independently calculated SHA-256:

136a1c3fe4402b7008bc81cb62ee538481795b61a7e83df88dff3b3f02b726ff

Result: MATCH

##### typing-extensions 4.16.0

Published SHA-256:

481caa481374e813c1b176ada14e97f1f67a4539ce9cfeb3f350d78d6370c2e8

Independently calculated SHA-256:

481caa481374e813c1b176ada14e97f1f67a4539ce9cfeb3f350d78d6370c2e8

Result: MATCH

#### 12A.7.5 Distribution Size Verification

| Package | Published Size (Bytes) | Downloaded Size (Bytes) | Result |
|---|---:|---:|---|
| jsonschema | 90630 | 90630 | MATCH |
| attrs | 67548 | 67548 | MATCH |
| jsonschema-specifications | 18437 | 18437 | MATCH |
| referencing | 26766 | 26766 | MATCH |
| rpds-py | 375426 | 375426 | MATCH |
| typing-extensions | 45571 | 45571 | MATCH |

#### 12A.7.6 Aggregate Integrity Verification

| Verification Category | Required | Successful |
|---|---:|---:|
| Exact distribution identification | 6 | 6 |
| Published SHA-256 retrieval | 6 | 6 |
| Independent SHA-256 calculation | 6 | 6 |
| SHA-256 digest comparison | 6 | 6 |
| Distribution size comparison | 6 | 6 |
| Non-yanked distribution verification | 6 | 6 |

Recorded verification failures: 0.

Package distribution integrity verification
result:

PASSED

All six authorized package distributions
satisfied the recorded integrity verification
requirements.

#### 12A.7.7 Authoritative Lock File Reconciliation

Authoritative dependency lock file:

vendor-submissions/requirements.lock.txt

The supplied lock file contents were reviewed
against the recorded package versions and
SHA-256 verification results.

All six package versions and corresponding
authorized SHA-256 digests matched the
established development baseline.

Evidence reference:

BEEP-PYDEP-EVD-2026-004

Evidence basis:

DIRECTLY_VERIFIED

#### 12A.7.8 Integrity Verification Limitations

Matching SHA-256 digests establish that the
downloaded distribution bytes match the
applicable published digest.

Matching digests do not independently establish:

- Absence of vulnerabilities.
- Absence of malicious code.
- Trustworthiness of package maintainers.
- Absence of upstream compromise.
- Independent publisher authentication.
- Complete execution environment security.

Durable archival of the original supporting
metadata and verification transcript remains
subject to evidence reconciliation.

### 12A.8 Dependency Installation and Regression Results

#### 12A.8.1 Locked Dependency Installation Controls

Applicable workflow:

.github/workflows/validate-vendor-submission.yml

Supporting evidence:

BEEP-PYDEP-EVD-2026-005

The supplied workflow source was reviewed
for the following installation controls.

| Installation Control | Source Review Result |
|---|---|
| Fresh Python virtual environment | Present |
| Explicit virtual environment interpreter | Present |
| Authoritative lock file installation | Present |
| Mandatory SHA-256 enforcement | Present |
| Binary-only installation | Present |
| Disabled installation cache | Present |
| Explicit PyPI index | Present |
| pip isolated mode | Present |
| pip configuration file restriction | Present |
| Installed dependency compatibility check | Present |
| Exact required dependency version verification | Present |

Evidence basis:

DIRECTLY_VERIFIED

Source review establishes that the listed
controls are present in the supplied workflow.

It does not independently establish that
all possible alternative distribution
sources are technically prohibited.

#### 12A.8.2 Installed Dependency Verification

| Package | Required Version | Administrator-Reported Result |
|---|---|---|
| jsonschema | 4.26.0 | PASS |
| attrs | 26.1.0 | PASS |
| jsonschema-specifications | 2025.9.1 | PASS |
| referencing | 0.37.0 | PASS |
| rpds-py | 2026.9.1 | PASS |
| typing-extensions | 4.16.0 | PASS |

Administrator-reported results:

- Locked dependency installation: PASS.
- Required dependency versions: 6/6.
- Dependency compatibility check: PASS.
- Development sample validation: PASS.

Evidence basis:

ADMINISTRATOR_REPORTED

Complete installed environment inventory
verification remains outstanding.

#### 12A.8.3 Controlled Dependency Security Demonstrations

Applicable demonstration source:

vendor-submissions/demonstrate_dependency_hash_enforcement.py

Supporting source evidence:

BEEP-PYDEP-EVD-2026-006

| Identifier | Demonstration | Expected Outcome | Administrator-Reported Result |
|---|---|---|---|
| PHD-001 | Correct SHA-256 hash | Accepted | PASS |
| PHD-002 | Incorrect SHA-256 hash | Rejected | PASS |
| PHD-003 | Missing SHA-256 hash | Rejected | PASS |
| PHD-004 | Unpinned package version | Rejected | PASS |
| PHD-005 | Modified package distribution | Rejected | PASS |
| PHD-006 | Authoritative lock file preservation | Unchanged | PASS |

Required demonstrations: 6.

Administrator-reported successful demonstrations: 6.

The supplied demonstration source was reviewed.

Execution results were confirmed by the
repository administrator.

The demonstrations use jsonschema as a
representative dependency and do not
constitute exhaustive negative testing
of every authorized package distribution.

#### 12A.8.4 Post-Locking Regression Results

| Validation Category | Required Count | Administrator-Reported Count |
|---|---:|---:|
| Reference unit test suites | 29 | 29 |
| Vendor unit test suites | 4 | 4 |
| Reference unit tests | 961 | 961 |
| Vendor unit tests | 126 | 126 |
| Technical review demonstrations | 6 | 6 |
| Audit history demonstrations | 9 | 9 |
| Production governance demonstrations | 9 | 9 |
| Dependency security demonstrations | 6 | 6 |

Aggregate regression results:

| Validation Category | Required | Administrator-Reported |
|---|---:|---:|
| Unit test suites | 33 | 33 |
| Unit tests | 1087 | 1087 |
| Controlled demonstrations | 30 | 30 |
| Combined tests and demonstrations | 1117 | 1117 |

Evidence references:

- BEEP-PYDEP-EVD-2026-007.
- BEEP-PYDEP-EVD-2026-008.

Evidence basis:

ADMINISTRATOR_REPORTED

Complete post-locking workflow execution
logs have not been independently reconciled
with this historical review entry.

#### 12A.8.5 Required Pull Request Status Checks

| Required Status Check | Observed Result |
|---|---|
| Validate Reference Home Integrity | Successful |
| Validate Vendor Submission | Successful |

Required status checks observed: 2/2.

Evidence reference:

BEEP-PYDEP-EVD-2026-009

Evidence basis:

DIRECTLY_VERIFIED

The supplied screenshot displayed both
required status checks as successful.

The screenshot also displayed no merge
conflicts and indicated merge eligibility.

The screenshot did not independently
establish the exact commit identifier
or workflow execution identifiers.

Merge eligibility does not constitute
operational authorization.

#### 12A.8.6 Workflow Execution Traceability

| Execution Record | Commit or Run Identifier | Evidence Status |
|---|---|---|
| Pre-locking regression | 3ae0fdb | Previously recorded |
| Post-locking vendor validation commit | Pending | Requires reconciliation |
| Post-locking vendor workflow run | Pending | Requires reconciliation |
| Post-locking reference validation commit | Pending | Requires reconciliation |
| Post-locking reference workflow run | Pending | Requires reconciliation |
| Post-locking HPXML parser workflow | Pending | Not established |
| Post-locking reference hash workflow | Pending | Not established |

Pre-locking workflow results shall not
be represented as post-locking workflow
execution evidence.

#### 12A.8.7 Regression Assessment Disposition

The available evidence supports the
administrator-reported successful execution
of the required unit tests and controlled
security demonstrations.

Final regression evidence reconciliation
remains outstanding.

The following items remain required:

- Exact post-locking commit identification.
- Applicable workflow execution identifiers.
- Complete workflow evidence preservation.
- Actual Python patch version identification.
- Actual pip version identification.
- Actual runner image identification.
- Applicable HPXML parser regression.
- Applicable reference hash regression.
- Documentation of unresolved findings.

The initial historical review remains
IN_PROGRESS.

No operational authorization is established
by the reported regression results.

### 12A.9 Identified Security Findings

Previously identified dependency security,
policy, procedure, and review log findings
shall be consolidated into the Security
Finding Register.

Overlapping findings shall be cross-referenced
to avoid duplicate corrective actions.

Implementation gaps shall remain distinguishable
from confirmed package vulnerabilities.

Status: Pending finding reconciliation.

### 12A.10 Corrective Actions

Corrective actions shall be recorded in the
Corrective Action Register.

Each action shall identify the applicable
finding, proposed remediation, responsible
party, target date, and required completion
evidence.

Status: Pending corrective action reconciliation.

### 12A.11 Supporting Evidence Register

| Evidence Identifier | Description | Verification Status |
|---|---|---|
| BEEP-PYDEP-EVD-2026-001 | Initial dependency inventory and dependency relationship assessment | Previously reviewed |
| BEEP-PYDEP-EVD-2026-002 | OSV vulnerability assessment PowerShell transcript | Previously reviewed |
| BEEP-PYDEP-EVD-2026-003 | Package distribution integrity verification PowerShell transcript | Previously reviewed |
| BEEP-PYDEP-EVD-2026-004 | Authoritative dependency lock file | Previously reviewed |
| BEEP-PYDEP-EVD-2026-005 | Locked dependency installation workflow | Previously reviewed |
| BEEP-PYDEP-EVD-2026-006 | Controlled dependency hash enforcement demonstration source | Previously reviewed |
| BEEP-PYDEP-EVD-2026-007 | Post-locking vendor validation results | Administrator reported |
| BEEP-PYDEP-EVD-2026-008 | Post-locking reference integrity results | Administrator reported |
| BEEP-PYDEP-EVD-2026-009 | Required pull request status check screenshot | Previously reviewed |
| BEEP-PYDEP-EVD-2026-010 | Dependency security governance documentation | Previously reviewed |

Evidence identifiers establish traceable
references for this historical review.

Assignment of an evidence identifier does not
establish that the original supporting record
has been preserved in durable organizational
storage.

Evidence storage locations, exact execution
identifiers, and verification classifications
shall be reconciled before review closure.

### 12A.12 Assessment Limitations

The initial historical review remains in progress.

Current assessment limitations include:

- Incomplete vulnerability source reconciliation.
- Pending confirmation of exact post-locking
  workflow execution identifiers.
- Pending confirmation of exact post-locking
  repository commit identifiers.
- Incomplete runtime version documentation.
- Pending durable evidence storage references.
- Outstanding security implementation findings.
- Automated vulnerability monitoring not implemented.
- Independent technical reviewer not assigned.
- Formal Board authorization not granted.

The existence of these limitations shall not
be concealed by successful development testing.

### 12A.13 Review Disposition

| Field | Value |
|---|---|
| Review Status | IN_PROGRESS |
| Proposed Review Disposition | DEVELOPMENT_ACCEPTABLE |
| Final Review Disposition | Pending |
| Independent Technical Review | Pending |
| Technical Reviewer | Not Assigned |
| Technical Review Recommendation | Pending |
| Board Authorization | Not Granted |
| Board Authorization Record | Pending |
| Operational Approval | Not Granted |
| Next Monthly Review Target | 2027-01-16 |
| Next Quarterly Review Target | 2027-03-16 |
| Next Annual Review Target | 2027-12-16 |

The proposed development disposition remains
subject to completion of evidence reconciliation
and documentation of outstanding findings.

No operational authorization is established
by this historical review entry.

---

## 13. Security Finding Register

This register shall track identified dependency
security and implementation findings.

| Finding Identifier | Discovery Date | Description | Priority | Status |
|---|---|---|---|---|
| Pending | Pending | Pending | Pending | Pending |

Each finding shall include or reference:

- Affected dependency or security control.
- Applicable advisory identifier, if any.
- Published severity, if applicable.
- Repository-specific impact.
- Applicability determination.
- Supporting evidence.
- Available remediation.
- Interim protective measures.
- Responsible party.
- Target assessment date.
- Current status.
- Resolution evidence, when applicable.

Implementation findings shall be distinguished
from confirmed package vulnerabilities.

A security control implementation gap shall
not automatically be classified as a confirmed
software vulnerability.

---

## 14. Corrective Action Register

| Action Identifier | Related Finding | Corrective Action | Responsible Party | Target Date | Status |
|---|---|---|---|---|---|
| Pending | Pending | Pending | Pending | Pending | Pending |

Corrective action records shall identify
the evidence necessary to demonstrate completion.

A corrective action shall not be marked complete
solely because a proposed solution has been
documented.

---

## 15. Dependency Baseline Change History

| Baseline Version | Date | Description | Status |
|---|---|---|---|
| 1.0.0 | 2026-12-16 | Initial six-package SHA-256 locked dependency baseline | DEVELOPMENT |

Future dependency baseline changes shall include
references to:

- Applicable dependency review.
- Previous baseline version.
- Proposed baseline version.
- Affected package versions.
- Distribution integrity verification.
- Compatibility assessment.
- Regression testing results.
- Repository commit.
- Pull request.
- Technical review.
- Applicable authorization.

Historical baseline versions shall remain traceable.

---

## 16. Security Incident Register

| Incident Identifier | Discovery Date | Description | Status | Disposition |
|---|---|---|---|---|
| None recorded | Not applicable | Not applicable | Not applicable | Not applicable |

The absence of recorded incidents shall not
be represented as proof that no security
incident has occurred.

Sensitive incident evidence shall be preserved
through appropriately controlled channels.

---

## 17. Security Exception Register

| Exception Identifier | Applicable Requirement | Authorization Record | Expiration Date | Status |
|---|---|---|---|---|
| None recorded | Not applicable | Not applicable | Not applicable | Not applicable |

Operational exceptions shall require applicable
Board authorization.

Exceptions shall remain limited in scope
and duration.

Expired exceptions shall not remain effective
without renewed authorization.

---

## 18. Technical Review and Authorization Register

| Review Identifier | Technical Reviewer | Recommendation | Board Authorization | Authorization Record |
|---|---|---|---|---|
| BEEP-PYDEP-REV-2026-001 | Not Assigned | Pending | Not Granted | Pending |

Independent technical review and formal
Board authorization shall remain distinguishable
from administrator acceptance and successful
automated validation.

---

## 19. Historical Record Corrections

| Correction Identifier | Original Record | Correction Date | Reason | Evidence Reference |
|---|---|---|---|---|
| None recorded | Not applicable | Not applicable | Not applicable | Not applicable |

Corrections shall preserve the traceability
of the original historical record.

Material corrections shall receive applicable
technical review and governance authorization.

---

## 20. Evidence Retention and Confidentiality

Supporting review evidence shall be maintained
in durable, appropriately controlled storage.

Temporary GitHub Actions logs and expiring
workflow artifacts shall not serve as the
sole permanent record of material governance
decisions.

Evidence references shall identify the applicable
review, repository commit, workflow execution,
and storage location where available.

The public repository shall not contain:

- Credentials.
- Access tokens.
- Confidential personal information.
- Confidential vendor information.
- Restricted incident investigation details.
- Other information requiring controlled disclosure.

Where evidence cannot be publicly disclosed,
the review log shall contain an appropriate
non-sensitive reference to the controlled record.

Specific evidence retention periods and
storage responsibilities remain subject to
applicable B.E.E.P. governance requirements.

---

## 21. Development and Operational Limitations

This document is established in DEVELOPMENT status.

The following activities do not independently
constitute operational authorization:

- Creation of this review log.
- Completion of a dependency inventory.
- Successful vulnerability queries.
- Successful package integrity verification.
- Successful dependency installation.
- Successful regression testing.
- Successful security demonstrations.
- Successful GitHub Actions workflows.
- Administrator acceptance.
- Pull request merge eligibility.

Independent technical review and formal
B.E.E.P. Board authorization remain required
before operational authorization.

---

## 22. Document Revision History

| Version | Date | Description | Status |
|---|---|---|---|
| 1.0.0 | 2026-12-16 | Initial Python dependency review log structure | DEVELOPMENT |

Routine historical review entries shall be
identified by their unique review identifiers.

Material changes to the governing log structure
shall be recorded through controlled document
revision.

---

Building Energy Efficiency Professionals (B.E.E.P.)

"The Professionals Behind the Performance"

End of Document
