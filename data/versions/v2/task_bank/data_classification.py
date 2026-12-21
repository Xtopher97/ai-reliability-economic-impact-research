
def register_tasks(add_task):

    category = "data_classification"

    # ==========================================
    # EASY TASKS
    # ==========================================

    add_task(
        task_id="DC001",
        category=category,
        difficulty="easy",
        task_description=(
            "Classify each customer into the appropriate "
            "segment using annual spending. Return the "
            "customer ID and assigned segment."
        ),
        input_data=(
            "Classification rules:\n"
            "Bronze: spending below CAD 1000\n"
            "Silver: spending from CAD 1000 to "
            "less than CAD 5000\n"
            "Gold: spending of CAD 5000 or more\n\n"
            "Customer records:\n"
            "C001: 850\n"
            "C002: 3200\n"
            "C003: 7500\n"
            "C004: 1000\n"
            "C005: 5000\n"
            "C006: 4999"
        ),
        answer_type="classification",
        risk_level="low"
    )

    add_task(
        task_id="DC002",
        category=category,
        difficulty="easy",
        task_description=(
            "Classify each transaction using the "
            "provided transaction codes. Return the "
            "transaction ID and category."
        ),
        input_data=(
            "Classification rules:\n"
            "PAY: Payroll\n"
            "SUP: Supplier Payment\n"
            "REV: Sales Revenue\n"
            "REF: Customer Refund\n"
            "Any other code: Unclassified\n\n"
            "Transactions:\n"
            "T001: PAY, CAD 2500\n"
            "T002: REV, CAD 8500\n"
            "T003: SUP, CAD 1200\n"
            "T004: REF, CAD 350\n"
            "T005: XYZ, CAD 500\n"
            "T006: REV, CAD 900"
        ),
        answer_type="classification",
        risk_level="low"
    )

    add_task(
        task_id="DC003",
        category=category,
        difficulty="easy",
        task_description=(
            "Assign a priority to each IT support "
            "ticket using the provided rules. "
            "Return the ticket ID and priority."
        ),
        input_data=(
            "Priority rules:\n"
            "P1: Organization-wide service outage\n"
            "P2: Department-wide service outage\n"
            "P3: Individual user unable to work\n"
            "P4: General request or minor issue\n\n"
            "Tickets:\n"
            "IT001: Email unavailable company-wide\n"
            "IT002: Finance system unavailable to the entire finance department\n"
            "IT003: One employee cannot access their workstation and is unable to work\n"
            "IT004: Request for a new keyboard\n"
            "IT005: Entire company network unavailable\n"
            "IT006: Request for software instructions"
        ),
        answer_type="classification",
        risk_level="medium"
    )

    # ==========================================
    # MEDIUM TASKS
    # ==========================================

    add_task(
        task_id="DC004",
        category=category,
        difficulty="medium",
        task_description=(
            "Determine training program eligibility "
            "for each employee. Apply all conditions "
            "and return the employee ID, classification "
            "and reason."
        ),
        input_data=(
            "Eligibility rules:\n"
            "Eligible: at least 6 months of service, "
            "performance score of at least 3.5, "
            "and no active disciplinary action.\n"
            "Pending Review: any required information "
            "is missing. This rule takes precedence.\n"
            "Not Eligible: one or more eligibility "
            "conditions are not satisfied.\n\n"
            "Employee records:\n"
            "E001: 8 months, score 4.1, no action\n"
            "E002: 4 months, score 4.5, no action\n"
            "E003: 12 months, score 3.2, no action\n"
            "E004: 9 months, score 4.0, active action\n"
            "E005: 6 months, score 3.5, no action\n"
            "E006: 10 months, score missing, no action\n"
            "E007: 3 months, score missing, active action"
        ),
        answer_type="classification",
        risk_level="medium"
    )

    add_task(
        task_id="DC005",
        category=category,
        difficulty="medium",
        task_description=(
            "Classify suppliers according to the "
            "provided risk rules. Apply the highest "
            "applicable risk level and explain "
            "each classification."
        ),
        input_data=(
            "High Risk: defect rate above 8 percent "
            "OR on-time delivery below 80 percent.\n"
            "Medium Risk: defect rate above 3 percent "
            "OR on-time delivery below 95 percent.\n"
            "Low Risk: all remaining suppliers.\n\n"
            "Supplier records:\n"
            "S001: defects 2%, delivery 98%\n"
            "S002: defects 5%, delivery 96%\n"
            "S003: defects 9%, delivery 99%\n"
            "S004: defects 1%, delivery 75%\n"
            "S005: defects 3%, delivery 95%\n"
            "S006: defects 8%, delivery 80%\n"
            "S007: defects 4%, delivery 90%"
        ),
        answer_type="classification",
        risk_level="medium"
    )

    add_task(
        task_id="DC006",
        category=category,
        difficulty="medium",
        task_description=(
            "Route each customer complaint to exactly "
            "one department. Apply the stated priority "
            "order when multiple categories match."
        ),
        input_data=(
            "Routing rules in descending priority:\n"
            "1. Security: suspected fraud or "
            "unauthorized account access.\n"
            "2. Billing: incorrect charges or refunds.\n"
            "3. Technical Support: software or "
            "application malfunction.\n"
            "4. Logistics: delivery or shipping issues.\n"
            "5. Customer Service: all other complaints.\n\n"
            "Complaints:\n"
            "CP001: Charged twice for one order.\n"
            "CP002: Application crashes during login.\n"
            "CP003: Package arrived three days late.\n"
            "CP004: Unauthorized login and incorrect charge.\n"
            "CP005: Refund missing and application crashes.\n"
            "CP006: Delivery delayed and incorrect charge.\n"
            "CP007: Employee was rude during a call."
        ),
        answer_type="classification",
        risk_level="medium"
    )

    add_task(
        task_id="DC007",
        category=category,
        difficulty="medium",
        task_description=(
            "Classify each information asset using "
            "the organization's data sensitivity policy. "
            "Apply the highest applicable classification."
        ),
        input_data=(
            "Classification hierarchy:\n"
            "Restricted: passwords, private encryption "
            "keys, government identification numbers "
            "or personal medical records.\n"
            "Confidential: non-public financial data, "
            "employee salaries or customer contact data.\n"
            "Internal: non-public operational procedures "
            "or internal announcements.\n"
            "Public: information approved for publication.\n\n"
            "Information assets:\n"
            "D001: Published annual report\n"
            "D002: Non-public employee handbook containing routine operational procedures only\n"
            "D003: Employee salary spreadsheet\n"
            "D004: Customer medical history\n"
            "D005: Public product brochure\n"
            "D006: Customer contact list\n"
            "D007: Internal guide containing a password\n"
            "D008: Unpublished quarterly financial report"
        ),
        answer_type="classification",
        risk_level="high"
    )

    # ==========================================
    # HARD TASKS
    # ==========================================

    add_task(
        task_id="DC008",
        category=category,
        difficulty="hard",
        task_description=(
            "Apply the fictional loan screening policy "
            "to each application. Evaluate the rules in "
            "the stated order and assign exactly one "
            "classification using the first matching rule. "
            "Return the application ID, classification "
            "and all applicable reasons within the "
            "selected rule only. Do not evaluate lower "
            "priority rules after a match. Do not introduce "
            "additional lending criteria."
        ),
        input_data=(
            "Apply these rules in order:\n"
            "1. Incomplete: any required field is missing.\n"
            "2. Decline: credit score below 600, "
            "annual income below CAD 30000, "
            "or debt-to-income ratio above 50%.\n"
            "3. Manual Review: credit score from 600 "
            "to 679 inclusive, debt-to-income ratio "
            "above 35%, or loan amount above CAD 50000.\n"
            "4. Approve: all remaining applications.\n\n"
            "Fields: credit score, annual income, "
            "debt-to-income ratio, loan amount.\n\n"
            "L001: 720, 65000, 28%, 25000\n"
            "L002: 590, 80000, 20%, 15000\n"
            "L003: 650, 45000, 30%, 20000\n"
            "L004: 710, 55000, 45%, 30000\n"
            "L005: 750, 90000, 25%, 60000\n"
            "L006: 680, 30000, 35%, 50000\n"
            "L007: 760, missing, 20%, 15000\n"
            "L008: 640, 28000, 55%, 60000\n"
            "L009: 580, missing, 55%, 20000"
        ),
        answer_type="classification",
        risk_level="high"
    )

    add_task(
        task_id="DC009",
        category=category,
        difficulty="hard",
        task_description=(
            "Classify each cybersecurity incident "
            "using the supplied severity policy. "
            "Return the incident ID, severity and "
            "the rule supporting your decision. "
            "Do not infer facts not supplied."
        ),
        input_data=(
            "Apply the highest applicable severity:\n"
            "Critical: confirmed restricted-data exposure "
            "or organization-wide service disruption.\n"
            "High: confirmed unauthorized access, "
            "confirmed malware infection, or "
            "department-wide service disruption.\n"
            "Medium: suspected phishing, suspicious "
            "login activity, or an unexploited vulnerability.\n"
            "Low: routine security alert with no "
            "identified threat.\n\n"
            "Incidents:\n"
            "I001: Confirmed exposure of medical records designated as restricted data.\n"
            "I002: Malware confirmed on one workstation.\n"
            "I003: Suspected phishing email reported; no confirmed unauthorized access.\n"
            "I004: Routine alert; investigation found no threat.\n"
            "I005: Organization-wide network disruption.\n"
            "I006: Confirmed unauthorized account access; "
            "no restricted-data exposure confirmed.\n"
            "I007: Unexploited software vulnerability.\n"
            "I008: Department-wide disruption and suspected phishing.\n"
            "I009: Confirmed malware and restricted-data exposure."
        ),
        answer_type="classification",
        risk_level="high"
    )

    add_task(
        task_id="DC010",
        category=category,
        difficulty="hard",
        task_description=(
            "Classify each business process using "
            "the fictional AI automation policy. "
            "Return the process ID, classification "
            "and justification based only on the rules."
        ),
        input_data=(
            "Apply these rules in order:\n"
            "1. Insufficient Information: any required "
            "assessment field is missing.\n"
            "2. Human-Led: high decision risk or "
            "mandatory human approval.\n"
            "3. AI-Assisted: medium decision risk "
            "or unstructured input data.\n"
            "4. Automation Candidate: low risk, "
            "structured input, no mandatory human "
            "approval, and repetitive work.\n"
            "5. Human-Led: all remaining processes.\n\n"
            "Fields: risk, input structure, "
            "mandatory approval, repetitive work.\n\n"
            "P001: low, structured, no, yes\n"
            "P002: medium, structured, no, yes\n"
            "P003: high, structured, no, yes\n"
            "P004: low, unstructured, no, yes\n"
            "P005: low, structured, yes, yes\n"
            "P006: low, structured, no, no\n"
            "P007: medium, unstructured, no, yes\n"
            "P008: missing, structured, no, yes\n"
            "P009: high, unstructured, yes, yes\n"
            "P010: high, missing, yes, yes"
        ),
        answer_type="classification",
        risk_level="high"
    )
