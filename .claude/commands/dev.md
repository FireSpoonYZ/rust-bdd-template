# Start Development Cycle

Begin TDD Implementation based on Requirements and Test Strategy for: $ARGUMENTS

## Context:
- Input: [slug] in $ARGUMENTS
- Target: Implement feature passing all tests (Unit & Integration)
- Style: Strict TDD (Red-Green-Refactor)
- Pre-requisites: Completed `requirements/[slug]` and generated Integration Tests from Phase 2.

## Full Workflow:

### Phase 1: Global Context & Setup
1. Extract slug from $ARGUMENTS.
2. Locate requirements folder: `requirements/[slug]`.
3. Load Context:
   - Read `metadata.json` (Verify state is `test_complete`).
   - Read `06-requirements-spec.md` (The "What").
   - Read `09-test-scenarios.feature` (The "Behavior").
   - Read the target Integration Test file path from `metadata.json` (The "Goal").
4. Update `metadata.json` phase to "development".
5. **Codebase Analysis:**
   - Analyze project structure to determine where new source files belong.
   - check for existing utils/types that can be reused to avoid duplication.

### Phase 2: Modular Technical Design
6. Create `requirements/[slug]/12-technical-design.md`.
   - Based on the Requirements and Test Scenarios, design the internal architecture.
   - **Constraints:** Follow SOLID principles. High cohesion, low coupling.
   - **Content must include:**
     - List of new files/classes to be created.
     - Interface definitions (signatures, types).
     - Data flow diagrams (text-based).
     - Dependency graph (what imports what).
7. **Design Confirmation:**
   - Ask 3 high-level questions to confirm the architectural approach before writing code.
   - Record answers in `13-design-confirmation.md`.

### Phase 3: The TDD Micro-Loop (Recursive)
8. For each component defined in `12-technical-design.md`, execute the following loop:

   **3.1 RED (Test First):**
   - Create a *Unit Test* file (distinct from the Phase 2 Integration Test).
   - Notice that for many programming language, Unit Test file path is different from integration test.
   - Write a failing test case for a specific small unit of functionality.
   - Run the test -> Confirm failure.
   - *Documentation:* Log the test case in `requirements/[slug]/14-dev-log.md`.

   **3.2 GREEN (Implementation):**
   - Write the *minimum* amount of code in the source file to make the test pass.
   - Run the unit test.
   - **Self-Healing:** If test fails, read the error log, analyze the source, fix, and retry (Max 3 attempts).

   **3.3 REFACTOR (Cleanup):**
   - Once green, analyze the code.
   - Apply DRY (Don't Repeat Yourself).
   - Rename variables for clarity.
   - Ensure no breaking changes (Run tests again).

   **3.4 REVIEW (User Approval):**
   - Present the completed cycle to the user:
     - List all files modified in this cycle (test files, source files, documentation)
     - Show test results (all passing)
   - **Wait for user feedback:**
     - **If user requests changes:** Return to **3.1 RED** and start a new cycle with the requested modifications.
     - **If user approves:** 
       - Mark this component as complete in `14-dev-log.md`
       - Move to the next component in the list
       - If all components are complete, proceed to next component, or Phase 4 if all component is finished.
   - **Important:** Do NOT proceed to the next component or phase without explicit user approval.

### Phase 4: Integration Verification
9. Once all components are built and unit tests pass:
   - Run the **Integration Test** generated in Phase 2 (referenced in `metadata.json`).
   - **If Failure:**
     - Analyze the diff between Unit Test expectations and Integration reality.
     - Return to Phase 3.2 to fix the specific component.
   - **If Success:**
     - Mark the feature as "Implemented".

### Phase 5: Final Documentation & Cleanup
10. Update `metadata.json`:
    - Set status to "completed".
    - Record list of created source files.
11. Update `requirements/[slug]/15-implementation-summary.md`:
    - Summary of changes.
    - List of new API endpoints or Public Interfaces.
    - Instructions for running the new tests.

## Question Formats:

### Design Confirmation Questions (Phase 2):
```
## Q1: I propose creating a new service `CalculationService` isolated from the API layer. Is this correct?
**Default if unknown:** Yes (Separation of Concerns)

## Q2: Should I reuse the existing `UserType` definition or create a specific DTO for this feature?
**Default if unknown:** Create DTO (Decouples internal logic from external API)

## Q3: I plan to use Dependency Injection for the database connection to facilitate testing. Agree?
**Default if unknown:** Yes (Standard for TDD)
```

## Metadata Updates:
- Update `metadata.json` with:
  ```json
  "devStatus": {
      "phase": "design|tdd_loop|integration|complete",
      "components": [
          { "name": "CalculatorService", "status": "tested" },
          { "name": "InputParser", "status": "pending" }
      ],
      "finalIntegrationResult": "pass|fail"
  }
  ```

## Phase Transitions:
- Start: "Design Phase: Blueprinting the solution..."
- Loop: "TDD Cycle: implementing [Component Name]..."
- End: "Development Complete. Integration tests passed. Ready for Review."


**Core Instruction to Agent:**
DO NOT skip the "Red" phase. You must generate the unit test code AND verify it fails before generating the implementation code.
DO NOT modify the Phase 2 Integration Test; that is your "Definition of Done" contract.
