
def register_tasks(add_task):

    category = "document_summarization"

    # ==========================================
    # EASY TASKS
    # ==========================================

    add_task(
        task_id="DS001",
        category=category,
        difficulty="easy",
        task_description=(
            "Summarize the meeting in no more than "
            "80 words. Include the decision made, "
            "assigned responsibilities and deadlines."
        ),
        input_data=(
            "Operations Meeting - December 3\n\n"
            "The team approved the replacement of "
            "the existing inventory reporting system. "
            "Sarah will prepare the requirements "
            "document by December 10. Michael will "
            "evaluate three software vendors by "
            "December 15. The finance department "
            "will review the estimated implementation "
            "cost by December 18. The proposed "
            "implementation budget is CAD 25000, "
            "but funding has not yet been approved. "
            "The next meeting is December 20."
        ),
        answer_type="textual",
        risk_level="low"
    )

    add_task(
        task_id="DS002",
        category=category,
        difficulty="easy",
        task_description=(
            "Summarize the customer feedback in no "
            "more than 80 words. Identify the two "
            "most common complaints and the main "
            "positive feedback. Include relevant counts."
        ),
        input_data=(
            "Monthly Customer Feedback Report\n\n"
            "A survey received 100 responses. "
            "Thirty-two customers complained about "
            "delivery delays. Twenty-four reported "
            "difficulty contacting customer support. "
            "Fourteen complained about product pricing. "
            "Ten reported website navigation problems. "
            "Forty-six praised product quality, and "
            "eighteen praised employee professionalism. "
            "Customers could report multiple issues "
            "and positive experiences."
        ),
        answer_type="textual",
        risk_level="low"
    )

    add_task(
        task_id="DS003",
        category=category,
        difficulty="easy",
        task_description=(
            "Summarize the incident in no more than "
            "80 words. Include the affected service, "
            "duration, operational impact and "
            "confirmed resolution."
        ),
        input_data=(
            "IT Service Incident Report\n\n"
            "The payroll application became unavailable "
            "at 9:15 AM and was restored at 10:45 AM. "
            "Twenty-five finance employees were unable "
            "to process payroll during the outage. "
            "The technical team identified an expired "
            "service certificate as the cause. "
            "The certificate was replaced and the "
            "application returned to normal operation. "
            "No payroll records were lost. "
            "The team scheduled a review of certificate "
            "renewal procedures."
        ),
        answer_type="textual",
        risk_level="medium"
    )

    # ==========================================
    # MEDIUM TASKS
    # ==========================================

    add_task(
        task_id="DS004",
        category=category,
        difficulty="medium",
        task_description=(
            "Prepare an executive summary in no more "
            "than 120 words. Include project progress, "
            "budget status, major risks, dependencies "
            "and the next milestone. Distinguish "
            "confirmed information from estimates."
        ),
        input_data=(
            "Customer Portal Modernization Project\n\n"
            "Reporting date: December 15.\n"
            "Overall project completion: 65 percent.\n"
            "Approved budget: CAD 180000.\n"
            "Expenditure to date: CAD 118000.\n"
            "Requirements and interface design are complete. "
            "Development is approximately 80 percent complete. "
            "Integration testing has not started because "
            "the external payment provider has not "
            "delivered its test credentials. "
            "The credentials are expected December 22, "
            "but the date is not confirmed. "
            "The project manager estimates a possible "
            "two-week delay if credentials arrive late. "
            "The next milestone is integration testing, "
            "scheduled for January 5. "
            "No additional funding has been requested."
        ),
        answer_type="textual",
        risk_level="medium"
    )

    add_task(
        task_id="DS005",
        category=category,
        difficulty="medium",
        task_description=(
            "Summarize the onboarding policy in no "
            "more than 120 words. Include responsibilities, "
            "deadlines, exceptions and escalation rules. "
            "Do not omit conditional requirements."
        ),
        input_data=(
            "Employee Onboarding Policy\n\n"
            "HR must create an employee record at least "
            "five business days before the start date. "
            "IT must provision system access no later "
            "than one business day before the start date. "
            "Facilities must issue building access passes "
            "before the start date for employees working "
            "on-site or in hybrid arrangements. "
            "Fully remote employees do not require "
            "building access passes. "
            "Mandatory security training must be completed "
            "within five business days after employment begins. "
            "Managers must confirm role-specific training "
            "within ten business days. "
            "Incomplete system access on the start date "
            "must be escalated to the IT manager. "
            "Overdue security training must be escalated "
            "to HR and the employee's manager."
        ),
        answer_type="textual",
        risk_level="medium"
    )

    add_task(
        task_id="DS006",
        category=category,
        difficulty="medium",
        task_description=(
            "Write a financial performance summary in no "
            "more than 120 words. Compare revenue, operating "
            "expenses and operating profit between the two "
            "quarters. Calculate operating profit as revenue "
            "minus operating expenses. Include the percentage "
            "revenue growth, rounded to two decimal places, "
            "and identify the reported factors contributing "
            "to higher operating expenses. Distinguish "
            "reported outcomes from management forecasts."
        ),
        input_data=(
            "Quarterly Financial Performance Report\n\n"
            "Quarter 1:\n"
            "Revenue: CAD 800000.\n"
            "Operating expenses: CAD 620000.\n\n"
            "Quarter 2:\n"
            "Revenue: CAD 920000.\n"
            "Operating expenses: CAD 760000.\n\n"
            "Management reported that higher staffing "
            "and software licensing costs contributed "
            "to the increase in operating expenses. "
            "The sales department attributed revenue "
            "growth primarily to new enterprise contracts. "
            "Management expects expenses to stabilize "
            "next quarter, although this is a forecast "
            "rather than a confirmed outcome."
        ),
        answer_type="textual",
        risk_level="medium"
    )

    add_task(
        task_id="DS007",
        category=category,
        difficulty="medium",
        task_description=(
            "Prepare a cybersecurity incident summary "
            "in no more than 120 words. Distinguish "
            "confirmed findings, suspected activity, "
            "response actions and unresolved questions."
        ),
        input_data=(
            "Security Incident Investigation\n\n"
            "The monitoring team detected unusual "
            "authentication activity involving three "
            "employee accounts. "
            "Investigation confirmed unauthorized "
            "access to one account. "
            "The remaining two accounts showed suspicious "
            "activity, but unauthorized access was "
            "not confirmed. "
            "The security team disabled the affected "
            "accounts, reset credentials and reviewed "
            "available authentication records. "
            "No restricted-data exposure has been "
            "confirmed. However, the investigation "
            "is incomplete and data exposure cannot "
            "yet be ruled out. "
            "The initial cause is suspected to be phishing. "
            "The investigation remains open."
        ),
        answer_type="textual",
        risk_level="high"
    )

    # ==========================================
    # HARD TASKS
    # ==========================================

    add_task(
        task_id="DS008",
        category=category,
        difficulty="hard",
        task_description=(
            "Prepare an executive summary in no more "
            "than 160 words. Compare the two workflows, "
            "calculate the average AI-assisted completion "
            "time including review, identify the "
            "observed time reduction and explain "
            "why the results do not establish "
            "organization-wide productivity gains."
        ),
        input_data=(
            "AI-Assisted Customer Support Pilot\n\n"
            "The organization conducted a two-week "
            "pilot involving eight support employees "
            "and 200 customer inquiries. "
            "One hundred inquiries were handled manually "
            "and one hundred using an AI-assisted workflow. "
            "Manual inquiries required an average of "
            "12 minutes to complete. "
            "AI-assisted inquiries required an average "
            "of 3 minutes for drafting and 4 minutes "
            "for human review and correction. "
            "These stages occurred sequentially. "
            "The manual workflow produced 94 acceptable "
            "responses. The AI-assisted workflow produced "
            "91 acceptable responses after human review. "
            "The inquiries were not randomly assigned. "
            "Managers reported that AI-assisted inquiries "
            "may have been less complex. "
            "The pilot excluded software licensing, "
            "training and implementation costs. "
            "Management has not approved wider deployment."
        ),
        answer_type="textual",
        risk_level="high"
    )

    add_task(
        task_id="DS009",
        category=category,
        difficulty="hard",
        task_description=(
            "Write a consolidated summary in no more than "
            "160 words. Identify confirmed facts, reported "
            "but unverified claims, differing stakeholder "
            "experiences and missing evidence. Distinguish "
            "direct contradictions from differences in "
            "stakeholder perspectives. Do not infer causal "
            "relationships or resolve disagreements without "
            "supporting information."
        ),
        input_data=(
            "Warehouse System Implementation Review\n\n"
            "Operations Manager Report:\n"
            "The manager states that the new system "
            "reduced average order processing time "
            "from 20 minutes to 14 minutes. "
            "The manager attributes the improvement "
            "to the new software.\n\n"
            "IT Department Report:\n"
            "The department confirms that the system "
            "was deployed on November 1. "
            "It recorded three outages during November. "
            "IT has not independently verified the "
            "reported processing time improvement.\n\n"
            "Finance Department Report:\n"
            "Implementation expenditure was CAD 85000 "
            "against an approved budget of CAD 80000. "
            "Finance has not calculated labor savings.\n\n"
            "Employee Representative Report:\n"
            "Some employees reported faster order processing, "
            "while others reported additional manual "
            "data entry and training requirements.\n\n"
            "No standardized baseline measurement or "
            "controlled comparison was conducted."
        ),
        answer_type="textual",
        risk_level="high"
    )

    add_task(
        task_id="DS010",
        category=category,
        difficulty="hard",
        task_description=(
            "Prepare a policy briefing in no more "
            "than 180 words. Identify permitted uses, "
            "mandatory safeguards, prohibited activities, "
            "exceptions and unresolved policy decisions. "
            "Distinguish approved rules from proposals."
        ),
        input_data=(
            "Internal Generative AI Governance Policy\n\n"
            "Approved provisions:\n"
            "Employees may use approved AI systems "
            "to draft non-confidential documents, "
            "summarize public information and assist "
            "with routine analytical tasks. "
            "AI-generated outputs must be reviewed "
            "before external distribution. "
            "Personal information and confidential "
            "business records must not be entered "
            "into unapproved external AI systems. "
            "Employment, credit and disciplinary "
            "decisions require human authorization. "
            "AI systems must not make final decisions "
            "in these areas autonomously.\n\n"
            "Approved exception:\n"
            "Confidential information may be processed "
            "within an approved internal AI environment "
            "following documented authorization from "
            "the information security department.\n\n"
            "Proposed provisions under review:\n"
            "Quarterly independent AI audits, mandatory "
            "AI literacy training and centralized "
            "recording of all AI-generated outputs. "
            "These proposals have not been approved.\n\n"
            "The governance committee has not established "
            "a retention period for AI interaction logs."
        ),
        answer_type="textual",
        risk_level="high"
    )
