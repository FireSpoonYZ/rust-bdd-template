# TDD Module Implementation

Implement a specific module using strict Test-Driven Development for: $ARGUMENTS

## Purpose:
Execute the Red-Green-Refactor cycle for a single module defined in the technical design phase. This command implements one module at a time with full unit test coverage and integration verification.

## Input Requirements:
- Arguments: `[slug] [module-name]` (space-separated)
  - `[slug]`: Feature identifier
  - `[module-name]`: Specific module to implement (must match a design doc)
- Pre-requisites:
  - Technical design phase completed (`metadata.json` phase is `design_complete`)
  - Module design exists at `requirements/[slug]/models/[module-name].md`

## Workflow:

### Phase 1: Context Loading & Preparation

1. **Parse Arguments:**
   - Extract `[slug]` and `[module-name]` from $ARGUMENTS
   - Example: `user-auth PasswordValidator` → slug=user-auth, module=PasswordValidator

2. **Load Design Context:**
   - Read `requirements/[slug]/metadata.json`
   - Verify module exists in metadata.modules array
   - Load `requirements/[slug]/models/[module-name].md` (The Blueprint)
   - Load `requirements/[slug]/06-requirements-spec.md` (The Why)
   - Load `requirements/[slug]/09-test-scenarios.feature` (The Behavior)
   - Load integration test path from metadata

3. **Analyze Module Specification:**
   - Extract public interface from design doc
   - Identify dependencies (what to mock)
   - Review testing strategy
   - Note implementation constraints

4. **Update Tracking:**
   - Set module status to `"in_progress"` in metadata.json
   - Create `requirements/[slug]/dev-logs/[module-name]-log.md` for this session

### Phase 2: TDD Micro-Loop (The Core Cycle)

**For Each Component/Function in the Module:**

5. **🔴 RED Phase - Write Failing Test:**
   
   **Step 1: Create/Update Unit Test File**
   - Determine correct test file path for your language/framework
     - Examples:
       - Rust: `tests/unit/[module_name]_test.rs` or `src/[module].rs` (inline)
       - Python: `tests/unit/test_[module_name].py`
       - TypeScript: `src/[module].test.ts` or `tests/unit/[module].test.ts`
       - Go: `[module]_test.go` (same directory)
   - **Important:** Unit test location differs from integration test location
   
   **Step 2: Write ONE Focused Test Case**
   - Test one specific behavior/function
   - Follow AAA pattern: Arrange, Act, Assert
   - Use descriptive test names that explain intent
   - Mock external dependencies per design doc
   
   **Step 3: Run Test & Confirm Failure**
   ```bash
   # Run the specific test file
   [language-specific test command]
   ```
   - Test MUST fail (red)
   - Verify failure message is clear and expected
   
   **Step 4: Document**
   - Log in `dev-logs/[module-name]-log.md`:
     ```markdown
     ## Cycle [N] - [Timestamp]
     ### RED: [Test Name]
     - **Behavior:** [What this test validates]
     - **Test File:** [path]
     - **Status:** ❌ Failed as expected
     - **Failure Message:** [error output]
     ```

6. **🟢 GREEN Phase - Minimal Implementation:**
   
   **Step 1: Write Simplest Code to Pass**
   - Determine correct source file path based on project structure
   - Implement ONLY what's needed for this test
   - No premature optimization
   - No "future-proofing"
   
   **Step 2: Run Test Again**
   ```bash
   [test command]
   ```
   
   **Step 3: Self-Healing Loop (Max 3 Attempts)**
   If test fails:
   - Read error message carefully
   - Analyze source code
   - Fix the specific issue
   - Re-run test
   - If 3 attempts exhausted: STOP and request user guidance
   
   **Step 4: Document Success**
   - Update log:
     ```markdown
     ### GREEN: Implementation
     - **Source File:** [path]
     - **Status:** ✅ Test passing
     - **Code Changes:** [brief description]
     ```

7. **🔵 REFACTOR Phase - Cleanup:**
   
   **Step 1: Analyze Code Quality**
   - Check for duplication (DRY principle)
   - Review variable/function naming
   - Look for opportunities to simplify
   - Ensure SOLID principles are followed
   
   **Step 2: Refactor if Needed**
   - Make improvements WITHOUT changing behavior
   - Keep refactors small and focused
   
   **Step 3: Re-run Tests**
   ```bash
   [test command]
   ```
   - ALL tests must still pass (including previous tests)
   
   **Step 4: Document**
   - Update log:
     ```markdown
     ### REFACTOR: Cleanup
     - **Changes:** [what was improved]
     - **Status:** ✅ All tests still passing
     ```

8. **👤 REVIEW Phase - User Approval Gate:**
   
   **Present to User:**
   ```markdown
   ## TDD Cycle Complete: [Component Name]
   
   ### Files Modified:
   - 📝 Test: [test file path]
   - 💻 Source: [source file path]
   - 📋 Log: [log file path]
   
   ### Test Results:
   ✅ [Test Name 1] - PASS
   ✅ [Test Name 2] - PASS
   [all tests for this component]
   
   ### Code Summary:
   [Brief description of what was implemented]
   
   ### Next Steps:
   - More tests needed for this component? OR
   - Move to next component: [component name]? OR
   - Ready for integration testing?
   ```
   
   **⚠️ CRITICAL: WAIT for User Response**
   
   - **If user requests changes:**
     - Clarify requirements
     - Return to **RED Phase** (step 5) with modifications
     - Start new cycle
   
   - **If user approves:**
     - Mark component as ✅ Complete in log
     - If more components remain in module → Loop to step 5
     - If module complete → Proceed to Phase 3
   
   - **Never proceed without explicit approval**

### Phase 3: Integration Verification

9. **Run Integration Tests:**
   - Execute integration test from metadata (generated in Phase 2 of original workflow)
   ```bash
   [integration test command for specific feature]
   ```
   
10. **Analyze Results:**
    
    **If Integration Tests PASS:**
    - ✅ Module implementation successful
    - Proceed to Phase 4
    
    **If Integration Tests FAIL:**
    - 📊 Compare unit test expectations vs integration reality
    - Identify gap:
      - Missing functionality?
      - Interface mismatch?
      - Incorrect assumptions?
    - **Action:**
      - Update design doc if architecture was wrong
      - Return to Phase 2, step 5 for the affected component
      - Add new unit tests to cover the gap
      - Re-implement

11. **Cross-Module Integration:**
    - If this module depends on other modules:
      - Verify those dependencies are implemented
      - Test integration points
    - If other modules depend on this one:
      - Note that they may need updates
      - Document any API changes

### Phase 4: Documentation & Completion

12. **Create Implementation Summary:**
    
    Generate `requirements/[slug]/dev-logs/[module-name]-summary.md`:
    ```markdown
    # Implementation Summary: [ModuleName]
    
    ## Status: ✅ Completed
    
    ## Files Created/Modified:
    - Source: [paths]
    - Tests: [paths]
    
    ## Public Interface:
    [List exported functions/classes with signatures]
    
    ## Test Coverage:
    - Unit Tests: [count] tests, [X]% coverage
    - Integration: [which scenarios from 09-test-scenarios.feature are satisfied]
    
    ## Deviations from Design:
    [Any changes from original design doc, with rationale]
    
    ## Known Limitations:
    [If any]
    
    ## Usage Example:
    ```[language]
    // How to use this module
    ```
    
    ## Running Tests:
    ```bash
    # Unit tests
    [command]
    
    # Integration tests
    [command]
    ```
    ```

13. **Update Metadata:**
    ```json
    {
      "modules": [
        {
          "name": "[module-name]",
          "status": "implemented",
          "testsPassing": true,
          "implementedAt": "[timestamp]",
          "unitTestPath": "[path]",
          "sourceFiles": ["path1", "path2"]
        }
      ]
    }
    ```

14. **Check Feature Completion:**
    - Review all modules in metadata
    - If ALL modules are `"implemented"`:
      - Update metadata.json phase to `"complete"`
      - Feature is ready for final review
    - If more modules remain:
      - List remaining modules
      - Suggest next module to implement

## Development Log Template:

`requirements/[slug]/dev-logs/[module-name]-log.md`:
```markdown
# Development Log: [ModuleName]
Started: [timestamp]

## Cycle 1 - [Component Name]
### 🔴 RED: [Test Name]
...

### 🟢 GREEN: Implementation
...

### 🔵 REFACTOR: Cleanup
...

### 👤 REVIEW: [Approved/Changes Requested]
...

---

## Cycle 2 - [Next Component]
...
```

## Quality Gates:

Before marking module complete:
- ✅ All unit tests passing
- ✅ Integration tests passing for this module's scenarios
- ✅ No skipped or disabled tests
- ✅ Code follows project conventions
- ✅ No TODO comments (or documented in issues)
- ✅ User approved each component

## Agent Instructions:

**CRITICAL RULES:**

1. **RED PHASE IS MANDATORY:**
   - You MUST write the test first
   - You MUST run it and verify it fails
   - Never write implementation before seeing red

2. **ONE TEST AT A TIME:**
   - Don't write multiple tests in RED phase
   - Don't implement multiple features in GREEN phase
   - Small, focused iterations

3. **USER APPROVAL REQUIRED:**
   - Present results after each component
   - WAIT for response
   - Do not auto-continue

4. **RESPECT THE MODULE DESIGN:**
   - Follow the interface defined in design doc
   - If design seems wrong, stop and discuss
   - Don't "improve" without consultation

5. **TEST INDEPENDENCE:**
   - Unit tests should be isolated
   - Mock external dependencies
   - Tests should pass in any order

6. **SELF-HEALING LIMITS:**
   - Max 3 automatic fix attempts
   - After 3 failures, ask for help
   - Document what you tried

## Error Handling:

**Common Issues:**

- **Module design not found:**
  - Check slug spelling
  - Verify design phase completed
  - List available modules

- **Test won't fail in RED:**
  - Implementation code might already exist
  - Check if function is stubbed
  - Verify test is actually testing something

- **Tests pass but integration fails:**
  - Interface mismatch
  - Missing edge cases
  - Integration test expectations may need review

## Example Usage:

```bash
# Implement the PasswordValidator module
/tdd-implement user-auth PasswordValidator

# Implement the UserRepository module
/tdd-implement user-auth UserRepository
```

## Phase Indicators:

- 🏁 "TDD Implementation Started for [ModuleName]..."
- 🔴 "RED Phase: Writing failing test for [ComponentName]..."
- 🟢 "GREEN Phase: Implementing [ComponentName]..."
- 🔵 "REFACTOR Phase: Cleaning up [ComponentName]..."
- 👤 "REVIEW: Awaiting approval for [ComponentName]..."
- ✅ "Module [ModuleName] Complete - Integration Tests Passing"
