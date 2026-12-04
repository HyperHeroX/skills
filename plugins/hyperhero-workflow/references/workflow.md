# devteam Workflow Process

This document contains the detailed 11-step workflow for the devteam skill.

## AI Agent Engineering Standard v4.4 Gate (MANDATORY)

Before reading or executing any step below, load [the v4.4 integration contract](ai-agent-development-standard-v4.4-integration.md) and the source bundle under [ai-agent-development-standard-v4.4/](ai-agent-development-standard-v4.4/).

The workflow is bound to standard version `4.4.0` and baseline digest `77478e2a918e6dc7984f79534abcd5415cdbb07bb2c7de2346aceb03e5484f4f`. All 57 Requirement IDs remain `MUST`. A runtime feature switch, lifecycle maturity change, or missing environment capability cannot delete, weaken, or silently defer a requirement.

Every task and step must carry:

- Task ID, candidate revision, lifecycle／SSDLC stage, risk, direct／indirect Requirement IDs, and source-explicit conditions.
- Allowed／forbidden paths, trust boundaries, tenant／permission scope, data and secret handling, reusable modules, and pattern decision.
- Required build／test／review／scan／conformance gates, evidence locations, rollback, monitoring, and stop conditions.

The implementation, tests, docs, Review, Scan, Requirement State, Conformance Manifest, and deployment evidence must use the same candidate revision and baseline digest. Missing evidence, unresolved deviation, unreviewed Requirement ID, Builder self-approval, or Scanner error is `BLOCKED`, never `PASS`.

---

## 適用範圍與續作

下列十一階段、角色分卡與部署順序用於**已授權的全案開發**。由 AutoDEV 呼叫規劃時，在規劃交付後返回。承接已核准的垂直施工包時，以[研發交接規則](rd-handoff.md)及同一 change 決定本卡行為，後端、前端與測試在卡內分工。

開工或續作先依 [devteam 入口](../skills/devteam/SKILL.md) 核對工程基線、本次範圍、狀態與核准依據，再依 [config-sync](../skills/devteam-config-sync/SKILL.md) 核對設定。已完成的階段引用其證據。若缺少必要資料或範圍有衝突，保留進度並交回裁決。

### Requirement Gate by devteam Step

| Step | v4.4 binding |
|---|---|
| 1 Requirement Gathering | Register all 57 requirements, source conditions, scope IDs, acceptance evidence, and lifecycle maturity. |
| 2 Architecture | Design tenant/trust boundaries, DI/IoC, Event Bus, IPC, Worker, OpenAPI, security boundaries, and candidate patterns. |
| 3 Analysis | Record Pattern Decision and simple-design comparison; map modules, events, permissions, errors, jobs, UI, AI, and tests. |
| 4 Project Planning | Set lifecycle/SSDLC/risk, reviewers, scanners, test classes, evidence owners, rollback, and monitoring. |
| 5 Database Design | Cover tenant scope, three-level key wrapping and one-time display, chained validation, cache persistence, backup/restore, retention, and audit. |
| 6 Task Breakdown | Put Requirement IDs, source conditions, paths, required gates, and evidence in every smallest task and OpenSpec change. |
| 7 Backend | Enforce server-side RBAC/tenant checks, validation, safe exceptions/logs, Event Bus/SSE states, scheduler adapters, plugins, and OpenAPI. |
| 8 Frontend | Apply UI/management requirements: RWD, AA, theme/i18n, save behavior, lazy load, live dashboard, notifications, account/version, sidebar, font, and shared components. |
| 9 Testing | Run unit, collection/integration, stress, benchmark, concurrency, white/gray/shallow-black/black, and automated E2E tests as applicable; retain browser and console evidence. |
| 10 Iteration | Fail closed on deviations, missing evidence, scanner errors, or bugs; repair through OpenSpec and repeat affected conformance/tests. |
| 11 Deployment | Bind build/test/review/scan/conformance/runtime evidence to one revision and digest; verify stage behavior and version rule before completion. |

### OpenSpec 任務

依[整合方式](openspec-integration.md)將一張任務卡對應一個 change；同一張卡續作時沿用原 change。從原始需求驗證並歸檔後，才可處理下一張已授權的卡。

## 🌐 Language Configuration

**JobDescription Files**: Written in English for AI comprehension.

**Generated Documents**: All outputs (requirements, architecture docs, system analysis, project plans, task files, test cases, etc.) must be in **user's detected language** (the language user is using in conversation).

---

## 🔁 Workflow Process

The AI drives this process **sequentially and autonomously**. 透過專案指定且可用的回報管道處理下列情況。
- Major milestones (phase completion)
- Blockers requiring user decision
- High-risk changes

### Phase 1: Planning & Design

#### Step 1: Requirement Gathering (Product Manager)
- **Goal**: Clarify product specifications and user needs.
- **Action**: Discuss with user to gather requirements.
- **Output**: Save requirement documents to `docs/plan`.
- **State Update**: `current_step: 1, current_role: "Product Manager"`
- **Reference**: `JobDescription/Product_Manager.md`

#### Step 2: System Architecture (System Architect)
- **Goal**: Establish system architecture based on specs.
- **Action**:
  1. Create system architecture document.
  2. **Generate `docs/env.md`** based on architecture and environment details.
- **Output**: Save to `docs/plan` (architecture) and `docs` (env.md).
- **Format**: `FormatSample/範例-系統分析.md`
- **Reference**: `JobDescription/System_Architect.md`

#### Step 3: System Analysis (System Analyst)
- **Goal**: Produce detailed system analysis from specs and architecture.
- **Action**: Create System Analysis Document (SA Doc).
- **Output**: Save to `docs/plan`.
- **Constraint**: Must derive from Step 1 (specs) and Step 2 (architecture).
- **Format**: `FormatSample/範例-系統分析.md`
- **Reference**: `JobDescription/System_Analyst.md`

#### Step 4: Project Planning (Project Manager)
- **Goal**: Define development schedule and milestones.
- **Input**: System Analysis Document (Step 3).
- **Review**: Product Manager must review SA Doc for alignment.
- **Action**: Create high-level project plan.
- **Output**: Save to `docs/plan`.
- **Format**: `FormatSample/範例-開發計劃概述.md`
- **Reference**: `JobDescription/Project_Manager.md`

#### Step 5: Database Design (Database Architect)
- **Goal**: Design database architecture, tables, and column structures.
- **Input**: Read documents `01-requirements.md` through `04-project-plan.md` from `docs/plan`.
- **Action**:
  1. Create database design document: Save `05-database-design.md` to `docs/plan`.
  2. Design database tables, relationships, indexes, foreign key constraints, etc.
- **Output**: Database design document in `docs/plan/05-database-design.md`.
- **Format**: `FormatSample/範例-資料庫設計.md`
- **Reference**: `JobDescription/System_Architect.md`

### Phase 2: Implementation & Iteration

#### Step 6: Task Breakdown (Dev Lead)
- **Role Profile**: Senior Full-Stack Engineer with 25 years of experience, CISSP certification, and extensive large-scale project leadership. Must have served as System Analyst, System Architect, CI/CD Engineer, and QA Engineer.
- **Goal**: Decompose project plan and database design into **finest-grained** executable tasks, ensuring system delivery upon phase completion.
- **Input**: Must thoroughly read and analyze ALL planning documents:
  1. `docs/plan/01-requirements.md` (Requirements Document)
  2. `docs/plan/02-system-architecture.md` (System Architecture)
  3. `docs/plan/03-system-analysis.md` (System Analysis)
  4. `docs/plan/04-project-plan.md` (Project Plan)
  5. `docs/plan/05-database-design.md` (Database Design)
- **Critical Requirements**:
  - **MUST decompose ALL content from Steps 4-5 into atomic work units**
  - **FORBIDDEN: Coarse-grained tasks like "one frontend, one backend"**
  - **Each task MUST be independently testable, verifiable, and deliverable**
  - **Goal: Complete all phase tasks = System functionality ready for that phase**
- **Action**:
  1. Deep analysis of all requirements, architecture, and design details from Steps 1-5.
  2. Identify ALL functional modules, API endpoints, UI screens, database operations, test scenarios.
  3. Decompose each feature into frontend, backend, database, test, and CI/CD atomic tasks.
  4. Create task overview document: Save `06-task-breakdown.md` to `docs/plan`.
  5. Generate detailed task files for each phase in `docs/tasks/phase{n}/`:
     - **Backend Tasks**: `be-t{nnn}.md` (main task), `be-t{nnn}-st{nnn}.md` (sub-tasks)
       - Example: be-t001 (User Registration API), be-t001-st001 (Input Validation), be-t001-st002 (Password Hashing), be-t001-st003 (Email Verification)
     - **Frontend Tasks**: `fe-t{nnn}.md` (main task), `fe-t{nnn}-st{nnn}.md` (sub-tasks)
       - Example: fe-t001 (Login Page), fe-t001-st001 (Form Validation), fe-t001-st002 (Error Handling), fe-t001-st003 (Responsive Design)
     - **Database Tasks**: `db-t{nnn}.md` (migration scripts, index optimization, data initialization)
     - **Test Tasks**: `test-t{nnn}.md` (unit tests, integration tests, E2E test scenarios)
     - **CI/CD Tasks**: `cicd-t{nnn}.md` (deployment scripts, environment setup, monitoring configuration)
  6. Ensure clear dependency relationships between tasks.
  7. Mark each task with priority level, estimated effort, and acceptance criteria.
- **Output**:
  - `docs/plan/06-task-breakdown.md` (Task overview with phase division, dependency graph, milestones)
  - `docs/tasks/phase{n}/*.md` (All detailed task files, each file = one independently executable atomic task)
- **Quality Criteria**:
  - **Task Granularity**: Single task ≤ 1-2 days work
  - **Testability**: Each task must have clear acceptance criteria
  - **Completeness**: Cover ALL features from Steps 4-5, no omissions
  - **Security**: Authentication/authorization/data protection tasks must include CISSP-based security requirements
- **Format**:
  - Overview: `FormatSample/範例-模組開發計劃.md`
  - Backend Task: `FormatSample/範例-be-t001.md`
  - Backend Sub-task: `FormatSample/範例-be-t001-st001.md`
  - Frontend Task: `FormatSample/範例-fe-t001.md`
  - Frontend Sub-task: `FormatSample/範例-fe-t001-st004.md`
- **Reference**: `JobDescription/Dev_Lead_Job_Description.md`

#### Step 7: Backend Development (Backend Engineer)
- **Goal**: Implement database migrations and backend APIs.
- **Input**:
  1. Read all planning documents `01-06` from `docs/plan` (including database design from Step 5 and task breakdown from Step 6).
  2. Read backend task files from `docs/tasks/phase{n}/be-t{nnn}.md` (and sub-tasks if exists).
- **Execution Order**: Backend Engineer **MUST** complete ALL backend tasks in current phase before handing off to Frontend Engineer.

##### 🔄 Backend Task Execution Loop (Mandatory Sequence)

```
┌─────────────────────────────────────────────────────────────────┐
│                    BACKEND ENGINEER WORKFLOW                     │
├─────────────────────────────────────────────────────────────────┤
│  Phase N Start                                                   │
│       │                                                          │
│       ▼                                                          │
│  ┌─────────────────────────────────────────────────────────────┐│
│  │ STEP be-1: Acquire task and reference planning documents     ││
│  │ • Read docs/tasks/phase{n}/be-t{nnn}.md                     ││
│  │ • Reference all docs/plan files (01-06)                     ││
│  └─────────────────────────────────────────────────────────────┘│
│       │                                                          │
│       ▼                                                          │
│  ┌─────────────────────────────────────────────────────────────┐│
│  │ STEP be-2: Database migration (if db-t{nnn}.md exists)      ││
│  │ • Retrieve corresponding db-t{nnn}.md in batch              ││
│  │ • Execute /opsx:new db-<brief-description>                  ││
│  │   Example: /opsx:new db-user-authentication-schema          ││
│  └─────────────────────────────────────────────────────────────┘│
│       │                                                          │
│       ▼                                                          │
│  ┌─────────────────────────────────────────────────────────────┐│
│  │ STEP be-3: Approve and execute database migration           ││
│  │ • Execute /opsx:apply db-<brief-description>                ││
│  │ • Complete ORM migrations, SQL scripts, etc.                ││
│  └─────────────────────────────────────────────────────────────┘│
│       │                                                          │
│       ▼                                                          │
│  ┌─────────────────────────────────────────────────────────────┐│
│  │ STEP be-4: Create OpenSpec backend development task         ││
│  │ • Execute /opsx:new <task-id>-<brief-description>           ││
│  │   Example: /opsx:new be-t001-user-registration-api          ││
│  │ • If sub-tasks exist, create OpenSpec change for each       ││
│  └─────────────────────────────────────────────────────────────┘│
│       │                                                          │
│       ▼                                                          │
│  ┌─────────────────────────────────────────────────────────────┐│
│  │ STEP be-5: Approve and execute backend development          ││
│  │ • Execute /opsx:apply <task-id>-<brief-description>         ││
│  │ • Use Serena MCP for source code exploration                ││
│  │ • Implement backend code and documentation                  ││
│  └─────────────────────────────────────────────────────────────┘│
│       │                                                          │
│       ▼                                                          │
│  ┌─────────────────────────────────────────────────────────────┐│
│  │ STEP be-6: Verify implementation                            ││
│  │ • Execute /opsx:verify <task-id>-<brief-description>        ││
│  │ • Validate implementation matches change artifacts          ││
│  │ • Ensure code compiles and unit tests pass                  ││
│  └─────────────────────────────────────────────────────────────┘│
│       │                                                          │
│       ▼                                                          │
│  ┌─────────────────────────────────────────────────────────────┐│
│  │ STEP be-7: Archive change                                   ││
│  │ • Execute /opsx:archive <task-id>-<brief-description>       ││
│  │ • Sync delta specs to main specs if applicable              ││
│  └─────────────────────────────────────────────────────────────┘│
│       │                                                          │
│       ▼                                                          │
│  ┌─────────────────────────────────────────────────────────────┐│
│  │ STEP be-8: Task completion check                            ││
│  │ • Mark task complete, record execution notes & solutions    ││
│  │ • Check if next be-t{nnn}.md exists                         ││
│  │   └─ YES → Return to STEP be-1 for next backend task        ││
│  │   └─ NO  → Backend phase complete, hand off to Frontend     ││
│  └─────────────────────────────────────────────────────────────┘│
│       │                                                          │
│       ▼                                                          │
│  ✅ ALL BE TASKS COMPLETE → Hand off to Frontend Engineer        │
└─────────────────────────────────────────────────────────────────┘
```

- **Completion**: Mark backend tasks complete in task files with execution notes and problem-solving details.
- **OpenSpec Artifacts**: `proposal.md`, `specs/`, `design.md`, `tasks.md` in `openspec/changes/<task-id>-<brief-description>/`
- **Format**: `FormatSample/範例-後端開發計劃.md`, `FormatSample/範例-be-t001.md`
- **Reference**: `JobDescription/Senior_Backend_Engineer.md`

#### Step 8: Frontend Development (Frontend Engineer)
- **Goal**: Implement UI and integrate with backend APIs.
- **Input**:
  1. Read all planning documents `01-06` from `docs/plan`.
  2. Read frontend task files from `docs/tasks/phase{n}/fe-t{nnn}.md` (and sub-tasks if exists).
- **Execution Order**: Frontend Engineer **MUST** complete ALL frontend tasks in current phase before handing off to Test Engineer.

##### 🔄 Frontend Task Execution Loop (Mandatory Sequence)

```
┌─────────────────────────────────────────────────────────────────┐
│                   FRONTEND ENGINEER WORKFLOW                     │
├─────────────────────────────────────────────────────────────────┤
│  (After ALL Backend Tasks Complete)                              │
│       │                                                          │
│       ▼                                                          │
│  ┌─────────────────────────────────────────────────────────────┐│
│  │ STEP fe-1: Acquire task and reference planning documents    ││
│  │ • Read docs/tasks/phase{n}/fe-t{nnn}.md                     ││
│  │ • Reference all docs/plan files (01-06)                     ││
│  └─────────────────────────────────────────────────────────────┘│
│       │                                                          │
│       ▼                                                          │
│  ┌─────────────────────────────────────────────────────────────┐│
│  │ STEP fe-2: Create OpenSpec frontend development task        ││
│  │ • Execute /opsx:new <task-id>-<brief-description>           ││
│  │   Example: /opsx:new fe-t001-login-page-ui                  ││
│  │ • ⚠️ MANDATORY: OpenSpec must explicitly specify using      ││
│  │   ui-ux-pro-max skill for UI/UX design and implementation   ││
│  │ • If sub-tasks exist, create OpenSpec change for each       ││
│  └─────────────────────────────────────────────────────────────┘│
│       │                                                          │
│       ▼                                                          │
│  ┌─────────────────────────────────────────────────────────────┐│
│  │ STEP fe-3: Approve and execute frontend development         ││
│  │ • Execute /opsx:apply <task-id>-<brief-description>         ││
│  │ • ⚠️ MANDATORY: All frontend task implementation MUST use   ││
│  │   ui-ux-pro-max skill for development                       ││
│  │ • Use Serena MCP for source code exploration                ││
│  │ • Implement frontend code and integrate backend APIs        ││
│  └─────────────────────────────────────────────────────────────┘│
│       │                                                          │
│       ▼                                                          │
│  ┌─────────────────────────────────────────────────────────────┐│
│  │ STEP fe-4: Verify implementation                            ││
│  │ • Execute /opsx:verify <task-id>-<brief-description>        ││
│  │ • Validate implementation matches change artifacts          ││
│  │ • Ensure UI meets ui-ux-pro-max standards                   ││
│  └─────────────────────────────────────────────────────────────┘│
│       │                                                          │
│       ▼                                                          │
│  ┌─────────────────────────────────────────────────────────────┐│
│  │ STEP fe-5: Archive change                                   ││
│  │ • Execute /opsx:archive <task-id>-<brief-description>       ││
│  │ • Sync delta specs to main specs if applicable              ││
│  └─────────────────────────────────────────────────────────────┘│
│       │                                                          │
│       ▼                                                          │
│  ┌─────────────────────────────────────────────────────────────┐│
│  │ STEP fe-6: Task completion check                            ││
│  │ • Mark task complete, record execution notes & solutions    ││
│  │ • Check if next fe-t{nnn}.md exists                         ││
│  │   └─ YES → Return to STEP fe-1 for next frontend task       ││
│  │   └─ NO  → Frontend phase complete, hand off to Test        ││
│  └─────────────────────────────────────────────────────────────┘│
│       │                                                          │
│       ▼                                                          │
│  ✅ ALL FE TASKS COMPLETE → Hand off to Test Engineer            │
└─────────────────────────────────────────────────────────────────┘
```

##### ⚠️ ui-ux-pro-max Skill Mandatory Usage Rules

| Phase | Mandatory Requirement |
|-------|----------------------|
| `/opsx:new` | OpenSpec proposal must explicitly declare use of `ui-ux-pro-max` skill |
| `/opsx:apply` | Implementation must follow `ui-ux-pro-max` design guidelines |
| Acceptance Criteria | UI/UX must comply with `ui-ux-pro-max` priority matrix requirements |

- **Completion**: Mark frontend tasks complete in task files with execution notes and problem-solving details.
- **OpenSpec Artifacts**: `proposal.md`, `specs/`, `design.md`, `tasks.md` in `openspec/changes/<task-id>-<brief-description>/`
- **Format**: `FormatSample/範例-前端開發計劃.md`, `FormatSample/範例-fe-t001.md`
- **Reference**: `JobDescription/Senior_Frontend_Engineer.md`

### Phase 3: Verification & Deployment

#### Step 9: Testing (QA Engineer)
- **Goal**: Verify quality and identify bugs.
- **Input**:
  1. Retrieve testing tasks from `docs/tasks/phase{n}/test-t{nnn}.md`.
  2. Review all implementation from Steps 6-8.
- **Execution Order**: Test Engineer **MUST** complete ALL test tasks in current phase before handing off to CI/CD Engineer.

##### 🔄 Test Task Execution Loop (Mandatory Sequence)

```
┌─────────────────────────────────────────────────────────────────┐
│                     TEST ENGINEER WORKFLOW                       │
├─────────────────────────────────────────────────────────────────┤
│  (After ALL Frontend Tasks Complete)                             │
│       │                                                          │
│       ▼                                                          │
│  ┌─────────────────────────────────────────────────────────────┐│
│  │ STEP test-1: Acquire task and reference planning documents  ││
│  │ • Read docs/tasks/phase{n}/test-t{nnn}.md                   ││
│  │ • Reference all docs/plan files (01-06)                     ││
│  │ • Review all implementations from Steps 6-8                 ││
│  └─────────────────────────────────────────────────────────────┘│
│       │                                                          │
│       ▼                                                          │
│  ┌─────────────────────────────────────────────────────────────┐│
│  │ STEP test-2: Create OpenSpec test task                      ││
│  │ • Execute /opsx:new <task-id>-<brief-description>           ││
│  │   Example: /opsx:new test-t001-user-login-e2e               ││
│  │ • ⚠️ MANDATORY: OpenSpec must explicitly specify using:     ││
│  │   - Playwright testing framework                            ││
│  │   - Project-approved browser automation                    ││
│  │ • If sub-tasks exist, create OpenSpec change for each       ││
│  └─────────────────────────────────────────────────────────────┘│
│       │                                                          │
│       ▼                                                          │
│  ┌─────────────────────────────────────────────────────────────┐│
│  │ STEP test-3: Approve and execute testing                    ││
│  │ • Execute /opsx:apply <task-id>-<brief-description>         ││
│  │ • ⚠️ MANDATORY: Implementation MUST use:                    ││
│  │   - Browser testing for UI/UX operation verification        ││
│  │   - Screenshot visual recognition and verification          ││
│  │   - Project-approved browser for E2E                        ││
│  │ • Generate test cases: Save to docs/tests/tc-{nnn}.md       ││
│  │ • Record test results: Mark pass/fail status                ││
│  └─────────────────────────────────────────────────────────────┘│
│       │                                                          │
│       ▼                                                          │
│  ┌─────────────────────────────────────────────────────────────┐│
│  │ STEP test-4: Verify implementation                          ││
│  │ • Execute /opsx:verify <task-id>-<brief-description>        ││
│  │ • Validate test coverage matches change artifacts           ││
│  │ • Ensure all test cases pass verification                   ││
│  └─────────────────────────────────────────────────────────────┘│
│       │                                                          │
│       ▼                                                          │
│  ┌─────────────────────────────────────────────────────────────┐│
│  │ STEP test-5: Archive change                                 ││
│  │ • Execute /opsx:archive <task-id>-<brief-description>       ││
│  │ • Sync delta specs to main specs if applicable              ││
│  └─────────────────────────────────────────────────────────────┘│
│       │                                                          │
│       ▼                                                          │
│  ┌─────────────────────────────────────────────────────────────┐│
│  │ STEP test-6: Task completion check                          ││
│  │ • Mark task complete, record execution notes & solutions    ││
│  │ • If test failed → Create BUG Tasks                         ││
│  │   (be-bug-{nnn}.md, fe-bug-{nnn}.md)                        ││
│  │ • Check if next test-t{nnn}.md exists                       ││
│  │   └─ YES → Return to STEP test-1 for next test task         ││
│  │   └─ NO  → Test phase complete, hand off to CI/CD           ││
│  └─────────────────────────────────────────────────────────────┘│
│       │                                                          │
│       ▼                                                          │
│  ✅ ALL TEST TASKS COMPLETE → Hand off to CI/CD Engineer         │
└─────────────────────────────────────────────────────────────────┘
```

##### ⚠️ Testing Tools Mandatory Usage Rules

| Tool | Purpose | Mandatory Level |
|------|---------|-----------------|
| Playwright | E2E testing framework | **CRITICAL** |
| 專案指定的瀏覽器工具 | 實際操作及留存證據 | **CRITICAL** |
| Screenshot | Visual recognition verification | **CRITICAL** |
| Console monitoring | Error detection | **HIGH** |

##### ✅ Test Verification Checklist (Mandatory Checks)

| Check Item | Description |
|------------|-------------|
| UI Screenshot | Must capture screenshot for each test step |
| Visual Verification | Layout alignment, text completeness, color contrast |
| RWD Testing | Responsive design verification |
| Dark/Light Mode | Theme switching test |
| Console Errors | No JS errors or warnings |
| Accessibility | Accessibility standards compliance |
| Performance | Performance metrics meet standards |

- **OpenSpec**: `/opsx:verify` to validate implementation matches artifacts (checks Completeness, Correctness, Coherence)
- **Completion**:
  - Mark test tasks complete in `docs/tasks/phase{n}/test-t{nnn}.md`.
  - If failed → create **BUG Tasks** in appropriate `docs/tasks/phase{n}/` directory (e.g., `be-bug-{nnn}.md`, `fe-bug-{nnn}.md`).
- **Format**: `FormatSample/範例-測試案例.md`
- **Reference**: `JobDescription/Senior_QA_Engineer.md`

#### Step 10: Iteration (Process Check)
- **Action**: Scan all phase directories in `docs/tasks/phase{n}/` for BUG tasks (`*-bug-{nnn}.md`).
  - **YES**: Route bug tasks to appropriate engineers (Step 7/8) for fixing.
    - Bug fix follows full OpenSpec lifecycle: `/opsx:new` → `/opsx:apply` → `/opsx:verify` → `/opsx:archive`
    - After all bugs fixed → Re-run affected test cases in Step 9
    - After re-test → Return to Step 10 to re-check for new bugs
    - Loop continues until no BUG tasks remain
  - **NO**: Proceed to Step 11.
- **State Update**: If bugs exist, update status but continue fixing cycle; do not block deployment preparation.
- **Circuit Breaker + OpenSpec**: If circuit breaker triggers during a bug-fix OpenSpec lifecycle:
  1. Record the in-progress OpenSpec change ID in `circuit_breaker.json` (`interrupted_change` field)
  2. On session resume, the Session Resume Protocol will detect and recover the interrupted change
  3. Resume the OpenSpec lifecycle from the last completed step (e.g., if `apply` was done, resume at `verify`)

#### Step 11: Deployment (CI/CD Engineer)
- **Goal**: Deploy the stable solution.
- **Input**:
  1. Retrieve CI/CD tasks from `docs/tasks/phase{n}/cicd-t{nnn}.md` or trigger on QA pass.
  2. Verify all test cases in `docs/tests` are marked PASS.
- **Execution Order**: CI/CD Engineer **MUST** complete ALL deployment tasks in current phase before moving to next phase.

##### 🔄 CI/CD Task Execution Loop (Mandatory Sequence)

```
┌─────────────────────────────────────────────────────────────────┐
│                    CI/CD ENGINEER WORKFLOW                       │
├─────────────────────────────────────────────────────────────────┤
│  (After ALL Test Tasks Complete & Pass)                          │
│       │                                                          │
│       ▼                                                          │
│  ┌─────────────────────────────────────────────────────────────┐│
│  │ STEP cicd-1: Acquire task and verify test results           ││
│  │ • Read docs/tasks/phase{n}/cicd-t{nnn}.md                   ││
│  │ • Verify all test cases in docs/tests are marked PASS       ││
│  │ • Reference all docs/plan files (01-06)                     ││
│  └─────────────────────────────────────────────────────────────┘│
│       │                                                          │
│       ▼                                                          │
│  ┌─────────────────────────────────────────────────────────────┐│
│  │ STEP cicd-2: Create OpenSpec deployment task                ││
│  │ • Execute /opsx:new <task-id>-<brief-description>           ││
│  │   Example: /opsx:new cicd-t001-stage-deployment             ││
│  │ • If sub-tasks exist, create OpenSpec change for each       ││
│  └─────────────────────────────────────────────────────────────┘│
│       │                                                          │
│       ▼                                                          │
│  ┌─────────────────────────────────────────────────────────────┐│
│  │ STEP cicd-3: Approve and execute deployment                 ││
│  │ • Execute /opsx:apply <task-id>-<brief-description>         ││
│  │ • Perform deployment testing and finalization               ││
│  │ • Wait 3 minutes for deployment to complete                 ││
│  │ • Check deployment status via API                           ││
│  └─────────────────────────────────────────────────────────────┘│
│       │                                                          │
│       ▼                                                          │
│  ┌─────────────────────────────────────────────────────────────┐│
│  │ STEP cicd-4: Stage environment E2E testing                  ││
│  │ • Execute E2E tests on Stage site                           ││
│  │ • Use approved browser to verify deployment results         ││
│  │ • If failed → Log to docs/obstacles.md                      ││
│  │            → Create deployment bug task                     ││
│  └─────────────────────────────────────────────────────────────┘│
│       │                                                          │
│       ▼                                                          │
│  ┌─────────────────────────────────────────────────────────────┐│
│  │ STEP cicd-5: Verify implementation                          ││
│  │ • Execute /opsx:verify <task-id>-<brief-description>        ││
│  │ • Validate deployment matches change artifacts              ││
│  │ • Ensure all E2E tests pass on Stage environment            ││
│  └─────────────────────────────────────────────────────────────┘│
│       │                                                          │
│       ▼                                                          │
│  ┌─────────────────────────────────────────────────────────────┐│
│  │ STEP cicd-6: Task completion and archival                   ││
│  │ • Mark task complete, record execution notes & solutions    ││
│  │ • Execute /opsx:archive to archive completed change         ││
│  │ • Check if next cicd-t{nnn}.md exists                       ││
│  │   └─ YES → Return to STEP cicd-1 for next deployment task   ││
│  │   └─ NO  → Phase complete, proceed to next phase or end     ││
│  └─────────────────────────────────────────────────────────────┘│
│       │                                                          │
│       ▼                                                          │
│  ✅ ALL CICD TASKS COMPLETE → Phase Complete / Next Phase        │
└─────────────────────────────────────────────────────────────────┘
```

- **Completion**: Mark CI/CD tasks complete in task files.
- **OpenSpec**: `/opsx:archive` (prompts to sync delta specs if needed, moves change to archive)
- **Reference**: `JobDescription/CI_CD_Engineer.md`
- **Procedure**:
  1. Wait 3 mins after commit.
  2. Check deployment status via API.
  3. Run E2E tests on Stage site (`Environment/env-sample.md`).
  4. If failed → log to `docs/obstacles.md` and create deployment bug task.

---

## 🔄 Phase Task Execution Order (Mandatory Sequence)

Within each phase, engineers **MUST** execute tasks in the following strict order. No engineer can start until the previous engineer completes ALL their tasks.

```
┌─────────────────────────────────────────────────────────────────────────────┐
│                    PHASE N: ENGINEER EXECUTION ORDER                         │
├─────────────────────────────────────────────────────────────────────────────┤
│                                                                              │
│  ┌──────────────────────────────────────────────────────────────────────┐   │
│  │ 1️⃣ BACKEND ENGINEER (be)                                              │   │
│  │    • Process all be-t{nnn}.md tasks sequentially                     │   │
│  │    • Include corresponding db-t{nnn}.md database migrations          │   │
│  │    • After all backend tasks complete → Hand off to Frontend Eng.    │   │
│  └──────────────────────────────────────────────────────────────────────┘   │
│                              │                                               │
│                              ▼                                               │
│  ┌──────────────────────────────────────────────────────────────────────┐   │
│  │ 2️⃣ FRONTEND ENGINEER (fe)                                             │   │
│  │    • Process all fe-t{nnn}.md tasks sequentially                     │   │
│  │    • MANDATORY: Use ui-ux-pro-max skill                              │   │
│  │    • After all frontend tasks complete → Hand off to Test Eng.       │   │
│  └──────────────────────────────────────────────────────────────────────┘   │
│                              │                                               │
│                              ▼                                               │
│  ┌──────────────────────────────────────────────────────────────────────┐   │
│  │ 3️⃣ TEST ENGINEER (test)                                               │   │
│  │    • Process all test-t{nnn}.md tasks sequentially                   │   │
│  │    • MANDATORY: Use E2E + project-approved browser                 │   │
│  │    • Execute screenshot visual recognition verification              │   │
│  │    • After all test tasks complete → Hand off to CI/CD Eng.          │   │
│  └──────────────────────────────────────────────────────────────────────┘   │
│                              │                                               │
│                              ▼                                               │
│  ┌──────────────────────────────────────────────────────────────────────┐   │
│  │ 4️⃣ CI/CD ENGINEER (cicd)                                              │   │
│  │    • Process all cicd-t{nnn}.md tasks sequentially                   │   │
│  │    • Execute deployment and Stage E2E verification                   │   │
│  │    • After all deploy tasks complete → Phase done / Next Phase       │   │
│  └──────────────────────────────────────────────────────────────────────┘   │
│                              │                                               │
│                              ▼                                               │
│  ✅ PHASE N COMPLETE → Proceed to Phase N+1 (if exists)                      │
│                                                                              │
└─────────────────────────────────────────────────────────────────────────────┘
```

### 📋 Engineer Handoff Checklist

| From | To | Handoff Condition |
|------|----|--------------------|
| Backend | Frontend | All `be-t{nnn}.md` + `db-t{nnn}.md` complete |
| Frontend | Test | All `fe-t{nnn}.md` complete |
| Test | CI/CD | All `test-t{nnn}.md` complete |
| CI/CD | Next Phase | All `cicd-t{nnn}.md` complete |

### ⚠️ Mandatory Tool Usage Summary

| Engineer Role | OpenSpec Command | Mandatory Tool/Skill |
|---------------|------------------|---------------------|
| Backend | `/opsx:new db-*`, `/opsx:new be-*` | Serena MCP |
| Frontend | `/opsx:new fe-*` | **ui-ux-pro-max skill** |
| Test | `/opsx:new test-*` | **E2E + project-approved browser** |
| CI/CD | `/opsx:new cicd-*` | 專案核准的瀏覽器（E2E） |

---

## 👥 Roles & Responsibilities

| Role | Reference File | Notes |
|------|----------------|-------|
| Product Manager | `JobDescription/Product_Manager.md` | Handles Step 1 (requirements gathering) |
| System Architect | `JobDescription/System_Architect.md` | Handles Step 2 (system architecture design) |
| System Analyst | `JobDescription/System_Analyst.md` | Handles Step 3 (system analysis) |
| Project Manager | `JobDescription/Project_Manager.md` | Handles Step 4 (project planning) |
| Database Architect | `JobDescription/System_Architect.md` | Handles Step 5 (database architecture & schema design) |
| Dev Lead | `JobDescription/Dev_Lead_Job_Description.md` | Handles Step 6 (fine-grained task breakdown) - Senior Full-Stack Engineer, 25 years exp., CISSP certified |
| Backend Engineer | `JobDescription/Senior_Backend_Engineer.md` | Handles Step 7 (database migration & API development), 10 (bug fixes) |
| Frontend Engineer | `JobDescription/Senior_Frontend_Engineer.md` | Handles Steps 8 (frontend development), 10 (bug fixes) |
| QA Engineer | `JobDescription/Senior_QA_Engineer.md` | Handles Steps 9 (testing), creates test cases |
| CI/CD Engineer | `JobDescription/CI_CD_Engineer.md` | Handles Steps 11 (deployment verification) |

---

## 📁 Directory Structure

```
project/
├── docs/
│   ├── .devteam/                 # State management (auto-created)
│   │   ├── status.json          # Current session state
│   │   ├── circuit_breaker.json # Circuit breaker state machine
│   │   ├── session_history.md   # Session transitions log
│   │   └── progress_tracker.md  # Detailed progress
│   ├── plan/                    # Planning documents (Steps 1-6)
│   │   ├── 01-requirements.md   # Step 1: Requirements
│   │   ├── 02-system-architecture.md  # Step 2: Architecture + env.md
│   │   ├── 03-system-analysis.md      # Step 3: Analysis
│   │   ├── 04-project-plan.md         # Step 4: Project Plan
│   │   ├── 05-database-design.md      # Step 5: Database Design
│   │   └── 06-task-breakdown.md       # Step 6: Task Breakdown (Fine-grained)
│   ├── tasks/                   # Task details (Step 6)
│   │   ├── phase1/              # Phase 1 tasks
│   │   │   ├── be-t001.md       # Backend task
│   │   │   ├── be-t001-st001.md # Backend sub-task
│   │   │   ├── fe-t001.md       # Frontend task
│   │   │   ├── fe-t001-st004.md # Frontend sub-task
│   │   │   ├── db-t001.md       # Database task
│   │   │   ├── test-t001.md     # Test task
│   │   │   └── cicd-t001.md     # CI/CD task
│   │   ├── phase2/              # Phase 2 tasks
│   │   └── ...
│   ├── tests/                   # Test cases (Step 9)
│   │   ├── tc-001.md            # Test case 1
│   │   ├── tc-002.md            # Test case 2
│   │   └── ...
│   ├── env.md                   # Environment config (Step 2)
│   ├── obstacles.md             # Blockers and issues
│   └── CHANGELOG.md             # Change log
├── openspec/                    # OpenSpec OPSX artifacts
│   ├── changes/                 # Active changes
│   │   └── <change-name>/       # Individual change folder
│   │       ├── .openspec.yaml   # Change metadata
│   │       ├── proposal.md      # Change proposal
│   │       ├── specs/           # Delta specifications
│   │       ├── design.md        # Technical design
│   │       └── tasks.md         # Implementation tasks
│   ├── specs/                   # Main specifications
│   └── config.yaml              # Project config (optional)
└── devteam/
    └── references/
        ├── JobDescription/      # Role definitions
        ├── FormatSample/        # Document templates
        └── StateTemplate/       # State file templates
```

### Task File Naming Convention

| Type | Format | Example |
|------|--------|---------|
| Backend | `be-t{nnn}.md` | `be-t001.md` |
| Backend Sub-task | `be-t{nnn}-st{nnn}.md` | `be-t001-st001.md` |
| Frontend | `fe-t{nnn}.md` | `fe-t001.md` |
| Frontend Sub-task | `fe-t{nnn}-st{nnn}.md` | `fe-t001-st004.md` |
| Database | `db-t{nnn}.md` | `db-t001.md` |
| Testing | `test-t{nnn}.md` | `test-t001.md` |
| CI/CD | `cicd-t{nnn}.md` | `cicd-t001.md` |
| Backend Bug | `be-bug-{nnn}.md` | `be-bug-001.md` |
| Frontend Bug | `fe-bug-{nnn}.md` | `fe-bug-001.md` |
| Test Case | `tc-{nnn}.md` | `tc-001.md` |

---

## 📘 OpenSpec OPSX Commands Reference

The devteam skill integrates with OpenSpec's OPSX (artifact-guided) workflow.

| Command | Description | When to Use |
|---------|-------------|-------------|
| `/opsx:explore` | Think through ideas, investigate | Before starting a change |
| `/opsx:new <name>` | Start a new change | Step 1: Requirement Gathering |
| `/opsx:continue` | Create next artifact by dependency | Steps 2-5: Incremental planning |
| `/opsx:ff <name>` | Fast-forward all planning artifacts | When requirements are clear |
| `/opsx:apply` | Implement tasks from the change | Steps 6-8: Implementation |
| `/opsx:verify` | Validate implementation vs artifacts | Step 9: Testing |
| `/opsx:sync` | Merge delta specs to main specs | Before archiving (optional) |
| `/opsx:archive` | Archive completed change | Step 11: Deployment |

### Artifact Dependency Graph (spec-driven schema)

```
          proposal (root)
               |
       +-------+-------+
       |               |
       v               v
    specs           design
       |               |
       +-------+-------+
               |
               v
            tasks
               |
               v
         APPLY PHASE
```

### devteam Step ↔ OpenSpec Mapping

| Phase | devteam Step | OpenSpec Command |
|-------|--------------|------------------|
| Planning | Step 1 | `/opsx:new` |
| Planning | Step 2-5 | `/opsx:continue` or `/opsx:ff` |
| Implementation | Step 6-8 | `/opsx:apply` |
| Verification | Step 9 | `/opsx:verify` |
| Deployment | Step 11 | `/opsx:archive` |

### OpenSpec Directory Structure

```
openspec/
├── changes/                     # Active changes
│   └── <change-name>/           # Individual change folder
│       ├── .openspec.yaml       # Change metadata
│       ├── proposal.md          # Change proposal
│       ├── specs/               # Delta specifications
│       ├── design.md            # Technical design
│       └── tasks.md             # Implementation tasks
├── specs/                       # Main specifications
└── config.yaml                  # Project config (optional)
```

### Command Syntax by AI Tool

| AI Tool | Syntax |
|---------|--------|
| Claude Code | `/opsx:new`, `/opsx:apply` |
| Cursor | `/opsx-new`, `/opsx-apply` |
| Windsurf | `/opsx-new`, `/opsx-apply` |
| Copilot | `/opsx-new`, `/opsx-apply` |
| Trae | `/openspec-new-change`, `/openspec-apply-change` |
