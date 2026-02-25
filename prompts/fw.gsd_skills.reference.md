# GSD (Get Shit Done) Framework Reference

GSD is a milestone-driven project execution framework optimized for solo agentic development. It provides structured project planning, phase-based execution with wave-based parallelization, goal-backward verification, and persistent debugging across context resets.

## Core Philosophy

- **Solo developer + AI workflow**: One person (the user) as visionary, one AI (Claude) as builder
- **Plans are prompts**: PLAN.md files ARE the execution prompts, not documents that become prompts
- **Ship fast**: Plan -> Execute -> Ship -> Learn -> Repeat. No enterprise process overhead
- **Goal-backward verification**: Start from desired outcome, derive what must be true, verify it exists
- **Context budget management**: Plans target 50% context usage with 2-3 tasks max for consistent quality

## Project Structure

```
.planning/
  PROJECT.md            # Project vision and requirements
  ROADMAP.md            # Phase breakdown with requirement mapping
  STATE.md              # Living project memory and context
  REQUIREMENTS.md       # Scoped requirements with REQ-IDs
  config.json           # Workflow preferences and model profile
  research/             # Domain research (STACK, FEATURES, ARCHITECTURE, PITFALLS, SUMMARY)
  codebase/             # Codebase analysis (7 documents)
  phases/               # Phase directories with PLAN.md, SUMMARY.md, VERIFICATION.md
  quick/                # Quick task directories
  todos/                # Captured ideas (pending/ and done/)
  debug/                # Debug sessions (active and resolved/)
  milestones/           # Archived milestone artifacts
```

## Workflow

1. **Initialize**: `new-project` or `new-milestone` (questioning -> research -> requirements -> roadmap)
2. **Discuss**: `discuss-phase` gathers user vision and creates CONTEXT.md
3. **Research**: `research-phase` investigates domain before planning
4. **Plan**: `plan-phase` creates PLAN.md files with task breakdown and wave assignments
5. **Execute**: `execute-phase` runs plans with wave-based parallelization
6. **Verify**: Built-in goal-backward verification after execution
7. **Iterate**: `progress` routes to next action; `verify-work` for UAT

## Key Concepts

### Wave-Based Execution
Plans are assigned to waves based on dependency analysis. Plans in the same wave run in parallel. Waves execute sequentially.

### Goal-Backward Verification
Instead of checking "did tasks complete?", verification asks "does the codebase deliver what the phase promised?" by:
1. Stating the goal (outcome, not task)
2. Deriving observable truths (user perspective)
3. Deriving required artifacts (specific files)
4. Deriving required wiring (connections)
5. Identifying key links (critical connections)

### Model Profiles
Three profiles control which models each agent uses:
- **quality**: Opus everywhere except verification (highest cost)
- **balanced**: Opus for planning, Sonnet for execution/verification (default)
- **budget**: Sonnet for writing, Haiku for research/verification (lowest cost)

### Context Budget
Claude degrades when context usage exceeds 50%. Plans target 2-3 tasks within 50% context for consistent quality throughout execution.

## Agents

- **gsd_planner**: Creates executable phase plans with dependency analysis
- **gsd_project_researcher**: Researches domain ecosystem before roadmap creation
- **gsd_research_synthesizer**: Synthesizes parallel research outputs into SUMMARY.md
- **gsd_roadmapper**: Creates roadmaps mapping requirements to phases
- **gsd_integration_checker**: Verifies cross-phase integration and E2E flows
- **gsd_plan_checker**: Verifies plans will achieve phase goal before execution
- **gsd_codebase_mapper**: Explores codebase and writes structured analysis documents
- **gsd_debugger**: Investigates bugs using scientific method with persistent state
- **gsd_phase_researcher**: Researches phase implementation approach
- **gsd_executor**: Executes plans with atomic commits and deviation handling
- **gsd_verifier**: Verifies phase goal achievement through goal-backward analysis

## Commands

### Project Lifecycle
- `help` - Show command reference
- `new_project` - Initialize project (questioning -> research -> requirements -> roadmap)
- `new_milestone` - Start new milestone cycle
- `complete_milestone` - Archive milestone and prepare for next
- `map_codebase` - Analyze existing codebase with parallel mapper agents

### Phase Management
- `discuss_phase` - Gather user vision before planning
- `research_phase` - Research phase implementation approach
- `list_phase_assumptions` - Surface Claude's assumptions before planning
- `plan_phase` - Create detailed execution plans with verification loop
- `execute_phase` - Execute all plans with wave-based parallelization
- `add_phase` - Add phase to end of milestone
- `insert_phase` - Insert urgent work as decimal phase
- `remove_phase` - Remove future phase and renumber

### Progress and Session
- `progress` - Check status and route to next action
- `pause_work` - Create context handoff for session breaks
- `resume_work` - Resume from previous session

### Quality
- `verify_work` - Conversational UAT testing
- `audit_milestone` - Audit milestone against original intent
- `plan_milestone_gaps` - Create phases to close audit gaps
- `debug` - Systematic debugging with persistent state

### Utility
- `quick` - Execute ad-hoc tasks with GSD guarantees
- `add_todo` - Capture ideas as structured todos
- `check_todos` - Review and act on pending todos
- `settings` - Configure workflow toggles and model profile
- `set_profile` - Quick switch model profile
- `update` - Update GSD to latest version
- `whats_new` - See changes since installed version
