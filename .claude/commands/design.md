# Technical Design Review

Generate modular technical design documentation based on requirements and test scenarios for: $ARGUMENTS

## Purpose:
Create a comprehensive, modular technical architecture that will guide TDD implementation. Each module is documented separately to enable parallel development and clear separation of concerns.

## Input Requirements:
- Argument: `[slug]` - The feature identifier
- Pre-requisites: 
  - Completed `requirements/[slug]/06-requirements-spec.md`
  - Completed `requirements/[slug]/09-test-scenarios.feature`
  - metadata.json state must be `test_complete`

## Workflow:

### Phase 1: Context Loading & Analysis
1. **Extract and Validate:**
   - Parse `[slug]` from $ARGUMENTS
   - Verify `requirements/[slug]/` exists
   - Read `metadata.json` and confirm state is `test_complete`
   - Load `06-requirements-spec.md` (functional requirements)
   - Load `09-test-scenarios.feature` (behavioral specifications)
   - Load integration test path from metadata

2. **Codebase Analysis:**
   - Analyze existing project structure
   - Identify reusable components (utils, types, interfaces)
   - Map domain boundaries and architectural layers
   - Detect potential naming conflicts or dependencies

3. **Update Tracking:**
   - Set `metadata.json` phase to `"design"`
   - Create `requirements/[slug]/models/` directory if not exists

### Phase 2: Modular Architecture Design

4. **Identify Modules:**
   - Decompose feature into cohesive, loosely-coupled modules
   - Each module should have:
     - Single clear responsibility
     - Well-defined interface
     - Minimal external dependencies
   - Typical module types:
     - Domain entities/models
     - Service layers
     - Data access/repositories
     - API controllers/handlers
     - Utility functions
     - Type definitions

5. **For Each Module, Create `requirements/[slug]/models/[module-name].md`:**

   **Template Structure:**
   ```markdown
   # Module: [ModuleName]
   
   ## Responsibility
   [One-sentence description of what this module does]
   
   ## Dependencies
   - Internal: [List of other modules this depends on]
   - External: [Third-party libraries or system APIs]
   - Reusable: [Existing project components to reuse]
   
   ## Public Interface
   ### Types/Interfaces
   ```[language]
   // Interface definitions with detailed comments
   ```
   
   ### Functions/Methods
   ```[language]
   // Function signatures with parameter descriptions
   ```
   
   ## Internal Architecture
   - Data structures used internally
   - Key algorithms or business logic
   - State management approach
   
   ## Testing Strategy
   - Unit test focus areas
   - Mocking requirements
   - Edge cases to cover
   
   ## Integration Points
   - How this module connects to others
   - Data flow in/out
   - Event emissions or subscriptions
   
   ## Implementation Notes
   - Performance considerations
   - Security concerns
   - Error handling strategy
   - Logging/debugging hooks
   ```

6. **Create Module Dependency Graph:**
   - Generate `requirements/[slug]/models/_dependency-graph.md`
   - Text-based diagram showing:
     - Module relationships
     - Data flow direction
     - Critical paths
   - Example format:
     ```
     [API Controller]
          ↓ (calls)
     [Service Layer] ← (uses) → [Validation Utils]
          ↓ (persists)
     [Repository] → [Database]
     ```

### Phase 3: Technical Clarification (Critical)

7. **Ask Clarifying Questions:**
   - **Priority: Technical Correctness Over Question Count**
   - You MUST ask questions to clarify ALL ambiguous technical details
   - After ensuring clarity, aim for ~5 questions if possible
   - Question categories (ask as needed):
     - **Architecture:** Layer separation, pattern choices
     - **Reusability:** Using existing code vs creating new
     - **Data Flow:** How data transforms between modules
     - **Technology:** Library/framework choices
     - **Testing:** Mocking strategy, test boundaries
     - **Error Handling:** Exception strategy, validation approach
     - **Performance:** Caching, optimization needs

   **Question Format:**
   ```markdown
   ## Design Clarification Questions
   
   ### Q1: [Category] - [Specific Technical Issue]
   [Detailed context of the decision point]
   
   **Options:**
   - Option A: [Description + tradeoffs]
   - Option B: [Description + tradeoffs]
   
   **Recommendation:** [Your suggested approach with reasoning]
   **Default if no response:** [Safe fallback]
   
   ---
   
   ### Q2: ...
   ```

8. **Document Responses:**
   - Create `requirements/[slug]/models/_design-decisions.md`
   - Record each question and the decision made
   - Include rationale for each choice

### Phase 4: Final Review & Validation

9. **Self-Check:**
   - Does every module have clear boundaries?
   - Are all dependencies documented?
   - Is the test strategy clear for each module?
   - Are SOLID principles followed?
   - No circular dependencies?

10. **Generate Summary:**
    - Create `requirements/[slug]/models/_overview.md`:
      - List of all modules with one-line descriptions
      - Recommended implementation order
      - Estimated complexity per module
      - Integration test mapping (which modules satisfy which test scenarios)

11. **Update Metadata:**
    ```json
    {
      "phase": "design_complete",
      "modules": [
        {
          "name": "ModuleName",
          "file": "models/module-name.md",
          "status": "designed",
          "dependencies": ["OtherModule"],
          "complexity": "low|medium|high"
        }
      ],
      "designReviewedAt": "[timestamp]"
    }
    ```

## Output Deliverables:

In `requirements/[slug]/models/`:
- `[module-name].md` (one per module)
- `_dependency-graph.md`
- `_design-decisions.md`
- `_overview.md`

Updated `requirements/[slug]/metadata.json`

## Transition to Implementation:

After design approval, modules can be implemented using the TDD implementation command:
```
/tdd-implement [slug] [module-name]
```

## Quality Gates:

- ✅ Each module has single, clear responsibility
- ✅ All technical ambiguities resolved via questions
- ✅ Reusable components identified (no duplication)
- ✅ Test boundaries are clear
- ✅ Integration points documented
- ✅ No circular dependencies

## Agent Instructions:

**CRITICAL:**
- Do NOT rush through question phase - technical clarity is paramount
- If you're uncertain about ANY design decision, ASK
- Only after full clarity, consider consolidating to ~5 well-structured questions
- Document EVERY architectural decision with rationale
- Think modular - each module should be implementable independently
