# Power BI CI/CD Architecture

## 1. Overview

This repository implements a standardized Continuous Integration and Continuous Deployment (CI/CD) framework for Power BI reports and semantic models.

The architecture uses:

- **Power BI Desktop** for report and semantic model development
- **Power BI Project (PBIP)** format for source control
- **GitHub Enterprise** for version control and collaboration
- **GitHub Actions** for CI/CD automation
- **Microsoft fabric-cicd** for automated deployment
- **Microsoft Fabric / Power BI Workspaces** for environment management
- **Microsoft Entra ID** for secure authentication

### Objectives

- Standardize Power BI development and deployment.
- Enable version control for reports and semantic models.
- Eliminate manual publishing to production.
- Introduce automated validation and deployment.
- Support DEV, UAT, and PROD environments.
- Establish governance through pull requests and approvals.
- Enable repeatable and auditable deployments.

---

## 2. Architecture

```mermaid
flowchart TD
    A["Power BI Desktop<br/>PBIP Project"] --> B["GitHub Repository"]

    B --> C["Feature Branch"]
    C --> D["Pull Request"]

    D --> E["GitHub Actions - CI"]

    E --> F["Validate PBIP Structure"]
    F --> G["Validate Semantic Model"]
    G --> H["Code Review and Approval"]

    H --> I["Merge to Main"]

    I --> J["GitHub Actions - CD"]

    J --> K["Authenticate with Microsoft Entra ID"]

    K --> L["Microsoft fabric-cicd"]

    L --> M["DEV Workspace"]

    M --> N["Automated Validation"]

    N --> O["UAT Approval"]

    O --> P["UAT Workspace"]

    P --> Q["UAT Testing"]

    Q --> R["Production Approval"]

    R --> S["PROD Workspace"]

    style A fill:#E3F2FD,color:#000
    style B fill:#E8EAF6,color:#000
    style E fill:#FFF3E0,color:#000
    style J fill:#FFF3E0,color:#000
    style L fill:#E1F5FE,color:#000
    style M fill:#E8F5E9,color:#000
    style P fill:#FFF9C4,color:#000
    style S fill:#C8E6C9,color:#000
```

### Deployment Flow

1. Developers create or modify Power BI reports.
2. Changes are committed to a GitHub feature branch.
3. A pull request triggers the CI workflow.
4. Automated validation checks the project.
5. Reviewers approve the pull request.
6. Changes are merged into the main branch.
7. GitHub Actions deploys the approved version to DEV.
8. Automated validation runs against DEV.
9. Approved changes are promoted to UAT.
10. Following UAT sign-off, the same approved revision is deployed to PROD.

---

## 3. Technology Stack

| Component | Technology | Purpose |
|-----------|------------|---------|
| Development | Power BI Desktop | Report development |
| Project Format | PBIP | Source-controlled Power BI artifacts |
| Version Control | GitHub Enterprise | Repository management |
| CI/CD | GitHub Actions | Workflow automation |
| Deployment | Microsoft fabric-cicd | Deploy reports and semantic models |
| Authentication | Microsoft Entra ID | Secure deployment authentication |
| DEV | Power BI Workspace | Development validation |
| UAT | Power BI Workspace | Business acceptance testing |
| PROD | Power BI Workspace | Production reporting |
| Governance | GitHub Branch Protection | Code review and approvals |

---

## 4. Repository Structure

Recommended repository organization:

```text
powerbi-cicd/
│
├── reports/
│   │
│   ├── sales/
│   │   ├── SalesAnalytics.pbip
│   │   ├── SalesAnalytics.Report/
│   │   └── SalesAnalytics.SemanticModel/
│   │
│   ├── manufacturing/
│   │   ├── ManufacturingAnalytics.pbip
│   │   ├── ManufacturingAnalytics.Report/
│   │   └── ManufacturingAnalytics.SemanticModel/
│   │
│   └── finance/
│       ├── FinanceAnalytics.pbip
│       ├── FinanceAnalytics.Report/
│       └── FinanceAnalytics.SemanticModel/
│
├── deployment/
│   ├── deploy.py
│   └── config/
│       ├── dev.json
│       ├── uat.json
│       └── prod.json
│
├── tests/
│   ├── validate_pbip.py
│   └── validate_model.py
│
├── .github/
│   └── workflows/
│       ├── ci.yml
│       └── cd.yml
│
├── .gitignore
│
└── README.md
```

**Note:** This is a proposed repository structure. Deployment scripts, validation scripts, and workflows must be implemented and tested before the repository is operational.

---

## 5. Branching Strategy

The repository follows a feature-branch development model.

| Branch | Purpose | Deployment |
|--------|---------|------------|
| `feature/*` | Individual development | No automatic shared deployment |
| `main` | Approved source code | DEV |
| Release revision | Approved commit or release tag | UAT and PROD |

### Development Workflow

```mermaid
gitGraph
    commit id: "Initial Version"
    branch feature/sales-report
    checkout feature/sales-report
    commit id: "Develop Report"
    commit id: "Update Semantic Model"
    checkout main
    merge feature/sales-report id: "Approved PR"
    commit id: "Deploy to DEV"
    commit id: "Release Candidate"
    commit id: "Deploy to PROD"
```

### Branch Protection

The `main` branch should enforce:

- Pull requests for all changes.
- At least one reviewer approval.
- Successful CI validation.
- No direct commits.
- Resolution of review comments.
- Restricted permissions for merging.

---

## 6. Continuous Integration (CI)

### Trigger

CI runs when:

- A pull request is created.
- A pull request is updated.
- Changes are pushed to designated development branches.

### Validation Activities

| Validation | Description |
|------------|-------------|
| Project Structure | Verify PBIP project structure |
| File Validation | Validate supported project definitions |
| Semantic Model | Check model definitions and metadata |
| Naming Standards | Validate naming conventions |
| Security Checks | Detect accidentally committed credentials |
| Quality Checks | Run configured model and report quality rules |

### Expected Outcome

Only changes passing the required automated checks and code review can be merged into `main`.

**Important:** These checks require appropriate validation scripts or tools. GitHub Actions does not automatically validate Power BI semantic models or report behavior.

---

## 7. Continuous Deployment (CD)

### Deployment Stages

#### Stage 1: DEV

**Trigger:** Successful merge to `main`.

Activities:

1. Authenticate with Microsoft Entra ID.
2. Identify the approved repository revision.
3. Load DEV environment configuration.
4. Deploy PBIP artifacts using `fabric-cicd`.
5. Validate deployed reports and semantic models.
6. Record deployment results.

#### Stage 2: UAT

**Trigger:** Successful DEV validation and required approval



# Inventory reorder exceptions

[Download the GitHub Projects field guide for data teams (PDF)](./docs/GitHub_Projects_Field_Guide_for_Data_Teams.pdf?raw=true)

A buyer needs a morning list of warehouse items below their reorder point. Follow a five-unit shortage from source data to the analyst’s list, the release gate and the support runbook.

[Open the GitHub Project](https://github.com/users/Huzefaaa2/projects/4) · [Open the roadmap](https://github.com/users/Huzefaaa2/projects/4/views/4) · [Read the team playbook](docs/project-playbook.md) · [Open the reusable Wiki](https://github.com/Huzefaaa2/inventory-reorder-project-example/wiki)

[Explore the SQL walkthrough](sql/README.md) to trace eligible inbound orders into a ranked buyer shortlist and a warehouse summary. Each SQL folder has its own guide.

[Open the **Inventory Reorder Power BI example**](powerbi/README.md) to refresh the editable report with fictional CSVs, then [check the expected results](powerbi/tests/README.md).

## Follow one delivery thread

| Work item | What to look for |
| --- | --- |
| [#1 · Give buyers a morning list of items to replenish](https://github.com/Huzefaaa2/inventory-reorder-project-example/issues/1) | Intake · Replenishment buyer |
| [#2 · Cut the morning replenishment review from 30 minutes to 10](https://github.com/Huzefaaa2/inventory-reorder-project-example/issues/2) | Objective · Supply planning sponsor |
| [#3 · Agree the stock decision and design](https://github.com/Huzefaaa2/inventory-reorder-project-example/issues/3) | Epic · Analytics lead |
| [#4 · Gather buyer and warehouse requirements and scope](https://github.com/Huzefaaa2/inventory-reorder-project-example/issues/4) | Story · Data analyst |
| [#5 · Review the solution vision with five roles](https://github.com/Huzefaaa2/inventory-reorder-project-example/issues/5) | Story · Solution architect |
| [#6 · Design the warehouse-SKU snapshot and source contracts](https://github.com/Huzefaaa2/inventory-reorder-project-example/issues/6) | Story · Data engineer |
| [#7 · Specify exception logic and operating targets](https://github.com/Huzefaaa2/inventory-reorder-project-example/issues/7) | Story · Data analyst + data engineer |
| [#8 · Build the daily reorder list](https://github.com/Huzefaaa2/inventory-reorder-project-example/issues/8) | Epic · Engineering lead |
| [#9 · Build a replayable inventory and inbound snapshot](https://github.com/Huzefaaa2/inventory-reorder-project-example/issues/9) | Story · Data engineer |
| [#10 · Test the inclusive two-day inbound window](https://github.com/Huzefaaa2/inventory-reorder-project-example/issues/10) | Task · Data engineer |
| [#11 · Give buyers a ranked shortlist with an explanation](https://github.com/Huzefaaa2/inventory-reorder-project-example/issues/11) | Story · Data analyst |
| [#12 · Reconcile the shortlist against a buyer’s manual sample](https://github.com/Huzefaaa2/inventory-reorder-project-example/issues/12) | Task · Data analyst |
| [#13 · Release the pilot and support the buying desk](https://github.com/Huzefaaa2/inventory-reorder-project-example/issues/13) | Epic · Service owner |
| [#14 · Validate release, fallback and buyer handover](https://github.com/Huzefaaa2/inventory-reorder-project-example/issues/14) | Story · Buyer + release owner |
| [#15 · Rehearse recovery when purchasing misses its feed](https://github.com/Huzefaaa2/inventory-reorder-project-example/issues/15) | Task · Support engineer |
| [#16 · Add supplier lead time to reorder prioritisation](https://github.com/Huzefaaa2/inventory-reorder-project-example/issues/16) | Feature request · Buyer lead |
| [#17 · Measure the first ten buying reviews](https://github.com/Huzefaaa2/inventory-reorder-project-example/issues/17) | Task · Data analyst + sponsor |

## Try the acceptance test

Run `python3 examples/check_fixture.py` locally. It uses in-memory SQLite and Python’s standard library. Expected shortages are SKU C (13 units) and SKU A (5 units). SKU B equals its reorder point and is excluded. All business data, schedules and sign-offs described as samples are fictional. A completed training task can demonstrate a test without claiming a production release.

## Reuse the documentation

Each design or delivery story links to a Wiki page containing a blank record and a worked example. Copy the blank record into a new page, replace the assumptions, and link it to the new story. The [source Markdown](docs/wiki) is also versioned here. The public Wiki and issues are available to readers; board access is managed separately.
