# B.E.E.P. Python Dependency Review Procedure

## Document Control

| Field | Value |
|---|---|
| Organization | Building Energy Efficiency Professionals (B.E.E.P.) |
| Repository | B.E.E.P. Software Consistency Repository |
| Procedure Identifier | BEEP-PYDEP-PROC-001 |
| Procedure Version | 1.0.0 |
| Established Date | 2026-12-16 |
| Status | DEVELOPMENT |
| Governing Policy | BEEP-PYDEP-POL-001 |
| Initial Dependency Baseline | BEEP-PYDEP-001 |
| Approval Authority | B.E.E.P. Board of Directors |
| Operational Approval | Not Granted |
| Effective Date | Pending |
| Review Frequency | Annual |

---

## 1. Purpose

This procedure establishes the administrative and technical
processes necessary to implement the B.E.E.P. Python
Dependency Security Policy.

The procedure supports:

- Routine dependency security assessments.
- Dependency inventory verification.
- Vulnerability monitoring.
- Package distribution integrity verification.
- Runtime compatibility assessments.
- Controlled dependency updates.
- Regression testing.
- Security incident response.
- Technical review.
- Governance authorization.
- Historical evidence preservation.

This procedure shall remain consistent with
BEEP-PYDEP-POL-001.

Where a conflict exists, the applicable authorized
governing policy shall take precedence.

---

## 2. Applicable Repository Files

The following files support this procedure:

| File | Purpose |
|---|---|
| vendor-submissions/requirements.lock.txt | Authoritative dependency lock file |
| vendor-submissions/demonstrate_dependency_hash_enforcement.py | Controlled dependency security demonstrations |
| .github/workflows/validate-vendor-submission.yml | Automated dependency installation and validation |
| .github/workflows/validate-reference-integrity.yml | Reference integrity regression testing |
| .github/workflows/test-hpxml-parser.yml | HPXML and comparison regression testing |
| .github/workflows/generate-reference-hashes.yml | Reference file hash generation |
| docs/python-dependency-security-policy.md | Governing dependency security policy |
| docs/python-dependency-review-procedure.md | Dependency review procedure |
| docs/python-dependency-review-log.md | Historical dependency review records |

Applicable file paths shall be reviewed whenever the
repository architecture changes.

---

## 3. Review Responsibilities

### 3.1 Repository Administrator

The repository administrator shall:

- Initiate scheduled dependency reviews.
- Identify the applicable dependency baseline.
- Collect and preserve review evidence.
- Document findings and limitations.
- Coordinate corrective actions.
- Maintain dependency review records.
- Escalate significant security findings.
- Prevent unauthorized operational deployment.

### 3.2 Technical Reviewer

The designated technical reviewer shall:

- Independently evaluate proposed dependency changes.
- Review vulnerability applicability.
- Review package integrity evidence.
- Review compatibility and regression results.
- Identify unresolved technical concerns.
- Document a recommendation.

Independent technical review shall be required before
operational authorization.

### 3.3 Board of Directors

The B.E.E.P. Board of Directors shall retain final
operational authorization authority.

Successful automated testing shall not substitute
for formal Board authorization.

---

## 4. Review Schedule

| Review Type | Minimum Frequency |
|---|---|
| Dependency vulnerability review | Monthly |
| Package withdrawal review | Monthly |
| Package maintenance review | Monthly |
| Python runtime review | Quarterly |
| Package installer review | Quarterly |
| GitHub Actions runner review | Quarterly |
| Policy and procedure review | Annually |
| Security incident review | Event-driven |
| Dependency change review | Before authorization |

Initial development review date:

2026-12-16

Initial scheduled review targets:

| Review | Target Date |
|---|---|
| Next monthly dependency review | 2027-01-16 |
| Next quarterly runtime review | 2027-03-16 |
| Next annual policy review | 2027-12-16 |

Earlier reviews may be conducted when necessary.

Scheduled review dates shall be updated in the
dependency review log.

---

## 5. Review Initiation

Before beginning a dependency review, record:

1. Review identifier.
2. Review type.
3. Review date and time.
4. Reviewer name.
5. Reviewer role.
6. Repository branch.
7. Repository commit identifier.
8. Applicable dependency baseline identifier.
9. Applicable dependency baseline version.
10. Applicable policy version.
11. Applicable procedure version.
12. Review scope.

Review identifiers should follow the format:

BEEP-PYDEP-REV-YYYY-NNN

Example:

BEEP-PYDEP-REV-2026-001

Review identifiers shall not be reused.

---

## 6. Dependency Inventory Verification

### 6.1 Locate the Authoritative Lock File

Navigate to:

vendor-submissions/requirements.lock.txt

Confirm that the selected repository branch and commit
correspond to the dependency baseline under review.

### 6.2 Verify Dependency Inventory

For every dependency, record:

- Package name.
- Exact package version.
- Direct or transitive classification.
- Applicable distribution filename.
- Authorized SHA-256 digest.
- Supported Python runtime.
- Supported execution platform.

### 6.3 Initial Dependency Inventory

| Package | Version | Classification |
|---|---|---|
| jsonschema | 4.26.0 | Direct |
| attrs | 26.1.0 | Transitive |
| jsonschema-specifications | 2025.9.1 | Transitive |
| referencing | 0.37.0 | Transitive |
| rpds-py | 2026.9.1 | Transitive |
| typing-extensions | 4.16.0 | Transitive |

This table documents the initial development baseline.

The applicable authoritative lock file shall govern
subsequent reviews.

### 6.4 Inventory Acceptance Criteria

Confirm that:

- All required dependencies are identified.
- All dependency versions are explicitly pinned.
- Direct and transitive dependencies are included.
- Required SHA-256 hashes are present.
- No unauthorized dependency changes are identified.
- The applicable baseline is traceable.

Unexplained inventory discrepancies shall be documented
and investigated before acceptance.

---

## 7. Monthly Vulnerability Assessment

### 7.1 Required Assessment Sources

Review applicable information from:

- Open Source Vulnerabilities.
- GitHub Advisory Database.
- National Vulnerability Database.
- Python Package Index.
- Official package security advisories.
- Official package maintainer announcements.
- Other credible security sources.

Initial source locations:

https://osv.dev/

https://github.com/advisories

https://nvd.nist.gov/

https://pypi.org/

### 7.2 OSV Assessment

Query the exact package name and version using the
PyPI ecosystem designation.

The OSV query endpoint is:

https://api.osv.dev/v1/query

For each dependency, submit the applicable package
name and exact version.

Example request body:

```json
{
  "package": {
    "name": "jsonschema",
    "ecosystem": "PyPI"
  },
  "version": "4.26.0"
}
```

Record:

- Package name and version.
- Query date and time.
- Query success or failure.
- Returned vulnerability identifiers.
- Returned severity information, where available.
- Assessment limitations.

A successful response containing no vulnerability
records may be documented as zero known vulnerabilities
returned by OSV for that package and version.

A failed or incomplete query shall not be recorded
as zero vulnerabilities.

### 7.3 GitHub Advisory Database Assessment

Search the GitHub Advisory Database using:

- Package name.
- pip ecosystem.
- Applicable package version.
- Relevant advisory identifiers.

Review affected version ranges and determine whether
the locked package version is affected.

Record the search date, results, applicability
determination, and supporting evidence.

### 7.4 National Vulnerability Database Assessment

Search the National Vulnerability Database using:

- Package name.
- Relevant project or product identifiers.
- Known CVE identifiers.
- Related advisory references.

Evaluate whether identified records apply to the
exact dependency version.

Where package identification or affected version
information is insufficient, document the assessment
as inconclusive.

### 7.5 Advisory Applicability

For every potentially relevant advisory, determine:

1. Whether the package is included in the baseline.
2. Whether the locked version is affected.
3. Whether the vulnerable functionality is used.
4. Whether repository execution conditions create exposure.
5. Whether existing controls reduce the exposure.
6. Whether remediation is available.
7. Whether additional technical review is necessary.

Do not classify an advisory as not applicable solely
because no exploitation has been observed.

### 7.6 Assessment Classification

Each source assessment shall be classified as:

| Classification | Meaning |
|---|---|
| COMPLETED | Applicable assessment completed |
| PARTIALLY_COMPLETED | Assessment activity established but coverage remains incomplete or materially limited |
| UNAVAILABLE | Source could not be accessed or evaluated |
| NOT_PERFORMED | Assessment is known not to have been conducted |
| EXECUTION_UNVERIFIED | Available evidence does not establish whether the assessment was conducted |
| NOT_APPLICABLE | Source not applicable to the documented review scope |

Assessment source classifications shall
conform to the Python Dependency Review Log,
BEEP-PYDEP-LOG-001.

Assessment source classifications describe
the completion status of an assessment.

They shall remain distinguishable from
vulnerability applicability classifications
and evidence verification classifications.

PARTIALLY_COMPLETED shall be assigned only
where assessment activity has been established
but applicable coverage remains incomplete
or materially limited.

Identification of an assessment source for
future review shall not establish that an
assessment has been partially completed.

NOT_PERFORMED shall be assigned only where
the assessment is known not to have been
conducted.

EXECUTION_UNVERIFIED shall be assigned where
available evidence does not sufficiently
establish whether the applicable assessment
was conducted.

EXECUTION_UNVERIFIED shall not be interpreted
as confirmation that an assessment was not
performed.

For each applicable assessment source,
the reviewer shall document:

- Assessment source.
- Assessment scope.
- Assessment completion classification.
- Evidence verification classification.
- Assessment date, when established.
- Applicable dependency versions.
- Supporting evidence references.
- Assessment results, when established.
- Assessment limitations.
- Required follow-up activities.

Unavailable, incomplete, unperformed, or
unverified source assessments shall not be
represented as returning zero known
vulnerabilities.

Additional assessment and supporting
evidence shall be required before an
incomplete or unverified source assessment
may be classified as COMPLETED.

Assessment classification changes shall
remain historically traceable through
the applicable dependency review records.

Completion of an individual source
assessment does not establish that all
required vulnerability assessments have
been completed.

Completion of vulnerability assessments
does not establish independent technical
approval or operational authorization.

Each identified vulnerability shall be classified as:

- CONFIRMED_APPLICABLE.
- POTENTIALLY_APPLICABLE.
- NOT_APPLICABLE.
- UNRESOLVED.

Document the justification for each classification.

---

## 8. Package Withdrawal and Maintenance Review

For each locked dependency:

1. Locate the exact package version on PyPI.
2. Identify the authorized distribution.
3. Verify that the distribution remains available.
4. Verify the distribution yanking status.
5. Review relevant package release information.
6. Review significant maintenance announcements.
7. Review material ownership or provenance changes
   where information is available.
8. Identify applicable security updates.
9. Record any unresolved concerns.

The availability of a newer package version shall
not automatically require a dependency update.

A yanked or unavailable authorized distribution
shall trigger additional technical review.

---

## 9. Package Distribution Integrity Verification

### 9.1 Required Verification

Package distribution integrity verification shall
be performed when:

- Establishing a dependency baseline.
- Proposing a dependency version change.
- Adding a supported distribution.
- Investigating an integrity discrepancy.
- Revalidating package integrity when warranted.

### 9.2 Distribution Metadata

Retrieve package release metadata from:

https://pypi.org/pypi/PACKAGE/VERSION/json

Example:

https://pypi.org/pypi/jsonschema/4.26.0/json

Identify the exact authorized distribution.

Confirm:

- Package name.
- Package version.
- Distribution filename.
- Distribution type.
- Python compatibility.
- Platform compatibility.
- Published SHA-256 digest.
- Distribution size.
- Yanking status.
- Download URL.

### 9.3 Authorized Distribution Source

The initial authorized package hosting domain is:

files.pythonhosted.org

Verify that the selected download URL uses HTTPS
and originates from the authorized hosting domain.

Unexpected download redirects or alternative
distribution sources shall be investigated.

### 9.4 Independent SHA-256 Verification

Download the exact authorized distribution into a
temporary verification directory.

Do not install or execute the downloaded distribution
during the independent hash verification process.

On Windows PowerShell, the SHA-256 digest may be
calculated using:

```powershell
Get-FileHash -Algorithm SHA256 -LiteralPath $DownloadedFile
```

On Linux, the digest may be calculated using:

```bash
sha256sum "$DOWNLOADED_FILE"
```

The file variables shall identify the exact downloaded
distribution being evaluated.

Compare the independently calculated SHA-256 digest
with the published distribution digest.

Also compare the downloaded file size with the
published distribution size.

### 9.5 Acceptance Criteria

A distribution shall satisfy all applicable conditions:

- Exact package version identified.
- Exact distribution filename identified.
- Authorized distribution source verified.
- Supported binary distribution identified.
- Distribution not yanked.
- Published SHA-256 digest obtained.
- Independent SHA-256 digest calculated.
- Published and calculated digests match.
- Published and downloaded file sizes match.

Any failed or incomplete verification shall be
documented and investigated.

A matching digest does not establish that a package
is free from vulnerabilities or malicious code.

### 9.6 Evidence Preservation

Preserve the verification results, including:

- Verification date and time.
- Package name and version.
- Distribution filename.
- Download source.
- Published SHA-256 digest.
- Independently calculated SHA-256 digest.
- Published and downloaded file sizes.
- Yanking status.
- Verification result.

Temporary package files may be removed after required
verification evidence has been preserved.

---

## 10. Quarterly Runtime Compatibility Review

Record the applicable execution environment, including:

- Python implementation.
- Python major, minor, and patch version.
- pip version.
- Operating system.
- Processor architecture.
- GitHub Actions runner image information.
- Applicable GitHub Actions versions.
- Applicable dependency baseline.

The initial supported dependency environment is:

- CPython 3.11.
- Linux x86-64.
- GitHub Actions.
- Authorized binary wheel distributions.

Review:

1. Python security announcements.
2. Python support lifecycle information.
3. Available Python security updates.
4. pip security and compatibility information.
5. GitHub Actions runner image changes.
6. Compiled dependency compatibility.
7. Binary wheel availability.
8. Effects on validation reproducibility.
9. Required changes to the supported environment.

The following commands may be used to identify
the Python and pip versions:

```bash
python --version
python -m pip --version
```

Use the interpreter applicable to the environment
under review.

Record the actual runtime information rather than
assuming the configured Python version identifies
the complete execution environment.

Runtime changes affecting dependency compatibility
shall undergo applicable verification and regression
testing.

---

## 11. Security Finding Classification

Assign a unique identifier to each security finding.

Recommended identifier format:

BEEP-PYDEP-FIND-YYYY-NNN

Record:

- Finding identifier.
- Discovery date and time.
- Affected dependency or environment.
- Applicable advisory identifier.
- Published severity.
- Repository-specific severity.
- Applicability determination.
- Potential impact.
- Available remediation.
- Interim protective measures.
- Assigned responsibility.
- Target assessment date.
- Current finding status.

Finding status shall be recorded as:

- OPEN.
- UNDER_REVIEW.
- REMEDIATION_PROPOSED.
- REMEDIATION_IN_PROGRESS.
- RESOLVED.
- NOT_APPLICABLE.
- EXCEPTION_AUTHORIZED.

A resolved finding shall include supporting
resolution evidence.

---

## 12. Security Response Targets

| Severity | Initial Assessment Target |
|---|---|
| Critical | Within 24 hours of discovery |
| High | Within 72 hours of discovery |
| Medium | Within 14 calendar days of discovery |
| Low | Within 30 calendar days of discovery |

These targets apply to initial assessment and
escalation rather than guaranteed remediation.

Suspected compromise or confirmed integrity failure
shall require immediate protective action.

Unresolved critical or high-severity findings shall
prevent new operational authorization unless a
documented, time-limited Board exception applies.

---

## 13. Controlled Dependency Update Procedure

### 13.1 Establish the Proposed Change

Document:

- Existing dependency baseline.
- Proposed dependency baseline version.
- Affected packages.
- Existing package versions.
- Proposed package versions.
- Technical justification.
- Security justification.
- Compatibility considerations.
- Expected repository impact.

### 13.2 Establish a Development Branch

Dependency updates shall be proposed through a
controlled development branch and pull request.

Do not directly modify an authorized operational
baseline outside the established change process.

### 13.3 Review Proposed Dependencies

Evaluate:

- Functional necessity.
- Known vulnerabilities.
- Runtime compatibility.
- Direct and transitive dependency requirements.
- Package maintenance.
- Licensing compatibility.
- Package provenance.
- Authorized distribution availability.

### 13.4 Verify Package Distributions

Complete the package distribution integrity
verification requirements in Section 9.

Preserve the applicable verification evidence.

### 13.5 Update the Dependency Lock File

Update the applicable exact package versions and
authorized SHA-256 hashes in:

vendor-submissions/requirements.lock.txt

Include all applicable direct and transitive
dependencies.

Update the dependency baseline version and
associated documentation as appropriate.

### 13.6 Update Related Security Controls

Review and update, where applicable:

- Installed dependency version verification.
- Dependency inventory verification.
- Controlled dependency security demonstrations.
- Supported runtime requirements.
- Workflow installation controls.
- Dependency documentation.
- Historical baseline records.

### 13.7 Conduct Regression Testing

Execute all applicable required repository
regression tests.

Do not reduce required test counts to obtain
successful validation.

### 13.8 Obtain Technical Review

Provide the independent technical reviewer with:

- Proposed changes.
- Technical justification.
- Vulnerability assessment.
- Package integrity verification.
- Compatibility assessment.
- Regression results.
- Outstanding findings.
- Proposed baseline version.

### 13.9 Obtain Applicable Authorization

Operational dependency baseline changes shall
require applicable governance authorization.

Automated dependency update tools shall not
independently authorize or merge changes.

---

## 14. Dependency Installation Verification

The applicable validation workflow shall verify:

1. Creation of a fresh isolated Python environment.
2. Explicit selection of the intended interpreter.
3. Installation from the authoritative lock file.
4. Mandatory SHA-256 hash enforcement.
5. Binary-only package installation.
6. Disabled package installation cache.
7. Authorized package index selection.
8. Isolation from uncontrolled pip configuration.
9. Installed dependency compatibility.
10. Installed dependency versions.
11. Failure enforcement for unsuccessful installation.

The initial dependency installation controls include:

```text
--require-hashes
--only-binary=:all:
--no-cache-dir
--index-url https://pypi.org/simple
```

Additional applicable controls include pip isolated
mode and disabling uncontrolled configuration files.

The applicable workflow source shall be reviewed
to confirm that required controls remain implemented.

---

## 15. Controlled Dependency Security Demonstrations

Execute the applicable controlled dependency
security demonstration script:

vendor-submissions/demonstrate_dependency_hash_enforcement.py

The initial required demonstrations are:

| Identifier | Scenario | Expected Outcome |
|---|---|---|
| PHD-001 | Correct SHA-256 hash | Accepted |
| PHD-002 | Incorrect SHA-256 hash | Rejected |
| PHD-003 | Missing SHA-256 hash | Rejected |
| PHD-004 | Unpinned package version | Rejected |
| PHD-005 | Modified package distribution | Rejected |
| PHD-006 | Authoritative lock file preservation | Unchanged |

Verify that each controlled rejection occurred
for the intended security reason.

Network failures, missing test files, unrelated
installation errors, or unexpected exceptions shall
not be accepted as successful rejection tests.

The authoritative lock file shall remain unchanged
during controlled security demonstrations.

The initial demonstrations use jsonschema as a
representative dependency.

---

## 16. Required Regression Testing

### 16.1 Initial Development Regression Baseline

| Validation Category | Required Count |
|---|---:|
| Reference unit test suites | 29 |
| Vendor unit test suites | 4 |
| Reference unit tests | 961 |
| Vendor unit tests | 126 |
| Technical review demonstrations | 6 |
| Audit history demonstrations | 9 |
| Production governance demonstrations | 9 |
| Dependency security demonstrations | 6 |

Initial required totals:

- Unit test suites: 33.
- Unit tests: 1,087.
- Controlled demonstrations: 30.
- Combined tests and demonstrations: 1,117.

The current applicable required test inventory
shall govern subsequent regression acceptance.

### 16.2 Vendor Submission Validation

Verify:

- Locked dependency installation.
- Installed dependency compatibility.
- Installed dependency versions.
- Dependency security demonstrations.
- Development sample submission validation.
- Required vendor unit tests.
- Production governance demonstrations.

### 16.3 Reference Integrity Validation

Verify:

- Required reference integrity controls.
- Lifecycle and versioning controls.
- Approval and audit controls.
- Technical review controls.
- Historical preservation controls.
- Required reference unit tests.
- Technical review demonstrations.
- Audit history demonstrations.

### 16.4 HPXML and Comparison Validation

Execute the applicable HPXML parser and comparison
workflow.

Verify successful execution of the applicable
parser, comparison, component matching, and
report generation checks.

Generated comparison reports shall not be
represented as operational approval.

### 16.5 Reference Hash Generation

Execute the applicable reference hash generation
workflow where authorized and appropriate.

Review the generated development artifact.

Do not replace authoritative reference file hashes
without the applicable controlled change process.

### 16.6 Regression Acceptance

Confirm:

- Required workflow executions completed.
- Required test suites completed.
- Required unit test counts satisfied.
- Required controlled demonstrations completed.
- No unauthorized test exclusions.
- Required pull request status checks passed.
- Results correspond to the proposed commit.
- Applicable generated artifacts reviewed.
- Outstanding findings documented.

Record the actual verified results.

Do not record a successful regression based solely
on an expected test count or an unverified workflow.

---

## 17. Review Evidence Requirements

Preserve applicable evidence, including:

- Review identifier.
- Review date and time.
- Reviewer identity and role.
- Repository branch.
- Repository commit identifier.
- Pull request identifier.
- Dependency baseline identifier and version.
- Dependency inventory.
- Vulnerability query results.
- Advisory applicability assessments.
- Package release metadata.
- Package distribution verification results.
- Runtime and installer versions.
- Workflow execution identifiers.
- Regression test results.
- Identified security findings.
- Corrective actions.
- Technical review recommendations.
- Governance authorization records.

Temporary GitHub Actions logs and expiring
workflow artifacts shall not serve as the sole
permanent evidence of material governance decisions.

Evidence containing sensitive information shall
be maintained in appropriately controlled storage.

Credentials, access tokens, personal information,
and confidential security details shall not be
committed to the public repository.

---

## 18. Dependency Review Log

Record completed reviews in:

docs/python-dependency-review-log.md

Each review entry shall identify:

- Review identifier.
- Review type.
- Review date.
- Reviewer.
- Applicable baseline.
- Applicable repository commit.
- Assessment scope.
- Assessment sources.
- Source availability.
- Dependency inventory results.
- Vulnerability assessment results.
- Package withdrawal assessment.
- Compatibility assessment.
- Identified findings.
- Supporting evidence references.
- Recommended actions.
- Review disposition.
- Next scheduled review.

Historical review entries shall remain traceable.

Corrections to historical entries shall identify
the original entry, correction date, reason, and
corrected information.

Historical findings shall not be silently removed.

---

## 19. Review Disposition

Each completed review shall receive an applicable
disposition.

| Disposition | Meaning |
|---|---|
| DEVELOPMENT_ACCEPTABLE | Acceptable for continued development |
| REMEDIATION_REQUIRED | Corrective action is required |
| ADDITIONAL_REVIEW_REQUIRED | Available evidence is insufficient |
| TECHNICAL_REVIEW_PENDING | Independent technical review is outstanding |
| AUTHORIZATION_PENDING | Applicable governance authorization is outstanding |
| OPERATIONALLY_AUTHORIZED | Formal operational authorization is documented |
| SUSPENDED | Affected operational activities are suspended |

The disposition shall be supported by the review
evidence and identified findings.

Only applicable formal Board authorization may
establish an OPERATIONALLY_AUTHORIZED disposition.

A development review shall not be represented
as operational authorization.

---

## 20. Security Incident Response Procedure

Upon discovery of a suspected dependency security
incident:

1. Record the discovery date and time.
2. Identify the affected dependency or environment.
3. Restrict affected activities as appropriate.
4. Preserve relevant evidence.
5. Identify potentially affected baseline versions.
6. Identify potentially affected validation results.
7. Assess severity and repository-specific exposure.
8. Notify the appropriate governance authority.
9. Establish a documented remediation plan.
10. Verify corrective package distributions.
11. Execute applicable regression testing.
12. Obtain required technical review.
13. Obtain applicable restoration authorization.
14. Record incident disposition and follow-up actions.

Do not delete or rewrite historical evidence to
conceal an incident.

Sensitive incident details shall be disclosed
through appropriate controlled channels.

---

## 21. Security Exception Procedure

A proposed security exception shall include:

- Unique exception identifier.
- Applicable policy requirement.
- Technical justification.
- Affected dependency baseline.
- Identified security risks.
- Compensating controls.
- Responsible party.
- Proposed effective date.
- Proposed expiration date.
- Required follow-up actions.
- Applicable authorization record.

Operational exceptions shall require Board
authorization.

Expired exceptions shall not remain effective
without renewed authorization.

An exception shall not be used to silently bypass
required repository security controls.

---

## 22. Review Completion Checklist

The following checklist shall be completed as
applicable to the review scope.

- [ ] Review identifier assigned.
- [ ] Reviewer identity recorded.
- [ ] Review date recorded.
- [ ] Repository branch and commit recorded.
- [ ] Dependency baseline identified.
- [ ] Dependency inventory verified.
- [ ] Exact dependency versions confirmed.
- [ ] Applicable vulnerability sources reviewed.
- [ ] Source availability documented.
- [ ] Advisory applicability evaluated.
- [ ] Package withdrawal status reviewed.
- [ ] Package maintenance information reviewed.
- [ ] Distribution integrity verified when required.
- [ ] Runtime compatibility reviewed when required.
- [ ] Security findings documented.
- [ ] Corrective actions identified.
- [ ] Required regression testing completed.
- [ ] Supporting evidence preserved.
- [ ] Technical review completed when required.
- [ ] Governance authorization documented when required.
- [ ] Review disposition recorded.
- [ ] Review log updated.
- [ ] Next scheduled review established.

Items not applicable to the review scope shall be
identified as not applicable with justification.

Incomplete items shall not be represented as
successfully completed.

---

## 23. Development Limitations

The initial dependency security implementation
remains in DEVELOPMENT status.

Outstanding implementation and operational
readiness considerations include:

- Automated vulnerability monitoring.
- Independent technical reviewer appointment.
- Formal Board authorization.
- Durable security evidence storage.
- Stronger package download domain enforcement.
- Complete installed dependency inventory enforcement.
- Python patch version reproducibility.
- pip version reproducibility.
- GitHub Actions runner reproducibility.
- Security incident responsibility assignments.
- Continuing review scheduling and record maintenance.

These considerations shall remain tracked until
resolved or appropriately addressed through the
applicable governance process.

The existence of this procedure does not establish
that every procedural requirement has been implemented.

---

## 24. Procedure Maintenance

Review this procedure:

- At least annually.
- Following material policy amendments.
- Following material repository architecture changes.
- Following significant dependency security incidents.
- Following material changes in dependency management.
- When implementation experience identifies deficiencies.

Proposed revisions shall be documented through
controlled repository changes.

Historical procedure versions shall remain traceable.

---

## 25. Approval Record

| Approval Field | Value |
|---|---|
| Procedure Status | DEVELOPMENT |
| Technical Review | Pending |
| Technical Reviewer | Not Assigned |
| Technical Review Date | Pending |
| Board Authorization | Not Granted |
| Board Authorization Record | Pending |
| Approval Date | Pending |
| Effective Date | Pending |

No operational authorization is implied by the
creation or publication of this procedure.

---

## 26. Document Revision History

| Version | Date | Description | Status |
|---|---|---|---|
| 1.0.0 | 2026-12-16 | Initial Python dependency review procedure | DEVELOPMENT |

---

Building Energy Efficiency Professionals (B.E.E.P.)

"The Professionals Behind the Performance"

End of Document
