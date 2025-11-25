# Start Requirements Gathering

Begin gathering requirements for: $ARGUMENTS

## Core Objective

**The ultimate goal of this phase is to produce a Product Requirements Document (PRD).** 

Throughout the discussion and in the final documentation, avoid including technical implementation details as much as possible. Technical decisions are NOT the focus of this phase - that will be handled in subsequent development phases.

Focus on:
- **WHAT** the feature should do (not HOW it should be implemented)
- **WHY** users need it
- **WHO** will use it
- **WHEN** and **WHERE** it will be used
- User behaviors, workflows, and expected outcomes

Avoid:
- Specific file paths, class names, or code structures
- Technical architecture decisions
- Database schemas or API endpoints
- Implementation technologies or frameworks

*Note: Phase 3 context gathering may involve technical analysis to understand constraints, but this technical knowledge should inform requirements without appearing in the final PRD.*

---

## Full Workflow:

### Phase 1: Initial Setup & Codebase Analysis
1. Extract slug from $ARGUMENTS (e.g., "add user profile" → "user-profile")
2. Create folder: requirements/[slug]
3. Create initial files:
   - 00-initial-request.md with the user's request
   - metadata.json with status tracking
4. Read and update requirements/.current-requirement with folder name
5. Understand overall structure(use mcp__RepoPrompt__get_file_tree if available):
   - Get high-level architecture overview
   - Identify main components and services
   - Understand technology stack
   - Note patterns and conventions

### Phase 2: Context Discovery Questions
6. Generate 5 most important yes/no questions to understand the problem space - you can do more or fewer if you think it would be really helpful for your understanding:
   - Questions informed by codebase structure
   - Questions about user interactions and workflows
   - Questions about similar features users currently use
   - Questions about data/content being worked with
   - Questions about external integrations or third-party services
   - Questions about performance or scale expectations
   - Write all questions to 01-discovery-questions.md with smart defaults
   - Begin asking questions one at a time proposing the question with a smart default option
   - Only after all questions are asked, record answers in 02-discovery-answers.md as received and update metadata.json. Not before.

### Phase 3: Targeted Context Gathering (Autonomous)
7. After all discovery questions answered:
   - Use mcp__RepoPrompt__search (if available) to find specific files based on discovery answers
   - Use mcp__RepoPrompt__set_selection and read_selected_files (if available) to batch read relevant code
   - Deep dive into similar features and patterns
   - Analyze specific implementation details
   - Use WebSearch and or context7 for best practices or library documentation
   - Document findings in 03-context-findings.md including:
     - Specific files that need modification
     - Exact patterns to follow
     - Similar features analyzed in detail
     - Technical constraints and considerations
     - Integration points identified

### Phase 4: Expert Requirements Questions
8. Now ask questions like a senior developer who knows the codebase:
   - Write the top 5 most pressing unanswered detailed yes/no questions to 04-detail-questions.md - you can do more or fewer if you think it would be really helpful for your understanding
   - These questions are meant to to clarify expected system behavior now that you have a deep understanding of the code
   - Include smart defaults based on codebase patterns
   - Ask questions one at a time
   - Only after all questions are asked, record answers in 05-detail-answers.md as received

### Phase 5: Requirements Documentation
9. Generate comprehensive requirements spec in 06-requirements-spec.md following the **PRD Format** below

---

## PRD Format Specification

The final Product Requirements Document (06-requirements-spec.md) MUST follow this exact structure:

### 1. Overview
**Purpose:** High-level summary of what and why
**Contents:**
- Feature name and brief description (1-2 sentences)
- Problem statement: What user problem does this solve?
- Solution summary: How will this feature solve the problem? (non-technical)
- Success metrics: How will we know this is successful?

### 2. User Stories
**Purpose:** Describe needs from user perspective
**Format:** "As a [user type], I want to [action], so that [benefit]"
**Contents:**
- 3-5 key user stories covering main use cases
- Each story should be independent and valuable
- Focus on user goals, not implementation

### 3. Functional Requirements
**Purpose:** Detailed list of what the feature must do
**Format:** Numbered list with clear, testable statements
**Contents:**
- Start each with action verbs (must/shall/should)
- Be specific and measurable
- Avoid technical jargon
- Group related requirements together

### 4. User Workflows
**Purpose:** Step-by-step user journey through the feature
**Format:** Numbered steps for each main workflow
**Contents:**
- Primary workflow (happy path)
- Alternative workflows (if applicable)
- Error/edge case handling from user perspective
- Use simple language: "User clicks...", "System displays...", "User sees..."

### 5. Business Rules
**Purpose:** Constraints, validations, and logic rules
**Format:** Bullet list or numbered rules
**Contents:**
- Data validation rules (without technical details)
- Permissions and access control requirements
- Constraints and limitations
- Conditional logic ("If X, then Y")

### 6. Acceptance Criteria
**Purpose:** Define "done" - how to verify feature is complete
**Format:** Checklist with Given-When-Then format (optional)
**Contents:**
- Clear, testable criteria
- Cover all functional requirements
- Include edge cases
- Must be verifiable by non-technical stakeholders

### 7. Assumptions
**Purpose:** Document what we're assuming to be true
**Format:** Bullet list
**Contents:**
- Technical assumptions (availability of systems, services)
- Business assumptions (user behavior, volume)
- Unconfirmed decisions that defaulted to assumptions
- Note WHY each assumption was made

### 8. Out of Scope
**Purpose:** Explicitly state what this feature will NOT do
**Format:** Bullet list
**Contents:**
- Related features deliberately excluded
- Future enhancements
- Edge cases not handled in this version
- Helps prevent scope creep

---

## PRD Example
```markdown
# Product Requirements Document: User Profile Editing

## 1. Overview

**Feature:** User Profile Editing
**Description:** Allow users to view and update their personal profile information including name, email, and profile picture.

**Problem Statement:** 
Currently, users cannot update their profile information after registration. This leads to outdated information and support tickets when users want to change their email or display name.

**Solution Summary:**
Provide a dedicated profile page where users can view their current information and make changes. Changes are saved immediately and reflected across the application.

**Success Metrics:**
- Reduce profile-related support tickets by 60%
- 70% of users update their profile within first 30 days
- Profile update completion rate > 95%

## 2. User Stories

- As a registered user, I want to view my current profile information, so that I can verify what others see about me.
- As a registered user, I want to update my display name, so that I can be recognized by my preferred name.
- As a registered user, I want to change my email address, so that I can receive notifications at my current email.
- As a registered user, I want to upload a profile picture, so that my account feels more personal.
- As a registered user, I want to see confirmation when my changes are saved, so that I know the update was successful.

## 3. Functional Requirements

**Profile Viewing:**
1. The system must display the user's current profile information on the profile page
2. The system must show: display name, email address, profile picture, and account creation date
3. The system must indicate which fields are editable

**Profile Editing:**
4. The system must allow users to edit their display name
5. The system must allow users to edit their email address
6. The system must allow users to upload a new profile picture
7. The system must validate all input before saving
8. The system must save changes only when user clicks "Save" button
9. The system must preserve original data if user cancels editing

**Feedback:**
10. The system must show a success message when changes are saved
11. The system must show error messages for invalid input
12. The system must show loading state while saving
13. The system must reflect updated information immediately after save

## 4. User Workflows

**Primary Workflow: Edit Display Name**
1. User navigates to profile page from navigation menu
2. System displays current profile information
3. User clicks on display name field
4. System enables editing for that field
5. User types new display name
6. User clicks "Save Changes" button
7. System validates the input
8. System saves the changes
9. System displays success message
10. System updates display name throughout application

**Alternative Workflow: Upload Profile Picture**
1. User navigates to profile page
2. User clicks on profile picture or "Upload Photo" button
3. System opens file picker dialog
4. User selects an image file
5. System shows preview of selected image
6. User clicks "Save Changes"
7. System validates image (format, size)
8. System uploads and saves image
9. System displays new profile picture

**Error Workflow: Invalid Email**
1. User attempts to change email to invalid format
2. User clicks "Save Changes"
3. System validates email format
4. System displays error: "Please enter a valid email address"
5. System keeps user on edit page with original data intact
6. User can correct the error and try again

## 5. Business Rules

- Display names must be between 2 and 50 characters
- Display names can contain letters, numbers, spaces, and common punctuation
- Email addresses must be in valid email format
- Email addresses must be unique across all users
- Profile pictures must be JPEG, PNG, or GIF format
- Profile pictures must be under 5MB in size
- Users can only edit their own profile (not other users' profiles)
- Account creation date cannot be edited (read-only)
- Changes take effect immediately upon successful save

## 6. Acceptance Criteria

**Profile Viewing:**
- [ ] Given I am logged in, when I navigate to profile page, then I see all my profile information
- [ ] Given I am on profile page, when page loads, then I see display name, email, profile picture, and creation date
- [ ] Given I am viewing my profile, when I see edit fields, then editable fields are clearly indicated

**Profile Editing:**
- [ ] Given I edit my display name, when I save valid changes, then my new name appears immediately
- [ ] Given I edit my email, when I save with valid email, then my email is updated
- [ ] Given I upload a valid image, when I save, then my profile picture updates
- [ ] Given I enter invalid data, when I try to save, then I see specific error messages
- [ ] Given I make changes, when I click cancel, then my original data is preserved

**User Experience:**
- [ ] Given I save changes, when save is successful, then I see success confirmation message
- [ ] Given I save changes, when save is in progress, then I see loading indicator
- [ ] Given I save changes, when complete, then updated info appears across the application

## 7. Assumptions

- Users have already verified their email during registration (email changes don't require re-verification)
- Profile pictures are stored on a reliable file storage system
- Users access this feature from desktop and mobile browsers equally
- Most users will update their profile within the first week of account creation
- Image processing (resize, compression) happens automatically in the background
- Users understand standard form controls (text fields, file pickers, save buttons)

## 8. Out of Scope

- Password changes (handled by separate security feature)
- Two-factor authentication settings
- Privacy settings (who can view profile)
- Profile visibility to other users
- Social media account linking
- Custom profile URLs/vanity names
- Profile theme customization
- Notification preferences
- Account deletion
- Profile history or audit log
```

---

## Question Formats:

### Discovery Questions (Phase 2):
```
## Q1: Will users interact with this feature through a visual interface?
**Default if unknown:** Yes (most features have some UI component)

## Q2: Does this feature need to work on mobile devices?
**Default if unknown:** Yes (mobile-first is standard practice)

## Q3: Will this feature handle sensitive or private user data?
**Default if unknown:** Yes (better to be secure by default)

## Q4: Do users currently have a workaround for this problem?
**Default if unknown:** No (assuming this solves a new need)

## Q5: Will this feature need to work offline?
**Default if unknown:** No (most features require connectivity)
```

### Expert Questions (Phase 4):
```
## Q7: Should we extend the existing UserService at services/UserService.ts?
**Default if unknown:** Yes (maintains architectural consistency)

## Q8: Will this require new database migrations in db/migrations/?
**Default if unknown:** No (based on similar features not requiring schema changes)
```

## Important Rules:
- ONLY yes/no questions with smart defaults
- ONE question at a time
- Write ALL questions to file BEFORE asking any
- Stay focused on requirements (no implementation)
- Use actual file paths and component names in detail phase
- Document WHY each default makes sense
- Use tools available if recommended ones aren't installed or available
- **Final PRD must follow the exact format specified above**
- **PRD must be written in English**

## Metadata Structure:
```json
{
  "id": "feature-slug",
  "started": "ISO-8601-timestamp",
  "lastUpdated": "ISO-8601-timestamp",
  "status": "active",
  "phase": "discovery|context|detail|req_complete",
  "progress": {
    "discovery": { "answered": 0, "total": 5 },
    "detail": { "answered": 0, "total": 0 }
  },
  "contextFiles": ["paths/of/files/analyzed"],
  "relatedFeatures": ["similar features found"]
}
```

## Phase Transitions:
- After each phase, announce: "Phase complete. Starting [next phase]..."
- Save all work before moving to next phase
- User can check progress anytime with /requirements-status