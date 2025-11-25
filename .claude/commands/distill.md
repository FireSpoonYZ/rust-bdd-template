# Start Test Generation

Begin ATDD test generation based on requirements for: $ARGUMENTS

## Context:
- Input: [slug] in $ARGUMENTS
- Target: Generate Integration Tests confirming the spec
- Style: ATDD (Acceptance Test-Driven Development)

## Full Workflow:

### Phase 1: Test Environment Analysis
1. Extract slug from $ARGUMENTS
2. Locate the requirements folder: requirements/[slug]
3. Read `06-requirements-spec.md` to understand the feature requirements.
4. Update `metadata.json` phase to "test-planning".
5. **Deep Codebase Analysis (Test Specific):**
   - Identify the testing framework used (e.g., `cargo test`, `jest`, `pytest`, `go test`).
   - Locate existing integration tests to mimic style and structure.
   - Identify available test fixtures, factories, or mock utilities.
   - **Critical:** Determine where new test files should be physically located (e.g., `tests/integration/` or `src/tests/`).
   - Get high-level architecture overview
   - Identify main components and services
   - Understand technology stack
   - Note patterns and conventions

### Phase 2: Test Strategy Boundaries (Interaction)
5. Generate 5 strategic Yes/No questions to define the "Shape" of the tests:
   - Focus on boundaries: Mocking vs. Real IO? In-memory DB vs. Docker?
   - Focus on coverage: Happy path only vs. Edge cases?
   - Focus on performance: Functional only vs. Benchmarks included?
   - Write questions to `requirements/[slug]/07-test-strategy-questions.md`.
   - Begin asking questions one at a time proposing the question with a smart default option
   - Only after all questions are asked, record answers in `08-test-strategy-answers.md` as received and update metadata.json. Not before.

### Phase 3: Scenario Mapping (Planning)
6. Create a Test Scenario Plan based on the Requirements Spec and Strategy Answers:
   - Map every "Functional Requirement" and "Acceptance Criteria" from the Spec to a specific test case using **Gherkin Syntax**.
   - Design negative test cases (error handling).
   - Write this plan to `requirements/[slug]/09-test-scenarios.feature` (Note the .feature extension).
   - **Format (Gherkin):**
     ```gherkin
     Feature: String Calculator Logic
       As a user
       I want to perform arithmetic operations on strings
       So that I can process text-based math inputs

     Scenario: Basic Calculation Success
       Given the calculator is initialized
       When I input the string "2 + 2"
       Then the result should be integer 4
       And no errors should be raised

     Scenario: Division by Zero Error handling
       Given the calculator is initialized
       When I input the string "10 / 0"
       Then the system should return an Error
       And the error message should contain "Division by zero"
     ```

### Phase 4: Scenario Confirmation (Interaction)
7. Present the mapped scenarios to the user:
   - Generate high-level Yes/No questions about the *completeness* of scenarios.
   - Example: "I have planned 12 scenarios covering all arithmetic operators and 4 error states. Please check `requirements/[slug]/09-test-scenarios.feature`. Is this coverage sufficient? Default: Yes"
   - Example: "Do you want to generate a specific scenario for Integer Overflow? Default: Yes (based on Spec)"
   - Write questions to `10-test-confirmation-questions.md`.
   - Ask questions one at a time
   - Only after all questions are asked, record answers in `11-test-confirmation-answers.md`.md as received.
8. Update `requirements/[slug]/09-test-scenarios.feature` with questions and answers.

### Phase 5: Test Code Generation
9. Generate the actual Integration Test file(s):
   - **Location:** Based on Phase 1 analysis (e.g., `tests/[slug].rs`).
   - **Content:**
     - Imports and setup code matching existing project style.
     - Implementation of all scenarios defined in `09-test-scenarios.feature`.
     - Translate Gherkin `Given/When/Then` steps into actual test code assertions.
     - Use of helper functions/fixtures identified in Phase 1.
     - Extensive comments linking tests back to Requirements Spec sections.
   - **Output Verification:** Run a static analysis or syntax check if possible (or simply cat the file for user review).
10. Run these tests, and ensure they fail as expected(caused by unimplemented).

## Question Formats:

### Strategy Questions (Phase 2):
```
## Q1: Should we use real database connections for these tests?
**Default if unknown:** No (I see no DB migration files in the requirements, suggesting pure logic)

## Q2: Should we include a fuzz testing scenario for random inputs?
**Default if unknown:** Yes (High value for parser-based logic like this)

## Q3: Do these tests need to run in a specific CI environment context?
**Default if unknown:** No (Standard local execution)
```

### Confirmation Questions (Phase 4):
```
## Q1: I have identified 3 edge cases (Overflow, Empty String, Invalid Char). Are there any business-specific edge cases missing?
**Default if unknown:** No (Spec seems fully covered)

## Q2: The spec mentions logging. Should the tests assert that logs are actually written?
**Default if unknown:** No (Usually we test the return value, not side-effect logs)
```

## Metadata Updates:
- Update `metadata.json` with:
  ```json
  "testStatus": {
      "phase": "planning|generating|test_complete",
      "strategyDefined": true,
      "scenariosMapped": 12,
      "targetFile": "tests/string_calc.rs"
  }
  ```

## Phase Transitions:
- Start: "Reading Requirements and analyzing Test Infrastructure..."
- Middle: "Strategy defined. Mapping requirements to Gherkin features..."
- End: "Test Generation Complete. File created at [path]. Ready for implementation."