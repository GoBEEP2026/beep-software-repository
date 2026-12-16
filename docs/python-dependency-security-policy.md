# B.E.E.P. Python Dependency Security Policy

## Document Control

| Field | Value |
|---|---|
| Organization | Building Energy Efficiency Professionals (B.E.E.P.) |
| Repository | B.E.E.P. Software Consistency Repository |
| Policy Identifier | BEEP-PYDEP-POL-001 |
| Policy Version | 1.0.0 |
| Established Date | 2026-12-16 |
| Status | DEVELOPMENT |
| Applicable Dependency Baseline | BEEP-PYDEP-001 |
| Approval Authority | B.E.E.P. Board of Directors |
| Operational Approval | Not Granted |
| Approval Date | Pending |
| Effective Date | Pending |
| Policy Review Frequency | Annual |

---

## 1. Purpose

The purpose of this policy is to establish consistent,
documented, and enforceable requirements for the selection,
verification, installation, monitoring, maintenance, and
authorization of Python software dependencies used within
the B.E.E.P. Software Consistency Repository.

This policy supports the following organizational objectives:

- Software supply chain security.
- Reproducible validation environments.
- Dependency integrity verification.
- Consistency of software evaluation results.
- Transparent technical governance.
- Preservation of historical validation evidence.
- Prevention of unauthorized dependency changes.
- Independence from individual software vendors.
- Long-term repository maintainability.
- Confidence in B.E.E.P. software consistency evaluations.

Dependency security is a continuing responsibility and is
not satisfied solely through the initial establishment of
a dependency baseline.

---

## 2. Scope

This policy applies to all third-party Python dependencies
used by the repository, including dependencies supporting:

- Vendor submission validation.
- Reference home integrity validation.
- Reference home lifecycle governance.
- Technical review validation.
- Approval and audit record validation.
- HPXML parsing.
- Software comparison.
- Report generation.
- Automated testing.
- GitHub Actions workflows.
- Future repository validation and evaluation tools.

Both direct and transitive dependencies are subject to
this policy.

Python runtime security and compatibility are also subject
to periodic review.

GitHub Actions dependencies and operating system components
are subject to applicable repository security controls but
are not governed exclusively by this policy.

---

## 3. Governing Principles

The repository shall apply the following principles:

1. Dependencies shall be explicitly identified.
2. Dependency versions shall be reproducible.
3. Package distributions shall be integrity verified.
4. Unauthorized dependency changes shall be rejected.
5. Dependency changes shall be documented.
6. Security assessments shall be evidence based.
7. Dependency updates shall undergo regression testing.
8. Historical dependency baselines shall be preserved.
9. Operational authorization shall remain independent
   of automated validation success.
10. Security exceptions shall be documented and controlled.

No dependency shall be considered inherently trustworthy
solely because it is widely used, publicly available,
open source, or obtained from an official package index.

---

## 4. Roles and Responsibilities

### 4.1 B.E.E.P. Board of Directors

The Board of Directors shall serve as the final governance
and operational approval authority.

Board responsibilities include:

- Authorizing this policy for operational use.
- Approving material policy revisions.
- Authorizing operational dependency baselines.
- Reviewing significant security exceptions.
- Establishing delegated technical responsibilities.
- Reviewing material unresolved security risks.
- Authorizing operational restrictions or suspensions
  when necessary.

Automated repository validation shall not substitute
for Board authorization.

### 4.2 Repository Administrator

The repository administrator shall be responsible for:

- Maintaining dependency documentation.
- Maintaining the authoritative dependency lock file.
- Conducting or coordinating routine security reviews.
- Recording vulnerability assessment results.
- Coordinating proposed dependency updates.
- Maintaining automated dependency security controls.
- Preserving supporting review evidence.
- Escalating significant security findings.
- Preventing unauthorized operational deployment.

### 4.3 Technical Reviewer

A designated technical reviewer shall be responsible for:

- Evaluating proposed dependency changes.
- Reviewing compatibility and security evidence.
- Reviewing package distribution verification.
- Evaluating regression testing results.
- Documenting technical findings.
- Recommending acceptance, rejection, or remediation.

Technical review shall be independent of the change author
before operational authorization.

Where independent technical review is unavailable,
the proposed dependency baseline shall remain in
DEVELOPMENT status.

### 4.4 Software Vendors

Software vendors participating in B.E.E.P. evaluations
shall not independently modify the authoritative repository
dependency baseline.

Vendor requests for dependency changes shall be submitted
through the established repository governance process.

---

## 5. Authoritative Dependency Baseline

The initial Python dependency baseline is:

BEEP-PYDEP-001

Initial baseline version:

1.0.0

The authoritative dependency lock file is:

vendor-submissions/requirements.lock.txt

The initial dependency inventory consists of:

| Package | Version | Classification |
|---|---|---|
| jsonschema | 4.26.0 | Direct |
| attrs | 26.1.0 | Transitive |
| jsonschema-specifications | 2025.9.1 | Transitive |
| referencing | 0.37.0 | Transitive |
| rpds-py | 2026.9.1 | Transitive |
| typing-extensions | 4.16.0 | Transitive |

The authoritative lock file shall contain the applicable
approved or development dependency versions and associated
SHA-256 distribution hashes.

This table records the initial baseline and shall not
supersede the authoritative lock file.

Future dependency baselines shall be documented through
controlled repository changes.

---

## 6. Dependency Selection Requirements

Proposed dependencies shall be evaluated for:

- Functional necessity.
- Compatibility with the repository architecture.
- Compatibility with the supported Python runtime.
- Compatibility with existing dependencies.
- Availability of suitable binary distributions.
- Known security vulnerabilities.
- Package maintenance activity.
- Package ownership and provenance.
- Licensing compatibility.
- Dependency complexity.
- Availability of security updates.
- Potential effects on validation reproducibility.

Unnecessary dependencies should be avoided.

The addition of a dependency shall require a documented
technical justification.

Dependency popularity alone shall not constitute sufficient
justification for acceptance.

---

## 7. Dependency Version Control

All required third-party Python dependencies shall be
explicitly version pinned.

The following version specifications shall not be used
within an authoritative operational dependency lock file:

- Unrestricted package versions.
- Minimum-version-only requirements.
- Maximum-version-only requirements.
- Open-ended version ranges.
- Wildcard version requirements.
- Mutable development branches.
- Uncontrolled development snapshots.

Direct and transitive dependencies shall be included
in the applicable dependency lock file.

Dependency version changes shall require a controlled
review and update process.

Version pinning does not eliminate the requirement
for continuing vulnerability monitoring.

---

## 8. Package Integrity Verification

All authorized package distributions shall be verified
using SHA-256 cryptographic hashes.

Package integrity verification shall include:

1. Identification of the exact package version.
2. Identification of the intended distribution filename.
3. Verification of the distribution source.
4. Retrieval of the published SHA-256 digest.
5. Independent calculation of the downloaded file digest.
6. Comparison of published and calculated digests.
7. Verification that the distribution has not been yanked.
8. Documentation of the verification results.

A package distribution shall not be accepted when its
calculated digest differs from its authorized digest.

A matching SHA-256 digest establishes distribution integrity
relative to the expected digest.

It does not independently establish that the package
is free from malicious code or security vulnerabilities.

---

## 9. Authorized Package Sources

The initial authorized Python package index is:

https://pypi.org/simple

Package distribution metadata may be obtained from
the official Python Package Index.

Distribution downloads shall originate from authorized
package hosting infrastructure.

The initial authorized distribution hosting domain is:

files.pythonhosted.org

Alternative package indexes, private repositories,
or internal distribution mirrors shall require documented
technical review and applicable authorization.

Uncontrolled additional package indexes shall not be
used for authoritative dependency installation.

Package source restrictions shall be periodically
reviewed and strengthened where technically appropriate.

---

## 10. Distribution Requirements

The initial dependency baseline supports:

- CPython 3.11.
- Linux x86-64.
- GitHub Actions validation environments.
- Authorized binary wheel distributions.

Dependency installation shall require binary distributions
unless a documented exception has been authorized.

Uncontrolled source distribution builds shall not be
permitted in operational validation environments.

Compiled dependencies shall receive additional platform
and runtime compatibility review.

Support for additional operating systems, processor
architectures, or Python runtime versions shall require
verification of applicable package distributions and
their associated hashes.

The initial baseline shall not be represented as universally
compatible with unsupported execution environments.

---

## 11. Installation Security Requirements

Repository validation workflows using third-party Python
dependencies shall apply the following controls:

- Fresh isolated Python virtual environments.
- Explicit Python interpreter selection.
- Authoritative dependency lock file installation.
- Mandatory package hash verification.
- Binary-only distribution enforcement.
- Disabled package installation cache.
- Explicit authorized package index selection.
- Isolation from uncontrolled pip configuration.
- Installed dependency compatibility verification.
- Installed dependency version verification.
- Failure enforcement for unsuccessful installations.

The applicable pip installation controls shall include:

- --require-hashes
- --only-binary=:all:
- --no-cache-dir
- --index-url

Additional isolation controls shall be applied where
supported by the execution environment.

Preinstalled third-party dependencies shall not be relied
upon as a substitute for verified installation.

Installation success alone shall not constitute
dependency security approval.

---

## 12. Vulnerability Monitoring

The repository administrator or designated reviewer
shall conduct periodic vulnerability assessments.

Monitoring sources shall include, where applicable:

- Open Source Vulnerabilities (OSV).
- GitHub Advisory Database.
- National Vulnerability Database (NVD).
- Python Package Index release information.
- Official Python security announcements.
- Official package security advisories.
- Official package maintainer announcements.
- Other credible security information sources.

Vulnerability assessments shall evaluate the exact
dependency versions included in the applicable baseline.

Assessments shall distinguish between:

- Confirmed applicable vulnerabilities.
- Potentially applicable vulnerabilities.
- Vulnerabilities determined not applicable.
- Unresolved or disputed applicability.
- Unavailable or incomplete assessment information.

An unavailable monitoring source shall not be recorded
as having returned zero vulnerabilities.

A finding of zero known vulnerabilities shall be
limited to the sources, versions, and assessment date
documented in the review record.

---

## 13. Review Frequency

### 13.1 Routine Dependency Review

A documented dependency vulnerability review shall be
conducted at least monthly.

The review shall include:

- All direct dependencies.
- All transitive dependencies.
- Known vulnerability information.
- Package withdrawal or yanking information.
- Relevant package maintenance changes.
- Applicable security updates.
- Outstanding security findings.

### 13.2 Runtime Compatibility Review

A Python runtime and execution environment review
shall be conducted at least quarterly.

The review shall consider:

- Python runtime security updates.
- Python support lifecycle.
- GitHub Actions runner changes.
- Package installer changes.
- Binary wheel compatibility.
- Compiled dependency compatibility.
- Effects on validation reproducibility.

### 13.3 Annual Policy Review

This policy shall be reviewed at least annually.

The annual review shall evaluate:

- Continued effectiveness of security controls.
- Changes in repository architecture.
- Changes in software supply chain risks.
- Changes in dependency management practices.
- Outstanding security exceptions.
- Adequacy of governance responsibilities.
- Operational experience and lessons learned.

### 13.4 Event-Driven Review

Additional reviews shall be initiated when:

- A relevant security advisory is identified.
- A package distribution is yanked.
- Package ownership changes materially.
- A package integrity discrepancy is detected.
- A dependency becomes unsupported.
- A Python runtime security issue is identified.
- A validation environment changes materially.
- A suspected software supply chain incident occurs.

---

## 14. Vulnerability Severity and Response

Security findings shall be evaluated according to
their severity and applicability to repository operations.

Where available, published CVSS severity information
may support the assessment.

Published severity alone shall not replace evaluation
of repository-specific exposure and impact.

| Severity | Initial Assessment Target |
|---|---|
| Critical | Within 24 hours of discovery |
| High | Within 72 hours of discovery |
| Medium | Within 14 calendar days of discovery |
| Low | Within 30 calendar days of discovery |

These targets apply to initial assessment and escalation,
not guaranteed completion of remediation.

An initial assessment shall document:

- Affected package and version.
- Advisory identifier.
- Published severity.
- Repository-specific applicability.
- Potential operational impact.
- Available remediation.
- Interim protective measures.
- Assigned responsibility.
- Recommended action.

Suspected compromise or confirmed integrity failure
shall require immediate protective action.

Unresolved critical or high-severity findings shall
prevent new operational authorization unless a documented,
time-limited exception has been approved by the Board.

Where a finding affects an existing operational baseline,
the repository administrator shall assess whether affected
operations must be restricted or suspended.

---

## 15. Dependency Update Authorization

Dependency updates shall be conducted through controlled
repository changes.

A proposed update shall include:

1. Identification of the existing dependency baseline.
2. Identification of the proposed package changes.
3. Technical justification for the changes.
4. Vulnerability and compatibility assessment.
5. Verification of package distribution metadata.
6. Independent SHA-256 verification.
7. Updated dependency lock file.
8. Updated applicable version verification controls.
9. Updated applicable security demonstration controls.
10. Complete required regression testing.
11. Documented technical review.
12. Applicable governance authorization.

Dependency updates shall be proposed through a
development branch and pull request.

Automatic merging of dependency updates shall not
be permitted.

Automated dependency update tools may propose changes
but shall not independently authorize or merge them.

Emergency dependency updates shall remain subject to
integrity verification, regression testing, documentation,
and applicable authorization requirements.

---

## 16. Dependency Baseline Versioning

Each material dependency baseline change shall be
assigned a documented baseline version.

Baseline versions shall follow a controlled semantic
versioning approach.

MAJOR version changes may include:

- Incompatible Python runtime changes.
- Material dependency architecture changes.
- Changes affecting validation compatibility.
- Changes to fundamental dependency security requirements.

MINOR version changes may include:

- Compatible dependency additions.
- Compatible dependency upgrades.
- Expanded supported execution environments.
- Material compatible security control enhancements.

PATCH version changes may include:

- Compatible security patches.
- Compatible corrective package updates.
- Non-material baseline corrections.

Version classification shall consider actual repository
impact rather than relying solely on upstream package
version numbers.

Historical baseline versions and associated review
evidence shall be preserved.

An authorized historical baseline shall not be silently
overwritten.

---

## 17. Required Regression Testing

Dependency baseline changes shall undergo all applicable
repository regression testing before operational approval.

The initial regression baseline established during
development on 2026-12-16 consists of:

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

These counts represent the initial documented regression
baseline and may increase through controlled repository
development.

The current authorized test inventory shall govern
future regression acceptance requirements.

Required tests shall not be removed, skipped, or reduced
solely to obtain a successful dependency update.

All applicable required workflow status checks shall pass.

Regression results shall correspond to the proposed
repository commit and dependency baseline.

---

## 18. Controlled Dependency Security Demonstrations

The repository shall maintain controlled demonstrations
of dependency security enforcement.

The initial required demonstrations are:

| Identifier | Demonstration | Required Outcome |
|---|---|---|
| PHD-001 | Correct SHA-256 hash | Accepted |
| PHD-002 | Incorrect SHA-256 hash | Rejected |
| PHD-003 | Missing SHA-256 hash | Rejected |
| PHD-004 | Unpinned package version | Rejected |
| PHD-005 | Modified package distribution | Rejected |
| PHD-006 | Authoritative lock file preservation | Unchanged |

The initial demonstration script is:

vendor-submissions/demonstrate_dependency_hash_enforcement.py

Controlled rejection tests shall verify that rejection
occurred for the intended security reason.

Unrelated failures shall not be accepted as successful
security demonstrations.

The authoritative dependency lock file shall not be
intentionally corrupted during controlled testing.

The initial demonstrations use jsonschema as a
representative dependency.

These demonstrations verify enforcement mechanisms
and shall not be represented as exhaustive security
testing of every dependency.

---

## 19. Security Incident Response

A suspected dependency security incident may include:

- Unexpected package hash mismatch.
- Unauthorized dependency modification.
- Suspected malicious package distribution.
- Compromised package ownership.
- Unauthorized package source substitution.
- Unexpected package installation.
- Bypass of required security controls.
- Confirmed exploitation of a dependency vulnerability.

Upon identification of a suspected incident, the
repository administrator shall:

1. Restrict affected operations as appropriate.
2. Preserve relevant evidence.
3. Identify affected dependency baselines.
4. Identify affected validation environments.
5. Assess potentially affected evaluation results.
6. Notify the appropriate governance authority.
7. Develop a documented remediation plan.
8. Conduct required verification and regression testing.
9. Obtain applicable authorization before restoring
   affected operational activities.

Historical evidence shall not be deleted or rewritten
to conceal a security incident.

Sensitive incident information shall be handled through
appropriate controlled disclosure procedures.

---

## 20. Security Exceptions

Exceptions to this policy shall be documented and
subject to applicable authorization.

Each exception shall identify:

- Exception identifier.
- Applicable policy requirement.
- Technical justification.
- Affected dependency baseline.
- Identified security risks.
- Compensating controls.
- Responsible party.
- Authorization record.
- Effective date.
- Expiration date.
- Required follow-up actions.

Exceptions shall be limited in scope and duration.

Expired exceptions shall not remain effective without
renewed authorization.

Exceptions shall not be used to silently bypass
repository security controls.

Operational exceptions shall require Board authorization.

---

## 21. Documentation and Evidence Retention

Dependency review and update records shall be preserved.

Supporting evidence shall include, where applicable:

- Dependency inventory.
- Package version information.
- Distribution filenames.
- Published SHA-256 hashes.
- Independently calculated SHA-256 hashes.
- Package withdrawal status.
- Vulnerability assessment dates.
- Vulnerability assessment sources.
- Source availability and assessment limitations.
- Identified security findings.
- Compatibility assessment results.
- Proposed dependency changes.
- Regression testing results.
- Relevant repository commit identifiers.
- Pull request identifiers.
- Technical review records.
- Authorization records.
- Security exception records.
- Incident response records.

Required evidence shall be retained in durable,
appropriately controlled storage.

Temporary GitHub Actions logs or expiring workflow
artifacts shall not serve as the sole permanent
record of material governance decisions.

Records shall be maintained in accordance with
applicable B.E.E.P. retention requirements.

---

## 22. Supporting Documentation

This policy shall be supported by the following
repository documents:

docs/python-dependency-review-procedure.md

docs/python-dependency-review-log.md

The review procedure shall establish the detailed
process for conducting dependency assessments.

The review log shall preserve historical assessments,
findings, decisions, and supporting evidence references.

Supporting documents shall remain consistent with
this governing policy.

Where a conflict exists, the applicable authorized
governing policy shall take precedence.

---

## 23. Development and Operational Status

This policy is initially established in DEVELOPMENT
status.

Development implementation may include:

- Dependency inventory development.
- Package integrity verification.
- Automated workflow implementation.
- Controlled security demonstrations.
- Regression testing.
- Technical documentation development.
- Governance process development.

Development implementation does not establish
operational authorization.

The following shall not independently constitute
operational approval:

- Successful package installation.
- Successful vulnerability assessment.
- Successful unit testing.
- Successful security demonstrations.
- Successful GitHub Actions workflows.
- Pull request merge eligibility.
- Repository administrator acceptance.
- Publication of this policy.

Operational authorization shall require the applicable
technical review and formal B.E.E.P. Board authorization.

---

## 24. Policy Amendment and Review

Proposed policy amendments shall be documented through
controlled repository changes.

Material amendments shall identify:

- Reason for amendment.
- Affected policy requirements.
- Technical and governance impacts.
- Required implementation changes.
- Applicable regression testing.
- Technical review findings.
- Required authorization.

Historical policy versions shall remain traceable.

The policy shall be reviewed at least annually and
following material security or operational changes.

---

## 25. Approval Record

| Approval Field | Value |
|---|---|
| Policy Status | DEVELOPMENT |
| Technical Review | Pending |
| Technical Reviewer | Not Assigned |
| Technical Review Date | Pending |
| Board Authorization | Not Granted |
| Board Authorization Record | Pending |
| Approval Date | Pending |
| Effective Date | Pending |

No operational authorization is implied by the
creation or publication of this document.

---

## 26. Document Revision History

| Version | Date | Description | Status |
|---|---|---|---|
| 1.0.0 | 2026-12-16 | Initial Python dependency security policy | DEVELOPMENT |

---

Building Energy Efficiency Professionals (B.E.E.P.)

"The Professionals Behind the Performance"

End of Document
