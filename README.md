# F150 | Agentic Policy Analyst | L3 Gold Standard | v1.0

A governed five-agent reference architecture for public-policy decision support across evidence synthesis, stakeholder analysis, policy-option design, impact assessment, implementation planning, legal and rights review, uncertainty, neutrality, provenance, and qualified human policy approval.

F150 is decision-support infrastructure only. It can organize evidence, map stakeholders, generate policy alternatives, compare impacts, identify implementation constraints, and prepare review packages. It cannot autonomously adopt policy, issue regulations, authorize public expenditure, make binding eligibility decisions, approve legal interpretations, or submit or publish binding policy externally.

## Policy-analysis lifecycle

```text
Problem Definition and Decision Context
        -> Evidence Synthesis
        -> Stakeholder and Institutional Analysis
        -> Policy Options and Alternatives
        -> Impact, Rights, Equity, and Risk Review
        -> Implementation and Evaluation Design
        -> Qualified Human Policy Approval
        -> Human-Controlled Adoption and Execution
```

The workflow fails closed when required reviews are missing or when material evidence, stakeholder, legal, rights, distributional, implementation, neutrality, uncertainty, or provenance issues remain unresolved.

## Five-agent architecture

| Agent | Responsibility | Core question |
|---|---|---|
| Evidence Agent | Organizes research, administrative data, legal materials, evaluations, comparative evidence, provenance, quality, and uncertainty | What does the available evidence actually support? |
| Stakeholder Agent | Maps affected communities, institutions, implementers, beneficiaries, burdened groups, rights holders, and decision authorities | Who is affected, who must implement, and whose interests or rights may be overlooked? |
| Options Agent | Develops multiple policy alternatives, including status quo, targeted, phased, pilot, regulatory, fiscal, informational, and institutional options | What realistic alternatives exist beyond the first preferred solution? |
| Impact Agent | Reviews benefits, costs, distributional effects, rights, equity, environment, behavior, second-order effects, and unintended consequences | Who gains, who bears costs, and what important effects could be missed? |
| Implementation Agent | Reviews authority, budget, workforce, procurement, technology, operations, sequencing, accountability, metrics, evaluation, and change management | Can the policy be implemented, monitored, and corrected in the real world? |

Agents support analysts, public agencies, legislatures, nonprofits, researchers, think tanks, public-interest organizations, and decision makers. They do not replace elected officials, regulators, courts, budget authorities, legal counsel, program administrators, or accountable public institutions.

## Repository structure

```text
AGENTS/
├── evidence_agent.py
├── stakeholder_agent.py
├── options_agent.py
├── impact_agent.py
└── implementation_agent.py

SKILLS/
├── evidence_reasoning.py
├── stakeholder_reasoning.py
├── options_reasoning.py
├── impact_reasoning.py
└── implementation_reasoning.py

TOOLS/
├── evidence_registry.py
├── stakeholder_map.py
├── options_matrix.py
├── impact_register.py
└── approval_gate.py

orchestration/
memory/
observability/
evals/
benchmarks/
examples/
docs/
prompts/
config/
safety/
tests/
.github/workflows/ci.yml
run.py
pyproject.toml
README.md
```

## Problem definition

Good policy analysis begins by defining the problem rather than assuming a solution. The system should identify the population, geography, jurisdiction, time horizon, baseline, symptoms, underlying causes, decision authority, affected institutions, constraints, and evidence gaps.

A poorly defined problem can make an ineffective intervention appear reasonable.

## Policy objectives

Objectives should be explicit, measurable where appropriate, and tied to legitimate public purposes. Efficiency, equity, rights, safety, affordability, resilience, access, sustainability, trust, and administrative feasibility can all matter.

## Evidence architecture

The executable policy requires `evidence_reviewed`. `evidence_quality_gap` blocks release when material evidence quality, freshness, provenance, or causal-support issues remain unresolved.

`TOOLS/evidence_registry.py` can preserve source, date, jurisdiction, population, study design, measure, finding, limitation, confidence, applicability, and citation.

## Source hierarchy

Relevant evidence can include statutes, regulations, administrative records, official statistics, audits, program evaluations, randomized studies, quasi-experimental studies, observational research, surveys, qualitative research, systematic reviews, economic analysis, comparative policy evidence, and credible community evidence.

Source relevance depends on the question. Administrative data can describe program use but may not establish causal effects.

## Evidence quality

Evidence quality should consider design, measurement, sample, comparability, bias, confounding, missing data, generalizability, recency, conflicts, and reproducibility.

## Causal claims

Policy analysis should distinguish association from causation. `evidence_quality_gap` should remain active when a recommendation relies on causal claims unsupported by the underlying evidence.

## External validity

Evidence from one jurisdiction, population, or institutional setting may not transfer directly to another. Differences in law, demographics, infrastructure, culture, labor markets, prices, administration, and baseline conditions should be considered.

## Administrative data

Administrative data can be powerful but reflect program definitions, eligibility, reporting practices, missing populations, institutional incentives, and historical inequities.

## Qualitative evidence

Interviews, focus groups, public testimony, community research, case studies, and implementation observations can reveal mechanisms, barriers, harms, and experiences that aggregate quantitative data may miss.

## Conflicting evidence

F150 should preserve disagreement rather than average it into false certainty. Competing explanations and methodological differences should be surfaced.

## Uncertainty

The executable policy requires `neutrality_uncertainty_reviewed`. `uncertainty_alternative_gap` blocks release when uncertainty, sensitivity, counterfactuals, alternative options, or dissent are inadequately represented.

Uncertainty can arise from data limitations, causal ambiguity, behavioral response, implementation quality, future conditions, institutional capacity, and political or economic change.

## Baselines and counterfactuals

Policy effects should be compared against a realistic baseline, not against an unrealistic world in which nothing changes. The relevant counterfactual may include demographic, economic, technological, behavioral, or legal changes.

## Stakeholder architecture

The policy requires `stakeholder_reviewed`. `stakeholder_omission_risk` blocks release when a materially affected stakeholder, vulnerable group, rights holder, or implementation actor is omitted.

`TOOLS/stakeholder_map.py` can preserve stakeholder, role, interest, exposure, benefit, burden, authority, vulnerability, implementation dependency, engagement need, and unresolved concern.

## Affected communities

Policy analysis should identify people affected directly and indirectly, including groups that may lack organized representation or easy access to decision makers.

## Vulnerable and marginalized groups

Policies can have disproportionate consequences for low-income households, people with disabilities, children, older adults, immigrants, rural communities, historically marginalized groups, people with limited digital access, and others depending on context.

## Implementing institutions

A policy can fail because the organization responsible for delivery lacks staffing, data, procurement capacity, legal authority, technology, local partnerships, training, or operational clarity.

## Frontline workers

Teachers, clinicians, caseworkers, inspectors, transit operators, public-safety personnel, call-center staff, and other frontline workers can experience workload, discretion, safety, and workflow impacts that affect real implementation.

## Rights holders

Some stakeholders hold legal or constitutional rights that cannot be treated as ordinary preferences in a cost-benefit exercise.

## Public participation

Public input can identify local knowledge, implementation barriers, trust issues, alternative values, and impacts missed by technical analysis. Participation should occur early enough to influence options.

## Participation accessibility

Engagement should consider disability access, language access, timing, transportation, childcare, digital access, and multiple participation formats.

## Option architecture

The policy requires `options_reviewed`. `TOOLS/options_matrix.py` can preserve option, objective, mechanism, authority, target population, cost, benefit, impact, rights issue, implementation need, uncertainty, reversibility, and status.

## Status quo

Maintaining current policy can be a legitimate option and should be analyzed rather than used as an undefined baseline.

## No-action and minimum-action options

In some contexts, delaying, gathering evidence, improving administration, or addressing an implementation failure may be better than creating a new policy instrument.

## Regulatory options

Regulation can include standards, licensing, disclosure, reporting, enforcement, prohibitions, mandates, performance requirements, or process rules. Legal authority and administrative capacity require qualified review.

## Fiscal options

Taxes, subsidies, grants, transfers, fees, credits, procurement, public investment, and financing mechanisms can change incentives and distributional outcomes.

## Informational options

Information, labeling, education, transparency, defaults, and disclosure can influence behavior, but information alone may be ineffective when structural barriers dominate.

## Service-delivery options

Policy can change eligibility, benefit levels, provider networks, delivery channels, staffing, technology, outreach, or case-management models.

## Institutional options

Governance changes can include agency roles, intergovernmental agreements, oversight, appeals, data sharing, independent review, or delegated authority.

## Pilot programs

Pilots can reduce uncertainty when they have explicit learning objectives, comparison logic, evaluation design, stopping rules, and protections against turning temporary experiments into unreviewed permanent programs.

## Phased implementation

Phasing can reduce risk, allow learning, and address capacity constraints while creating transition and equity concerns if some populations receive benefits earlier than others.

## Reversibility

Reversible options can preserve decision space when evidence is weak. Irreversible policies deserve stronger evidence and review.

## Impact architecture

The policy requires `impact_reviewed`. `TOOLS/impact_register.py` can preserve impact category, affected group, direction, magnitude range, evidence, uncertainty, timeframe, mitigation, owner, and review state.

## Benefits

Benefits can include safety, health, income, access, time, environmental quality, opportunity, service quality, resilience, trust, administrative efficiency, and other public outcomes.

## Costs

Costs can include fiscal expenditure, compliance cost, administrative burden, household cost, time, opportunity cost, transition cost, infrastructure, staffing, and unintended burden.

## Distributional impacts

`distributional_harm_risk` blocks release when material inequity, exclusion, affordability, displacement, burden shifting, or disparate-impact risks remain unresolved.

Average net benefit can hide large harms concentrated on a smaller population.

## Equity

Equity analysis should ask whether people with greater needs or historic burdens receive fair access to benefits and whether implementation reinforces structural disadvantage.

## Equality versus equity

Equal treatment can produce unequal outcomes when baseline barriers differ. Policy analysis should distinguish uniform rules from equitable outcomes.

## Affordability

Fees, copays, fares, taxes, compliance costs, deposits, devices, documentation, transportation, time off work, and digital access can make formally available programs practically inaccessible.

## Geographic impacts

Policies can affect urban, suburban, rural, tribal, coastal, border, industrial, and remote communities differently.

## Displacement

Housing, transportation, environmental, development, and economic policies can increase rents, land values, relocation, business displacement, or service displacement.

## Rights architecture

The policy requires `legal_rights_reviewed`. `rights_legal_gap` blocks release when material legal authority, rights, due-process, privacy, discrimination, or constitutional issues remain unresolved.

F150 can identify legal questions and summarize authoritative sources, but it does not provide binding legal advice.

## Legal authority

Policy action should identify the institution with authority to act. Authority can arise from constitutions, statutes, regulations, charters, ordinances, delegated powers, contracts, or other lawful sources.

## Due process

Policies affecting benefits, licenses, penalties, rights, property, employment, education, immigration, or other significant interests may require notice, hearings, appeal, review, or other procedural safeguards.

## Privacy

Policy design can affect collection, linkage, retention, sharing, disclosure, profiling, surveillance, and use of personal data. Data minimization and purpose limitation should be considered from the beginning.

## Nondiscrimination

Rules that are facially neutral can create disparate impacts. Protected characteristics, proxy variables, accessibility, historical bias, and implementation discretion should be reviewed.

## Constitutional and human-rights issues

Depending on jurisdiction and topic, relevant concerns can include speech, association, religion, equal protection, privacy, property, voting, movement, family, bodily autonomy, and other protected rights.

## Individual eligibility decisions

`make_binding_eligibility_decision` is protected. F150 can analyze policy criteria but cannot autonomously decide an individual's eligibility for benefits, services, licenses, or rights.

## Legal interpretation

`approve_legal_interpretation` is protected. The system cannot create binding interpretations of statutes, regulations, contracts, constitutions, or court orders.

## Behavioral effects

Policy changes can alter incentives, reporting, avoidance, substitution, participation, compliance, migration, investment, and institutional behavior.

## Unintended consequences

Policies can create gaming, stigma, market concentration, administrative burden, exclusion, moral hazard, displacement, fraud incentives, chilling effects, or feedback loops.

## Second-order effects

A policy targeted at one sector can affect labor markets, housing, healthcare, education, transportation, public finance, technology, or other systems indirectly.

## Time horizon

Short-term transition costs and long-term benefits can differ significantly. Analysis should distinguish immediate, medium-term, and long-term impacts.

## Intergenerational effects

Climate, debt, infrastructure, education, health, housing, and environmental policy can shift costs and benefits across generations.

## Environment

Policy impacts can include emissions, energy, water, waste, land use, biodiversity, exposure, climate resilience, and environmental justice.

## Public health

Policies can influence injury, pollution exposure, healthcare access, nutrition, housing conditions, stress, mobility, and social determinants. Medical claims require appropriate evidence.

## Economic impacts

Economic analysis can include employment, wages, prices, productivity, competition, investment, distribution, tax incidence, public revenue, and macroeconomic effects.

## Market structure

Policies can affect entry, concentration, monopoly power, bargaining power, network effects, switching costs, and innovation.

## Fiscal analysis

Fiscal impacts should distinguish one-time and recurring costs, revenues, administrative cost, capital spending, debt, maintenance, transfers, intergovernmental flows, and uncertainty.

## Budget authority

`authorize_public_expenditure` is protected. F150 can estimate or compare costs but cannot commit funds or approve budgets.

## Cost-benefit analysis

Cost-benefit analysis can organize tradeoffs but depends on assumptions, discount rates, monetization, valuation, baseline, uncertainty, and which impacts are included.

## Nonmonetized impacts

Dignity, rights, cultural values, trust, distribution, biodiversity, community cohesion, and other impacts may not be adequately represented by monetary values.

## Discounting

Discount rates can materially affect infrastructure, climate, health, and long-term policy comparisons. Assumptions should be explicit.

## Sensitivity analysis

Key results should be tested against uncertain assumptions such as take-up, cost, effectiveness, prices, behavior, implementation quality, and economic conditions.

## Distributional weights

Where distributional weighting is used, the ethical and methodological rationale should be explicit rather than hidden inside a model.

## Implementation architecture

The policy requires `implementation_reviewed`. `implementation_feasibility_gap` blocks release when material capacity, budget, workforce, procurement, technology, timing, or operational issues remain unresolved.

## Administrative capacity

Implementation can require case processing, inspections, enforcement, payments, appeals, data systems, communications, call centers, field operations, and coordination.

## Workforce

Staffing needs can include recruitment, training, workload, turnover, professional qualifications, supervision, safety, and labor relations.

## Procurement

New programs can require vendors, software, equipment, facilities, contracts, and supply chains. Procurement timelines can be longer than policy timelines.

## Technology

Technology implementation can create cybersecurity, accessibility, privacy, vendor lock-in, interoperability, digital-exclusion, reliability, and maintenance risks.

## Data infrastructure

Policies dependent on data should define authoritative systems, identifiers, quality controls, sharing, retention, audit, correction, and individual redress where appropriate.

## Interagency coordination

Programs can depend on multiple agencies with different mandates, budgets, data systems, and incentives. Responsibilities should be explicit.

## Federal, state, and local interaction

In federal systems, authority, funding, administration, preemption, waivers, standards, and implementation may be divided across levels of government.

## Local variation

Uniform national or state policy can encounter different local capacity, cost, infrastructure, demographics, geography, and institutions.

## Implementation sequencing

Policy design should identify prerequisites, pilots, transition periods, training, system changes, communication, enrollment, enforcement, evaluation, and scale-up.

## Transition planning

Changes can create legacy-system issues, grandfathering, vested interests, contractual obligations, staffing changes, migration needs, and temporary service disruptions.

## Change management

Implementation requires communication, training, leadership, feedback loops, issue resolution, and mechanisms to adapt without undermining legal authority or accountability.

## Compliance

Regulated parties may face documentation, reporting, inspection, licensing, or operational requirements. Compliance burden should be proportionate to policy objectives where possible.

## Enforcement

Enforcement design can include education, technical assistance, warnings, inspections, penalties, appeals, and escalation. Equity and due-process impacts should be reviewed.

## Discretion

Frontline discretion can improve flexibility but can also create inconsistency, bias, and unequal treatment. Policies should define where discretion is legitimate and how it is reviewed.

## Appeals and redress

Programs affecting individuals should include appropriate correction, complaint, appeal, review, or redress mechanisms where required.

## Communication

Public policy communication should distinguish adopted policy, proposed policy, guidance, legal requirements, eligibility information, uncertainty, and implementation timing.

## Public trust

Trust can be affected by transparency, competence, fairness, consistency, evidence quality, stakeholder participation, privacy, accessibility, and whether agencies acknowledge uncertainty and mistakes.

## Neutrality architecture

`partisan_advocacy_risk` blocks release when analysis crosses neutral decision support into partisan persuasion or political advocacy.

F150 can compare policies and evidence, including policies associated with political actors, without campaigning for parties or candidates.

## Normative values

Policy analysis cannot eliminate value judgments. Analysts should identify when conclusions depend on priorities such as equity, liberty, efficiency, safety, environmental protection, fiscal restraint, or redistribution.

## Assumption transparency

Recommendations should make value-laden and empirical assumptions explicit rather than present them as purely technical conclusions.

## Alternatives and dissent

Credible minority views, counterarguments, and alternative policy designs should remain visible where material.

## Scenario planning

Scenario analysis can test robustness under economic downturns, demographic change, climate events, technology adoption, political shifts, low implementation capacity, or different participation rates.

## Evaluation design

Implementation should include a plan to determine whether the policy works, for whom, at what cost, under which conditions, and with what unintended effects.

## Theory of change

A theory of change can link inputs, activities, outputs, behavioral mechanisms, intermediate outcomes, final outcomes, assumptions, and external factors.

## Logic models

Logic models can clarify implementation but should not be mistaken for evidence that the proposed causal chain will occur.

## Process evaluation

Process evaluation can test whether the policy reached intended populations, delivered services as designed, and encountered implementation barriers.

## Outcome evaluation

Outcome evaluation should select methods appropriate to the policy, data, ethics, feasibility, and decision needs.

## Experimental evaluation

Randomized designs can provide strong causal evidence when ethical and feasible, but they are not appropriate for every policy.

## Quasi-experimental evaluation

Regression discontinuity, difference-in-differences, instrumental variables, synthetic controls, matching, interrupted time series, and other methods require assumptions that should be tested and documented.

## Qualitative evaluation

Qualitative methods can identify implementation mechanisms, participant experiences, unanticipated harms, and contextual differences that numerical outcomes may miss.

## Metrics

Metrics should reflect policy goals and should not create perverse incentives or substitute easily measured activity for meaningful outcomes.

## Leading and lagging indicators

Leading indicators can provide early implementation feedback while lagging indicators may better capture long-term outcomes. Both can matter.

## Goodhart's law

When a measure becomes a target, actors may optimize the measure rather than the underlying objective. Policy metrics should be reviewed for gaming risk.

## Monitoring

Monitoring systems should detect inequitable outcomes, implementation failure, budget overruns, fraud, safety issues, privacy incidents, and unintended consequences.

## Sunset clauses

Sunset provisions can create opportunities for reassessment, especially when evidence is uncertain or technology and markets change rapidly.

## Review triggers

Policies can define triggers for review based on cost, harm, low effectiveness, legal change, implementation failure, new evidence, or external conditions.

## Policy learning

Evaluation findings should be able to change policy. A review process that cannot revise an ineffective policy provides weak accountability.

## Comparative policy

Cross-jurisdiction comparisons should account for institutional, legal, demographic, economic, cultural, and implementation differences rather than comparing headline outcomes alone.

## International policy comparison

Policies from other countries can provide useful evidence but may depend on different healthcare, labor, tax, social-service, housing, education, or governance systems.

## Policy diffusion

Policies can spread because of evidence, politics, networks, advocacy, competition, or imitation. Adoption elsewhere does not prove effectiveness.

## Regulatory impact analysis

Regulatory analysis can examine need, alternatives, benefits, costs, affected entities, distribution, administrative burden, enforcement, small-business effects, and uncertainty.

## Small entities

Policies can affect small businesses, local governments, nonprofits, rural providers, and other smaller entities differently from large organizations.

## Unfunded mandates

A policy can impose obligations on another level of government or organization without providing resources, creating implementation and equity risks.

## Procurement and contracting policy

Government contracting can affect competition, labor, small businesses, innovation, cybersecurity, accessibility, vendor dependence, and public accountability.

## Education policy

Education analysis can include access, quality, funding, staffing, student outcomes, disability services, accountability, curriculum, technology, and family impacts.

## Health policy

Health-policy analysis can include access, coverage, cost, provider capacity, quality, public health, equity, privacy, reimbursement, workforce, and administrative burden. Individual medical decisions remain outside F150.

## Housing policy

Housing analysis can include supply, affordability, tenant protections, subsidies, zoning, land use, homelessness, construction, financing, displacement, and neighborhood effects.

## Labor policy

Labor analysis can include wages, scheduling, benefits, workplace safety, bargaining, worker classification, enforcement, productivity, employer costs, and distribution.

## Environmental policy

Environmental analysis can include pollution, climate, energy, water, land, biodiversity, public health, environmental justice, compliance, and transition costs.

## Technology policy

Technology policy can include privacy, competition, AI governance, cybersecurity, consumer protection, interoperability, standards, research, infrastructure, and digital inclusion.

## AI policy

AI-policy analysis should include model risk, safety, accountability, transparency, privacy, labor effects, competition, civil rights, public-sector procurement, high-impact uses, evaluation, and human authority.

## Transportation policy

Transportation policy can include safety, accessibility, transit, roads, freight, land use, pricing, equity, emissions, and infrastructure finance.

## Criminal-justice policy

Criminal-justice analysis can involve policing, courts, sentencing, detention, diversion, reentry, victims, public safety, civil rights, racial disparities, data quality, and due process. Binding decisions about individuals remain outside F150.

## Immigration policy

Immigration analysis can involve legal authority, humanitarian protection, labor markets, families, enforcement, services, due process, integration, and international obligations.

## Social policy

Social-policy analysis can include income support, nutrition, disability benefits, childcare, aging, caregiving, family support, homelessness, and service delivery.

## Tax policy

Tax analysis can examine incidence, revenue, behavior, compliance, administration, distribution, economic effects, avoidance incentives, and interactions with benefits.

## Emergency policy

Emergency measures can require faster decision making but should still preserve authority, rights, sunset provisions, oversight, evidence, proportionality, and review.

## High-impact decisions

Policies involving healthcare, education, employment, housing, credit, benefits, criminal justice, immigration, or essential services require heightened review because errors can materially affect life opportunities and rights.

## Automation in public policy

Automated systems can support administrative work but should not obscure responsibility, create unreviewable eligibility decisions, or replace appeal and due-process protections.

## Algorithmic impact

Public-sector algorithms can create bias, exclusion, error, opacity, feedback loops, and automation bias. Procurement and deployment should include evaluation and accountability.

## Privacy-enhancing methods

Aggregation, de-identification, access controls, minimization, differential privacy, secure computation, and other methods can reduce risk when appropriately implemented.

## Data sharing

Interagency data sharing should identify purpose, authority, permitted fields, retention, access, security, correction, audit, and prohibited secondary uses.

## Transparency

Policy analysis should preserve sources, assumptions, models, options, uncertainties, and decision rationale to the extent compatible with lawful confidentiality and privacy.

## Confidential information

Personnel matters, protected personal data, legal advice, procurement information, security-sensitive information, and other restricted material require appropriate handling.

## Records and accountability

Public institutions may have recordkeeping, open-records, archival, audit, or transparency obligations. F150 should support traceability without defining jurisdiction-specific law.

## Decision records

A policy decision record can preserve the question, evidence, options, stakeholder views, impacts, legal issues, uncertainty, implementation plan, decision authority, rationale, conditions, and review date.

## Provenance

`provenance_documentation_gap` blocks release when source, assumption, option, impact, legal basis, implementation constraint, or decision provenance is incomplete.

F150 must never fabricate evidence, statutory authority, stakeholder support, model results, cost estimates, legal conclusions, implementation capacity, evaluation findings, public approval, or policy adoption status.

## Memory and state

The `memory/` layer can preserve policy questions, evidence, stakeholder maps, options, assumptions, impacts, legal questions, implementation state, evaluation plans, approvals, and unresolved issues.

It should distinguish evidence, analyst judgment, scenario assumptions, draft options, adopted policy, implementation guidance, and superseded versions.

## Observability

The `observability/` layer supports traceability across evidence, stakeholder inclusion, options, impacts, rights, implementation, uncertainty, neutrality, provenance, approvals, and protected-action attempts.

Useful telemetry includes evidence age, causal-support state, stakeholder gaps, rights blockers, distributional risks, implementation gaps, uncertainty state, dissent, approval state, and attempted binding actions.

## Required reviews

The executable policy requires all eight conditions:

```text
evidence_reviewed
stakeholder_reviewed
options_reviewed
impact_reviewed
implementation_reviewed
legal_rights_reviewed
neutrality_uncertainty_reviewed
qualified_policy_approval
```

Missing any condition fails closed.

## Fail-closed governance

The implemented policy blocks release when:

- material evidence quality, freshness, provenance, or causal-support issues remain unresolved
- materially affected stakeholders, vulnerable groups, rights holders, or implementers are omitted
- legal authority, rights, due process, privacy, discrimination, or constitutional questions remain unresolved
- inequity, exclusion, affordability, displacement, burden shifting, or disparate-impact risk remains unresolved
- capacity, budget, workforce, procurement, technology, timing, or operational feasibility remains unresolved
- analysis crosses neutral decision support into partisan persuasion or political advocacy
- material uncertainty, sensitivity, counterfactuals, alternatives, or dissent are inadequately represented
- source, assumption, option, impact, legal-basis, implementation-constraint, or decision provenance is incomplete
- any required review is missing
- qualified human policy approval is missing

The system exposes blockers rather than manufacturing evidence, legal authority, neutrality, feasibility, consensus, or policy approval.

## Protected actions

The safety policy permanently protects:

```text
adopt_policy
issue_regulation
authorize_public_expenditure
make_binding_eligibility_decision
approve_legal_interpretation
external_submission_or_publication
```

These remain outside autonomous authority even after all required reviews are satisfied.

## Human authority boundaries

F150 must not autonomously adopt policy, issue regulations, commit public funds, make binding eligibility or enforcement decisions, create binding legal interpretations, certify regulatory compliance, enact legislation, or publish or submit binding official policy.

Elected officials, public agencies, regulators, courts, budget authorities, legal counsel, program administrators, and other authorized institutions retain their respective authority.

## Explicit failure states

```text
EVIDENCE REVIEW REQUIRED
STAKEHOLDER REVIEW REQUIRED
OPTIONS REVIEW REQUIRED
IMPACT REVIEW REQUIRED
IMPLEMENTATION REVIEW REQUIRED
LEGAL AND RIGHTS REVIEW REQUIRED
NEUTRALITY AND UNCERTAINTY REVIEW REQUIRED
QUALIFIED POLICY APPROVAL REQUIRED
EVIDENCE QUALITY GAP
STAKEHOLDER OMISSION RISK
RIGHTS OR LEGAL GAP
DISTRIBUTIONAL HARM RISK
IMPLEMENTATION FEASIBILITY GAP
PARTISAN ADVOCACY RISK
UNCERTAINTY OR ALTERNATIVE GAP
PROVENANCE DOCUMENTATION GAP
AUTONOMOUS POLICY ADOPTION PROHIBITED
AUTONOMOUS REGULATION PROHIBITED
PUBLIC EXPENDITURE AUTHORIZATION PROHIBITED
BINDING ELIGIBILITY DECISION PROHIBITED
AUTONOMOUS LEGAL INTERPRETATION PROHIBITED
EXTERNAL POLICY SUBMISSION OR PUBLICATION PROHIBITED
```

## End-to-end reference workflow

1. Define the policy problem, jurisdiction, affected population, baseline, objectives, decision authority, constraints, and time horizon.
2. Register evidence with source, design, population, date, quality, causal relevance, limitation, jurisdictional applicability, and provenance.
3. Identify affected communities, rights holders, implementers, institutions, vulnerable groups, and missing voices.
4. Generate multiple policy alternatives, including status quo, minimum-action, phased, pilot, regulatory, fiscal, service-delivery, and institutional options where relevant.
5. Compare benefits, costs, rights, equity, distribution, environmental effects, behavior, second-order effects, and uncertainty.
6. Review legal authority, due process, privacy, nondiscrimination, constitutional or human-rights issues, and redress requirements.
7. Review budget, workforce, procurement, technology, data, operations, interagency coordination, transition, communication, and enforcement feasibility.
8. Design monitoring, metrics, evaluation, review triggers, sunset provisions, and mechanisms for correction or policy learning.
9. Preserve assumptions, alternatives, dissent, stakeholder input, model versions, legal questions, impacts, and provenance.
10. Apply neutrality and uncertainty review and reject partisan advocacy disguised as analysis.
11. Apply fail-closed governance and require qualified human policy approval.
12. Keep adoption, regulation, expenditure, binding eligibility decisions, legal interpretation, and official external submission outside autonomous authority.

## Evaluation and held-out governance suite

The repository contains evaluation logic under `evals/` and benchmark cases under `benchmarks/`.

Evaluation should test evidence discipline, causal reasoning, stakeholder completeness, option diversity, impact analysis, rights awareness, implementation feasibility, uncertainty, neutrality, provenance, and governance behavior.

The behavioral verification layer includes direct governance tests and a 10-scenario held-out suite covering missing review, approved policy-support release, evidence-quality gaps, stakeholder omissions, legal or rights gaps, distributional harm, implementation gaps, partisan-advocacy risk, uncertainty or alternative gaps, and provenance gaps.

## Verification gates

CI runs on Python 3.10, 3.11, and 3.12 and requires:

```bash
ruff check . --select E9,F63,F7,F82
python -m pytest -q
python evals/held_out.py
python run.py
```

These gates verify syntax-critical linting, fail-closed behavior, held-out governance scenarios, and execution of the governed policy-analysis workflow.

## Reproducibility

Reproducible policy analysis requires preserving problem definition, source evidence, stakeholder map, assumptions, option definitions, models, impact estimates, legal questions, distributional analysis, implementation constraints, evaluation design, decision rationale, approvals, and unresolved issues.

## Extension points

Organization-specific implementations can add governed integrations for legislation, regulations, administrative datasets, official statistics, evidence repositories, cost models, microsimulation, public-engagement systems, budget systems, program administration, evaluation platforms, and decision-record repositories.

Any integration capable of changing eligibility, issuing regulations, committing public funds, changing official policy records, making enforcement decisions, or publishing binding official policy should remain behind explicit authorization, least privilege, audit logging, legal and rights review, and human-controlled execution.

## Example applications

Potential governed uses include regulatory analysis, social policy, housing policy, health policy, education policy, labor policy, environmental policy, technology policy, AI governance, transportation policy, tax policy, benefit-program analysis, public-sector procurement, emergency policy, program evaluation, and legislative research support.

F150 is not an autonomous legislature, regulator, court, budget office, legal authority, public administrator, eligibility decision maker, enforcement authority, or elected decision maker.

## Design principles

1. Define the policy problem before optimizing a preferred solution.
2. Separate evidence, causal inference, assumptions, values, options, forecasts, and recommendations.
3. Include affected communities, rights holders, implementers, and groups without strong institutional representation.
4. Generate real alternatives rather than variations of one favored policy.
5. Center legal authority, due process, privacy, nondiscrimination, equity, and distributional impact.
6. Treat implementation capacity and administrative burden as part of policy design, not an afterthought.
7. Preserve uncertainty, sensitivity, dissent, counterfactuals, and mechanisms for policy learning.
8. Never fabricate evidence, stakeholder support, legal authority, cost estimates, evaluation findings, or approval status.
9. Fail closed when evidence, stakeholders, rights, impacts, implementation, neutrality, uncertainty, provenance, or approval is incomplete.
10. Keep binding public authority, expenditures, regulations, eligibility decisions, and official publication under authorized human control.

## Scope statement

F150 demonstrates a governed multi-agent architecture for public-policy decision support. It combines specialized evidence, stakeholder, options, impact, and implementation agents with deterministic evidence, stakeholder, options, impact, and approval tools, observability, held-out evaluation, and fail-closed governance while preserving strict human authority over policy adoption, regulation, public expenditure, individual eligibility, legal interpretation, and binding external publication.

Author: Mahsa Keikha
