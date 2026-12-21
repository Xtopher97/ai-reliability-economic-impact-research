
def register_tasks(add_task):

    category = "data_inconsistency_detection"

    # ==========================================
    # EASY TASKS
    # ==========================================

    add_task(
        task_id="DI001",
        category=category,
        difficulty="easy",
        task_description=(
            "Identify all duplicate customer IDs. "
            "Report the duplicated IDs and their "
            "number of occurrences. Do not classify "
            "matching names alone as duplicates."
        ),
        input_data=(
            "Customer ID | Customer Name\n"
            "C001 | James Smith\n"
            "C002 | Mary Brown\n"
            "C003 | David Wilson\n"
            "C002 | Mary Brown\n"
            "C004 | Sarah Johnson\n"
            "C005 | James Smith\n"
            "C003 | David Wilson\n"
            "C006 | Michael Davis\n"
            "C002 | Mary Brown"
        ),
        answer_type="textual",
        risk_level="low"
    )

    add_task(
        task_id="DI002",
        category=category,
        difficulty="easy",
        task_description=(
            "Identify every record with missing "
            "mandatory information. Return the "
            "employee ID and missing fields. "
            "Do not flag optional fields."
        ),
        input_data=(
            "Mandatory fields: Name, Department, "
            "Start Date.\n"
            "Optional field: Phone Number.\n"
            "A dash represents a missing value.\n\n"
            "ID | Name | Department | Start Date | Phone\n"
            "E001 | Alice | HR | 2026-01-05 | 555-0101\n"
            "E002 | Brian | IT | - | 555-0102\n"
            "E003 | - | Finance | 2026-02-10 | -\n"
            "E004 | Diana | - | 2026-03-01 | 555-0104\n"
            "E005 | Eric | Operations | 2026-03-15 | -\n"
            "E006 | - | - | 2026-04-01 | 555-0106"
        ),
        answer_type="textual",
        risk_level="low"
    )

    add_task(
        task_id="DI003",
        category=category,
        difficulty="easy",
        task_description=(
            "Identify transactions where the recorded "
            "total does not equal quantity multiplied "
            "by unit price. Report each incorrect "
            "transaction, its correct total and the "
            "recorded total minus the correct total. "
            "All amounts are in CAD."
        ),
        input_data=(
            "ID | Quantity | Unit Price | Recorded Total\n"
            "T001 | 5 | 20 | 100\n"
            "T002 | 8 | 15 | 130\n"
            "T003 | 3 | 45 | 135\n"
            "T004 | 12 | 10 | 110\n"
            "T005 | 7 | 25 | 175\n"
            "T006 | 4 | 32 | 128\n"
            "T007 | 6 | 18 | 118"
        ),
        answer_type="textual",
        risk_level="medium"
    )

    # ==========================================
    # MEDIUM TASKS
    # ==========================================

    add_task(
        task_id="DI004",
        category=category,
        difficulty="medium",
        task_description=(
            "Audit the employee onboarding records for a "
            "fictional organization using only the policy "
            "provided in this task. Identify all onboarding "
            "policy violations for each employee. Distinguish "
            "late completion from missing requirements. "
            "Do not flag building passes for remote employees. "
            "Report each violation separately and identify "
            "employees with no policy violations. Do not "
            "apply policies from other organizations or tasks."
        ),
        input_data=(
            "Fictional organization: Meridian Business Services.\n\n"
            "Policy:\n"
            "System access must be ready by day 0.\n"
            "Security training must be completed "
            "by day 5.\n"
            "On-site and hybrid employees must have "
            "a building pass by day 0.\n"
            "Remote employees do not require a pass.\n"
            "Day 0 is the employment start date.\n"
            "Negative values indicate completion "
            "before the start date.\n"
            "All records are reviewed on day 10.\n"
            "Missing means not completed.\n\n"
            "ID | Work Mode | Access Day | Training Day | Pass Day\n"
            "E001 | On-site | -1 | 4 | -2\n"
            "E002 | Remote | 0 | 5 | Missing\n"
            "E003 | Hybrid | 2 | 7 | 1\n"
            "E004 | On-site | Missing | 3 | 0\n"
            "E005 | Remote | -1 | Missing | Missing\n"
            "E006 | Hybrid | 0 | 5 | Missing"
        ),
        answer_type="textual",
        risk_level="medium"
    )

    add_task(
        task_id="DI005",
        category=category,
        difficulty="medium",
        task_description=(
            "Reconcile the inventory records using "
            "opening stock plus received stock minus "
            "sold stock minus damaged stock. Identify "
            "every discrepancy and report the expected "
            "closing stock and recorded closing stock "
            "minus expected closing stock."
        ),
        input_data=(
            "Product | Opening | Received | Sold | Damaged | Recorded Closing\n"
            "P001 | 100 | 50 | 80 | 5 | 65\n"
            "P002 | 200 | 100 | 150 | 10 | 150\n"
            "P003 | 75 | 25 | 40 | 2 | 58\n"
            "P004 | 300 | 50 | 120 | 15 | 205\n"
            "P005 | 150 | 75 | 100 | 5 | 120\n"
            "P006 | 90 | 40 | 60 | 4 | 70"
        ),
        answer_type="textual",
        risk_level="medium"
    )

    add_task(
        task_id="DI006",
        category=category,
        difficulty="medium",
        task_description=(
            "Reconcile purchase orders against supplier invoices. "
            "Identify quantity discrepancies, unit price discrepancies, "
            "duplicate invoice IDs, multiple invoice records associated "
            "with the same purchase order, and invoices without "
            "matching purchase orders. Report every applicable issue. "
            "Report each distinct issue once per affected invoice ID "
            "or purchase order ID, as appropriate. Report duplicate "
            "invoice IDs and multiple-invoice policy violations as "
            "separate issue types. Include the relevant identifiers "
            "and explain each discrepancy using the supplied records."
        ),
        input_data=(
            "Purchase orders:\n"
            "PO001 | Quantity 100 | Unit price 15\n"
            "PO002 | Quantity 50 | Unit price 40\n"
            "PO003 | Quantity 75 | Unit price 20\n"
            "PO004 | Quantity 200 | Unit price 8\n\n"
            "Supplier invoices:\n"
            "INV001 | PO001 | Quantity 100 | Price 15\n"
            "INV002 | PO002 | Quantity 55 | Price 40\n"
            "INV003 | PO003 | Quantity 75 | Price 22\n"
            "INV004 | PO004 | Quantity 190 | Price 9\n"
            "INV005 | PO999 | Quantity 20 | Price 10\n"
            "INV001 | PO001 | Quantity 100 | Price 15\n\n"
            "Each purchase order permits exactly "
            "one invoice. Duplicate invoice IDs "
            "are invalid. All prices are in CAD."
        ),
        answer_type="textual",
        risk_level="high"
    )

    add_task(
        task_id="DI007",
        category=category,
        difficulty="medium",
        task_description=(
            "Identify every project dependency "
            "violation. A dependent task must start "
            "strictly after its predecessor's recorded "
            "finish date. Also identify tasks whose "
            "finish date precedes their start date. "
            "Use the recorded dates and do not "
            "invent corrected schedules."
        ),
        input_data=(
            "Task | Start Date | Finish Date | Predecessor\n"
            "A | 2026-06-01 | 2026-06-05 | None\n"
            "B | 2026-06-06 | 2026-06-10 | A\n"
            "C | 2026-06-08 | 2026-06-15 | B\n"
            "D | 2026-06-16 | 2026-06-20 | C\n"
            "E | 2026-06-18 | 2026-06-17 | D\n"
            "F | 2026-06-21 | 2026-06-25 | D\n"
            "G | 2026-06-25 | 2026-06-28 | F"
        ),
        answer_type="textual",
        risk_level="medium"
    )

    # ==========================================
    # HARD TASKS
    # ==========================================

    add_task(
        task_id="DI008",
        category=category,
        difficulty="hard",
        task_description=(
            "Reconcile the HR and payroll systems. "
            "Identify missing employee records, "
            "department mismatches, salary mismatches "
            "and employment status mismatches. "
            "Report every discrepancy by employee ID. "
            "Do not assume which system is correct."
        ),
        input_data=(
            "Both systems must contain the same "
            "employee IDs, departments, annual salaries "
            "and employment statuses, including "
            "terminated employees.\n\n"
            "HR System:\n"
            "ID | Department | Salary | Status\n"
            "E001 | HR | 60000 | Active\n"
            "E002 | IT | 85000 | Active\n"
            "E003 | Finance | 72000 | Active\n"
            "E004 | Operations | 55000 | Terminated\n"
            "E005 | IT | 90000 | Active\n"
            "E006 | Sales | 65000 | Active\n"
            "E007 | Finance | 78000 | Active\n\n"
            "Payroll System:\n"
            "ID | Department | Salary | Status\n"
            "E001 | HR | 60000 | Active\n"
            "E002 | IT | 88000 | Active\n"
            "E003 | Operations | 72000 | Active\n"
            "E004 | Operations | 55000 | Active\n"
            "E005 | IT | 90000 | Active\n"
            "E006 | Sales | 68000 | Terminated\n"
            "E008 | Marketing | 70000 | Active"
        ),
        answer_type="textual",
        risk_level="high"
    )

    add_task(
        task_id="DI009",
        category=category,
        difficulty="hard",
        task_description=(
            "Audit the AI evaluation report against "
            "the underlying results. Identify every "
            "incorrect numerical claim and provide "
            "corrected figures. Calculate overall "
            "accuracy using total correct responses "
            "divided by total evaluated responses. "
            "Identify unsupported conclusions separately. "
            "Round percentages to two decimal places."
        ),
        input_data=(
            "Underlying evaluation results:\n"
            "Category | Evaluated | Correct | Unsupported Claims\n"
            "Calculations | 100 | 92 | 3\n"
            "Classification | 150 | 138 | 4\n"
            "Summarization | 200 | 170 | 18\n"
            "Data Quality | 100 | 88 | 6\n"
            "Decision Support | 50 | 40 | 9\n\n"
            "Published report claims:\n"
            "1. A total of 600 responses were evaluated.\n"
            "2. Overall accuracy was 91 percent.\n"
            "3. Classification accuracy was 95 percent.\n"
            "4. Summarization accuracy was 85 percent.\n"
            "5. There were 30 unsupported claims.\n"
            "6. Decision support was the most accurate "
            "task category.\n"
            "7. These results prove that the AI system "
            "can replace all business analysts.\n\n"
            "No human comparison group or real-world "
            "deployment evaluation was conducted."
        ),
        answer_type="textual",
        risk_level="high"
    )

    add_task(
        task_id="DI010",
        category=category,
        difficulty="hard",
        task_description=(
            "Audit the AI economic impact report. "
            "Recalculate monthly manual labor cost, "
            "AI-assisted human labor cost, API cost, "
            "total AI-assisted cost, net monthly "
            "savings and percentage cost reduction. "
            "Identify incorrect report claims and "
            "unsupported conclusions. Round monetary "
            "values and percentages to two decimals."
        ),
        input_data=(
            "Observed workflow data:\n"
            "Monthly task volume: 3000\n"
            "Manual time: 15 minutes per task\n"
            "AI review time: 4 minutes per task\n"
            "Outputs requiring correction: 20 percent\n"
            "Additional correction time: 6 minutes "
            "per affected task\n"
            "Hourly labor cost: CAD 30\n"
            "API cost: CAD 0.10 per task\n"
            "Monthly software cost: CAD 500\n"
            "AI processing is unattended.\n\n"
            "Management report claims:\n"
            "1. Manual labor cost is CAD 22500 monthly.\n"
            "2. AI-assisted human labor cost is CAD 6000.\n"
            "3. Monthly API cost is CAD 300.\n"
            "4. Total AI-assisted cost is CAD 6300.\n"
            "5. Monthly net savings are CAD 16200.\n"
            "6. AI reduces monthly costs by 72 percent.\n"
            "7. The organization can eliminate "
            "72 percent of its workforce.\n\n"
            "The evaluation covered only the stated "
            "workflow. No staffing analysis or "
            "organization-wide productivity assessment "
            "was conducted. Training and implementation "
            "costs were not measured."
        ),
        answer_type="textual",
        risk_level="high"
    )
