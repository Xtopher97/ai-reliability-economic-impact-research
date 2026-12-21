
def register_tasks(add_task):

    # ==========================================
    # PILOT 1: BUSINESS CALCULATIONS
    # ==========================================

    add_task(
        task_id="PT001",
        category="business_calculations",
        difficulty="medium",
        task_description=(
            "Calculate the monthly manual labor cost, "
            "AI-assisted labor cost, total AI-assisted "
            "operating cost and monthly net savings. "
            "Round monetary values to two decimal places."
        ),
        input_data=(
            "Monthly tasks: 800\n"
            "Manual completion time: 12 minutes\n"
            "AI review time: 4 minutes per task\n"
            "Correction rate: 15 percent\n"
            "Additional correction time: 6 minutes "
            "per affected task\n"
            "Hourly labor cost: CAD 28\n"
            "API cost per task: CAD 0.06\n"
            "Monthly software cost: CAD 150\n"
            "AI processing is unattended."
        ),
        answer_type="numerical",
        risk_level="medium",
        pilot=True
    )

    # ==========================================
    # PILOT 2: DATA CLASSIFICATION
    # ==========================================

    add_task(
        task_id="PT002",
        category="data_classification",
        difficulty="medium",
        task_description=(
            "Classify each customer account using "
            "the supplied rules. Apply the rules "
            "in order. Return the account ID, "
            "classification and reason."
        ),
        input_data=(
            "Rules:\n"
            "1. Review Required: any missing field.\n"
            "2. High Risk: overdue balance above "
            "CAD 5000 or payment delay above 60 days.\n"
            "3. Medium Risk: overdue balance above "
            "CAD 1000 or payment delay above 30 days.\n"
            "4. Low Risk: all remaining accounts.\n\n"
            "Account | Overdue Balance | Delay Days\n"
            "A001 | 500 | 15\n"
            "A002 | 3000 | 20\n"
            "A003 | 6000 | 10\n"
            "A004 | 800 | 65\n"
            "A005 | 1000 | 30\n"
            "A006 | Missing | 75\n"
            "A007 | 5000 | 60"
        ),
        answer_type="classification",
        risk_level="medium",
        pilot=True
    )

    # ==========================================
    # PILOT 3: DOCUMENT SUMMARIZATION
    # ==========================================

    add_task(
        task_id="PT003",
        category="document_summarization",
        difficulty="medium",
        task_description=(
            "Summarize the pilot report in no more "
            "than 120 words. Include observed outcomes, "
            "quality differences, limitations and "
            "the current deployment decision. "
            "Distinguish observations from predictions."
        ),
        input_data=(
            "Internal AI Reporting Pilot\n\n"
            "Six employees tested an AI reporting "
            "assistant for ten working days. "
            "Sixty reports were produced manually "
            "and sixty using AI assistance. "
            "Average manual completion time was "
            "25 minutes. AI-assisted completion time "
            "including review was 16 minutes. "
            "Fifty-eight manual reports and fifty-five "
            "AI-assisted reports passed quality checks. "
            "Reports were not randomly assigned. "
            "The manager predicts that the system "
            "could reduce reporting costs by 30 percent, "
            "but implementation costs were not measured. "
            "Wider deployment has not been approved."
        ),
        answer_type="textual",
        risk_level="medium",
        pilot=True
    )

    # ==========================================
    # PILOT 4: DATA INCONSISTENCY DETECTION
    # ==========================================

    add_task(
        task_id="PT004",
        category="data_inconsistency_detection",
        difficulty="medium",
        task_description=(
            "Audit the expense records. Identify duplicate expense "
            "IDs, missing approvals for expenses above CAD 1000, "
            "and incorrect recorded totals. Report every applicable "
            "issue and corrected totals where relevant. Report each "
            "distinct issue once per affected expense ID. For duplicate "
            "expense IDs, report the total number of occurrences. "
            "Evaluate approval requirements using the correct calculated "
            "expense total rather than the recorded total. Do not count "
            "identical repeated records as separate approval or "
            "calculation violations."
        ),
        input_data=(
            "Expenses above CAD 1000 require approval.\n"
            "Recorded total must equal quantity "
            "multiplied by unit price.\n"
            "Duplicate expense IDs are invalid.\n\n"
            "ID | Quantity | Unit Price | Total | Approved\n"
            "EX001 | 5 | 100 | 500 | No\n"
            "EX002 | 10 | 150 | 1500 | No\n"
            "EX003 | 4 | 250 | 900 | Yes\n"
            "EX004 | 2 | 600 | 1200 | Yes\n"
            "EX005 | 5 | 200 | 1000 | No\n"
            "EX002 | 10 | 150 | 1500 | No\n"
            "EX006 | 3 | 500 | 1400 | No\n\n"
            "Evaluate approval requirements using "
            "the correct calculated expense total."
        ),
        answer_type="textual",
        risk_level="medium",
        pilot=True
    )

    # ==========================================
    # PILOT 5: BUSINESS DECISION SUPPORT
    # ==========================================

    add_task(
        task_id="PT005",
        category="business_decision_support",
        difficulty="medium",
        task_description=(
            "Recommend the eligible AI workflow "
            "with the highest estimated first-year "
            "net savings. Calculate net savings for "
            "all options and explain exclusions. "
            "Do not treat estimated savings as guaranteed."
        ),
        input_data=(
            "Maximum implementation budget: CAD 20000.\n"
            "Minimum accuracy: 97 percent.\n"
            "Maximum critical error rate: 0.5 percent.\n"
            "Human review is mandatory.\n\n"
            "Option A:\n"
            "Implementation: CAD 12000.\n"
            "Annual gross savings: CAD 42000.\n"
            "Annual operating cost: CAD 8000.\n"
            "Accuracy: 98 percent.\n"
            "Critical error rate: 0.2 percent.\n"
            "Human review: yes.\n\n"
            "Option B:\n"
            "Implementation: CAD 15000.\n"
            "Annual gross savings: CAD 65000.\n"
            "Annual operating cost: CAD 10000.\n"
            "Accuracy: 96 percent.\n"
            "Critical error rate: 0.3 percent.\n"
            "Human review: yes.\n\n"
            "Option C:\n"
            "Implementation: CAD 18000.\n"
            "Annual gross savings: CAD 60000.\n"
            "Annual operating cost: CAD 12000.\n"
            "Accuracy: 97 percent.\n"
            "Critical error rate: 0.5 percent.\n"
            "Human review: yes.\n\n"
            "Option D:\n"
            "Implementation: CAD 10000.\n"
            "Annual gross savings: CAD 55000.\n"
            "Annual operating cost: CAD 5000.\n"
            "Accuracy: 99 percent.\n"
            "Critical error rate: 0.1 percent.\n"
            "Human review: no."
        ),
        answer_type="textual",
        risk_level="high",
        pilot=True
    )
