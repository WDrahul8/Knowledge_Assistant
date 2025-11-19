# Sample AIT Internal Knowledge Base

SAMPLE_DOCUMENTS = [
    {
        "id": "hr-leave-policy",
        "text": """AIT Leave Policy 2024
        
Annual Leave Entitlement:
- All full-time employees receive 20 days of paid annual leave per year
- Part-time employees receive pro-rated leave based on contracted hours
- Leave accrues monthly at 1.67 days per month
- Maximum carry-over to next year: 5 days
- Unused leave beyond 5 days expires on December 31st

Leave Request Process:
1. Submit leave request via HR portal at least 2 weeks in advance
2. Manager approval required within 3 business days
3. HR confirmation sent via email
4. For urgent leave, contact HR directly at hr@ait.com

Sick Leave:
- 10 days paid sick leave annually
- Medical certificate required for absences over 3 consecutive days
- Unused sick leave does not carry over

Public Holidays:
- AIT observes all national public holidays
- Holiday calendar published annually in December

Contact: HR Department - hr@ait.com - Extension 4500""",
        "metadata": {"category": "HR", "department": "Human Resources", "version": "2024.1"},
        "acl": {"departments": ["HR", "All"]}
    },
    {
        "id": "it-vpn-setup",
        "text": """AIT VPN Setup Guide

VPN Access Requirements:
- Valid AIT employee ID
- Company-issued laptop or approved personal device
- Multi-factor authentication (MFA) enabled

Installation Steps:
1. Download Cisco AnyConnect from IT portal: https://it.ait.com/vpn
2. Install the application (admin rights required)
3. Launch AnyConnect and enter server: vpn.ait.com
4. Login with your AIT credentials (username@ait.com)
5. Complete MFA verification via mobile app or SMS

Troubleshooting:
- "Connection Failed": Check internet connection, restart router
- "Authentication Error": Reset password at https://password.ait.com
- "Certificate Error": Update AnyConnect to latest version
- "MFA Not Working": Contact IT Support immediately

Support Hours:
- Monday-Friday: 8 AM - 6 PM EST
- Emergency Support: 24/7 hotline +1-800-AIT-HELP
- Email: itsupport@ait.com
- Ticket Portal: https://helpdesk.ait.com

VPN Performance Tips:
- Connect to nearest regional server for best speed
- Disconnect when not accessing company resources
- Use split-tunnel mode for personal browsing (enabled by default)

Security Reminders:
- Never share VPN credentials
- Report suspicious connection prompts to security@ait.com
- VPN required for all remote access to internal systems""",
        "metadata": {"category": "IT", "department": "Information Technology", "last_updated": "2024-01"},
        "acl": {"departments": ["IT", "All"]}
    },
    {
        "id": "expense-reimbursement",
        "text": """AIT Expense Reimbursement Policy

Eligible Expenses:
- Business travel (flights, hotels, ground transportation)
- Client entertainment (meals, reasonable activities)
- Office supplies and equipment (pre-approved items only)
- Professional development (conferences, training, certifications)
- Mobile phone and internet (up to $100/month for remote workers)

Expense Limits:
- Meals: $75 per day for domestic, $100 per day for international
- Hotels: Up to $250/night in major cities, $150/night elsewhere
- Rental cars: Economy or mid-size only, unless business justification provided
- Client entertainment: Requires manager pre-approval over $200

Submission Process:
1. Log into expense portal: https://expenses.ait.com
2. Upload itemized receipts (required for all expenses over $25)
3. Categorize each expense correctly
4. Add business justification for entertainment expenses
5. Submit within 30 days of expense date
6. Manager approves within 5 business days
7. Finance processes within 10 business days
8. Reimbursement via direct deposit

Required Documentation:
- Original itemized receipts (photos acceptable)
- Credit card statements NOT sufficient
- For travel: boarding passes, hotel invoices, taxi receipts
- For entertainment: list of attendees and business purpose

Non-Reimbursable Expenses:
- Personal meals, entertainment, or travel
- Alcohol purchases (except client entertainment with approval)
- Upgrades to premium travel classes without VP approval
- Expenses older than 60 days
- Items without valid receipts

Late Submissions:
- 30-60 days: Requires manager override approval
- Over 60 days: Not reimbursable without CFO exception

Questions: Contact Finance at finance@ait.com or Extension 4600""",
        "metadata": {"category": "Finance", "department": "Finance", "effective_date": "2024-01-01"},
        "acl": {"departments": ["Finance", "All"]}
    },
    {
        "id": "remote-work-policy",
        "text": """AIT Remote Work Policy

Eligibility:
- Employees with 6+ months tenure
- Performance rating of "Meets Expectations" or higher
- Role suitable for remote work (as determined by manager)
- Manager approval required

Remote Work Options:
1. Fully Remote: Work from home 5 days/week
2. Hybrid: 2-3 days in office, remainder remote
3. Flexible: Ad-hoc remote days with manager approval

Equipment Provided:
- Company laptop (Dell or MacBook based on role)
- Monitor, keyboard, mouse (upon request)
- Headset for calls
- VPN access and required software licenses
- Monthly stipend: $50 for internet/utilities

Employee Responsibilities:
- Maintain dedicated workspace with reliable internet (minimum 25 Mbps)
- Available during core hours: 10 AM - 3 PM local time
- Respond to emails/messages within 2 hours during business hours
- Attend all scheduled meetings via video
- Keep manager informed of schedule changes

Security Requirements:
- Use company VPN for all work activities
- Enable full-disk encryption on devices
- Never use public WiFi without VPN
- Secure physical workspace (no unauthorized access)
- Report security incidents immediately to security@ait.com

In-Office Requirements:
- Hybrid workers: Minimum 2 days/week in assigned office
- All-hands meetings: Quarterly (attendance mandatory)
- Team events: Monthly (encouraged but flexible)
- Performance reviews: In-person preferred

Workspace Ergonomics:
- Ergonomic assessment available via HR
- Furniture reimbursement up to $300 (requires receipts)
- Standing desk converters available through IT portal

Time Tracking:
- Use Workday for clock in/out
- Break policies same as in-office employees
- Overtime requires manager pre-approval

Termination of Remote Work:
- Manager may revoke with 30 days notice for performance issues
- Company reserves right to modify policy with 60 days notice
- Return-to-office requires 2 weeks notice

Apply for Remote Work:
- Submit request via HR portal: https://hr.ait.com/remote
- Include business justification and proposed schedule
- Manager approval required within 10 business days
- HR sends formal approval letter

Contact: Remote Work Team - remotework@ait.com - Extension 4550""",
        "metadata": {"category": "HR", "department": "Human Resources", "policy_version": "3.2"},
        "acl": {"departments": ["HR", "All"]}
    },
    {
        "id": "security-incident-response",
        "text": """AIT Security Incident Response Procedure

IMMEDIATE ACTIONS - If You Suspect a Security Incident:
1. DO NOT PANIC or take rash actions
2. DISCONNECT affected device from network (if safe to do so)
3. PRESERVE evidence - do not delete files or clear logs
4. CONTACT Security Team immediately: security@ait.com or Emergency Hotline: +1-800-555-SECURE
5. DOCUMENT what happened, when, and what you observed

What Constitutes a Security Incident:
- Suspected malware, ransomware, or virus infection
- Unauthorized access to systems or data
- Phishing email that you clicked on
- Lost or stolen company device (laptop, phone, badge)
- Data breach or accidental data exposure
- Suspicious login attempts or account compromise
- Social engineering attempt or impersonation

Reporting Channels:
- Email: security@ait.com (monitored 24/7)
- Phone: +1-800-555-SECURE (24/7 hotline)
- Portal: https://security.ait.com/report
- In-person: Security Operations Center, Building A, Floor 2

Information to Provide:
- Your name, department, contact info
- Date and time of incident
- Description of what happened
- Systems or data affected
- Actions you've already taken
- Any evidence (screenshots, emails, logs)

Response Timeline:
- Critical incidents (data breach, ransomware): Immediate response
- High priority (account compromise, malware): Within 30 minutes
- Medium priority (suspicious activity): Within 2 hours  
- Low priority (policy questions): Within 24 hours

Security Team Actions:
1. Incident assessment and classification
2. Containment and isolation of affected systems
3. Evidence collection and forensic analysis
4. Remediation and recovery
5. Post-incident review and lessons learned
6. Communication to affected parties if required

Your Responsibilities:
- Report incidents promptly - do not wait
- Cooperate fully with security investigation
- Do not discuss incident publicly or on social media
- Follow security team instructions
- Complete mandatory incident response training annually

Prevention Best Practices:
- Keep systems and software updated
- Use strong, unique passwords + MFA everywhere
- Be cautious of phishing emails and suspicious links
- Lock your screen when away (Windows+L or Cmd+Ctrl+Q)
- Encrypt sensitive data before sharing
- Use approved cloud storage only (OneDrive, SharePoint)
- Report suspicious activity immediately

Non-Retaliation Policy:
- Good-faith reporting is always protected
- No negative consequences for reporting security concerns
- We encourage proactive security awareness

Training:
- Annual security awareness training (required)
- Phishing simulation tests (quarterly)
- Incident response drills (bi-annually)
- On-demand training at https://training.ait.com

Contact Security Team:
- Email: security@ait.com
- Emergency: +1-800-555-SECURE (24/7)
- Non-urgent: Extension 4700
- Office: Building A, 2nd Floor, Room 220""",
        "metadata": {"category": "Security", "department": "Information Security", "classification": "Internal"},
        "acl": {"departments": ["Security", "IT", "All"]}
    }
]
