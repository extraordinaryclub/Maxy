# Email Assistant Design Document

## Overview

The Email Assistant is a Discord bot cog that integrates with the Resend API to provide comprehensive email management capabilities for hackathon operations. The module follows the existing bot architecture pattern using Discord.py's cog system and provides slash commands for template-based email generation and sending.

## Architecture

### High-Level Architecture

```mermaid
graph TB
    A[Discord User] --> B[Email Assistant Cog]
    B --> C[Template Manager]
    B --> D[Resend API Client]
    B --> E[Email Logger]
    C --> F[Template Storage]
    D --> G[Resend API]
    E --> H[Email Logs Database]
    B --> I[Placeholder Processor]
```

### Component Integration

The Email Assistant will integrate with the existing MaximallyBot architecture:
- Follows the established cog pattern (`bot/cogs/email_assistant.py`)
- Uses the existing configuration system for API keys
- Leverages the existing logging infrastructure
- Maintains consistency with other cogs' command patterns

## Components and Interfaces

### 1. EmailAssistantCog

**Purpose:** Main Discord cog handling slash commands and user interactions

**Key Methods:**
- `email_command()` - Main slash command handler with subcommands
- `copy_template()` - Generate and return template draft
- `send_email()` - Send email via Resend API
- `add_template()` - Admin command to add new templates
- `edit_template()` - Admin command to modify templates
- `view_logs()` - Display email sending history

**Interfaces:**
- Discord.py app_commands for slash command registration
- Integration with TemplateManager for template operations
- Integration with ResendClient for email sending
- Integration with EmailLogger for tracking

### 2. TemplateManager

**Purpose:** Manages email templates, categories, and placeholder processing

**Key Methods:**
- `get_template(category, template_name)` - Retrieve specific template
- `get_available_templates(category)` - List templates by category
- `add_template(category, name, subject, body, tone)` - Add new template
- `update_template(template_id, updates)` - Modify existing template
- `process_placeholders(template, values)` - Fill template placeholders

**Data Structure:**
```python
Template = {
    'id': str,
    'category': str,
    'name': str,
    'subject': str,
    'body': str,
    'tone': str,  # formal, casual, hype
    'placeholders': List[str],
    'created_at': datetime,
    'updated_at': datetime
}
```

### 3. ResendClient

**Purpose:** Handles all Resend API interactions

**Key Methods:**
- `send_email(to, subject, body, from_email)` - Send email via Resend
- `validate_email(email)` - Validate email format
- `get_api_status()` - Check API availability
- `handle_rate_limits()` - Manage API rate limiting

**Configuration:**
- API key from environment variables
- Default from address: "contact@maximally.in"
- Error handling for API failures
- Rate limiting management

### 4. PlaceholderProcessor

**Purpose:** Handles dynamic placeholder replacement in templates

**Key Methods:**
- `extract_placeholders(template)` - Find all placeholders in template
- `validate_placeholders(placeholders, provided_values)` - Check for missing values
- `fill_placeholders(template, values)` - Replace placeholders with actual values
- `prompt_missing_values(interaction, missing)` - Request missing placeholder values

**Supported Placeholders:**
- `{name}` - Recipient name
- `{event_name}` - Event/hackathon name
- `{date}` - Event date
- `{prize_pool}` - Prize pool amount
- `{location}` - Event location
- `{deadline}` - Registration/submission deadline
- `{contact_email}` - Contact email
- `{website}` - Event website

### 5. EmailLogger

**Purpose:** Tracks sent emails and provides audit trail

**Key Methods:**
- `log_email(template_id, recipient, status, timestamp)` - Record email sending
- `get_logs(filters)` - Retrieve email history
- `get_stats()` - Generate sending statistics

**Data Structure:**
```python
EmailLog = {
    'id': str,
    'template_id': str,
    'template_name': str,
    'recipient_email': str,  # Hashed for privacy
    'recipient_name': str,
    'status': str,  # sent, failed, pending
    'error_message': str,
    'sent_at': datetime,
    'sent_by': int  # Discord user ID
}
```

## Data Models

### Template Categories and Templates

**Judges:**
- `judges-initial-invite`
- `judges-follow-up`
- `judges-confirmation`
- `judges-eb1-o1-angle`
- `judges-thank-you`
- `judges-future-collab`

**Sponsors:**
- `sponsors-first-touch`
- `sponsors-follow-up`
- `sponsors-package-details`
- `sponsors-discount-custom-deal`
- `sponsors-closing`
- `sponsors-payment-reminder`
- `sponsors-thank-you`
- `sponsors-re-engagement`

**Schools:**
- `schools-invitation`
- `schools-principal-endorsement`
- `schools-teacher-collaboration`
- `schools-deadline-reminder`
- `schools-thank-you`

**College Clubs:**
- `college-clubs-collab-invite`
- `college-clubs-partnership-details`
- `college-clubs-reminder`
- `college-clubs-post-event-thanks`

**Communities:**
- `communities-collab-pitch`
- `communities-cross-promotion-proposal`
- `communities-reminder`
- `communities-thank-you`

**Participants:**
- `participants-confirmation`
- `participants-pre-event-reminder`
- `participants-kickoff`
- `participants-mid-event-update`
- `participants-deadline-reminder`
- `participants-closing`
- `participants-results`
- `participants-future-invites`

**Mentors/Speakers:**
- `mentors-speakers-invite`
- `mentors-speakers-reminder`
- `mentors-speakers-thank-you`
- `mentors-speakers-future-collab`

**Press/Media:**
- `press-media-press-invite`
- `press-media-media-kit`
- `press-media-follow-up`
- `press-media-thank-you`
- `press-media-future-invite`

**Volunteers/Task Force:**
- `volunteers-task-force-onboarding`
- `volunteers-task-force-weekly-updates`
- `volunteers-task-force-reminder`
- `volunteers-task-force-thank-you`

**Post-event General:**
- `post-event-sponsor-judge-report`
- `post-event-community-re-engagement`
- `post-event-participant-survey`
- `post-event-testimonial-request`

### Database Schema

```sql
-- Templates table
CREATE TABLE email_templates (
    id TEXT PRIMARY KEY,
    category TEXT NOT NULL,
    name TEXT NOT NULL,
    subject TEXT NOT NULL,
    body TEXT NOT NULL,
    tone TEXT DEFAULT 'formal',
    placeholders TEXT, -- JSON array
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Email logs table
CREATE TABLE email_logs (
    id TEXT PRIMARY KEY,
    template_id TEXT,
    template_name TEXT,
    recipient_email_hash TEXT, -- Hashed for privacy
    recipient_name TEXT,
    status TEXT,
    error_message TEXT,
    sent_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    sent_by INTEGER -- Discord user ID
);
```

## Error Handling

### API Error Handling

1. **Resend API Errors:**
   - Connection timeouts: Retry with exponential backoff
   - Rate limiting: Queue requests and inform user of delay
   - Invalid API key: Log error and notify administrators
   - Invalid email format: Validate before sending and provide feedback

2. **Template Errors:**
   - Missing template: Provide list of available templates
   - Invalid placeholders: Show required placeholders and current values
   - Template parsing errors: Log error and use fallback template

3. **Discord Interaction Errors:**
   - Command timeout: Extend interaction or use followup messages
   - Permission errors: Check user roles and provide appropriate feedback
   - Invalid parameters: Validate input and provide correction suggestions

### Error Response Format

```python
ErrorResponse = {
    'success': False,
    'error_type': str,  # 'api_error', 'validation_error', 'template_error'
    'message': str,     # User-friendly error message
    'details': str,     # Technical details for logging
    'suggested_action': str  # What user should do next
}
```

## Testing Strategy

### Unit Tests

1. **TemplateManager Tests:**
   - Template retrieval and filtering
   - Placeholder extraction and processing
   - Template validation
   - CRUD operations

2. **ResendClient Tests:**
   - Email sending (mocked API calls)
   - Error handling scenarios
   - Rate limiting behavior
   - Email validation

3. **PlaceholderProcessor Tests:**
   - Placeholder detection
   - Value substitution
   - Missing value handling
   - Edge cases (malformed placeholders)

### Integration Tests

1. **Discord Command Tests:**
   - Slash command registration
   - Parameter validation
   - User interaction flows
   - Permission checking

2. **End-to-End Tests:**
   - Complete email sending workflow
   - Template management operations
   - Error scenarios
   - Logging functionality

### Test Data

- Mock email templates for each category
- Sample placeholder values
- Mock Resend API responses
- Test Discord interactions

### Performance Tests

- Template loading performance with large datasets
- Concurrent email sending
- Database query optimization
- Memory usage with multiple templates

## Security Considerations

1. **API Key Management:**
   - Store Resend API key in environment variables
   - Never log API keys
   - Rotate keys regularly

2. **Email Privacy:**
   - Hash recipient emails in logs
   - Limit access to email logs to administrators
   - Implement data retention policies

3. **Input Validation:**
   - Sanitize all user inputs
   - Validate email addresses before sending
   - Prevent template injection attacks

4. **Rate Limiting:**
   - Implement user-level rate limiting
   - Respect Resend API rate limits
   - Queue management for high-volume sending

5. **Access Control:**
   - Restrict template management to administrators
   - Log all administrative actions
   - Implement role-based permissions