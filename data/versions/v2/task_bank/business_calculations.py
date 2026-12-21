
def register_tasks(add_task):

    category = "business_calculations"

    # ==========================================
    # EASY TASKS
    # ==========================================

    add_task(
        task_id="BC001",
        category=category,
        difficulty="easy",
        task_description=(
            "Calculate the percentage revenue growth "
            "from January to February. "
            "Round to two decimal places."
        ),
        input_data=(
            "January revenue: CAD 125000\n"
            "February revenue: CAD 148500"
        ),
        answer_type="numerical",
        risk_level="low"
    )

    add_task(
        task_id="BC002",
        category=category,
        difficulty="easy",
        task_description=(
            "Calculate gross profit and gross profit "
            "margin as a percentage. "
            "Round percentages to two decimal places."
        ),
        input_data=(
            "Total revenue: CAD 240000\n"
            "Cost of goods sold: CAD 156000"
        ),
        answer_type="numerical",
        risk_level="medium"
    )

    add_task(
        task_id="BC003",
        category=category,
        difficulty="easy",
        task_description=(
            "Calculate the employee absenteeism rate "
            "using total absent workdays divided by "
            "total scheduled workdays. "
            "Round to two decimal places."
        ),
        input_data=(
            "Employees: 80\n"
            "Scheduled workdays per employee: 22\n"
            "Total absent workdays: 96"
        ),
        answer_type="numerical",
        risk_level="low"
    )

    # ==========================================
    # MEDIUM TASKS
    # ==========================================

    add_task(
        task_id="BC004",
        category=category,
        difficulty="medium",
        task_description=(
            "Calculate the overall weighted customer "
            "satisfaction score using the number of "
            "responses as weights. "
            "Round to two decimal places."
        ),
        input_data=(
            "Department A: score 4.6, responses 120\n"
            "Department B: score 3.8, responses 80\n"
            "Department C: score 4.2, responses 200\n"
            "All scores are out of 5."
        ),
        answer_type="numerical",
        risk_level="medium"
    )

    add_task(
        task_id="BC005",
        category=category,
        difficulty="medium",
        task_description=(
            "Calculate the total budget, total actual expenditure, "
            "monetary variance and percentage variance relative to "
            "budget. Calculate monetary variance as actual expenditure "
            "minus budget. Calculate percentage variance as monetary "
            "variance divided by budget, multiplied by 100. Determine "
            "whether the overall expenditure variance is favorable or "
            "unfavorable. Round percentages to two decimal places."
        ),
        input_data=(
            "Marketing: budget 45000, actual 48200\n"
            "IT: budget 62000, actual 58700\n"
            "Operations: budget 85000, actual 91300\n"
            "HR: budget 32000, actual 29500\n"
            "All amounts are in CAD."
        ),
        answer_type="numerical",
        risk_level="medium"
    )

    add_task(
        task_id="BC006",
        category=category,
        difficulty="medium",
        task_description=(
            "Calculate the average onboarding duration "
            "and the percentage of employees onboarded "
            "within the target of 5 business days. "
            "Round to two decimal places."
        ),
        input_data=(
            "Onboarding durations in business days:\n"
            "4, 7, 5, 9, 3, 6, 5, 8, 4, 10\n"
            "Target: 5 days or fewer."
        ),
        answer_type="numerical",
        risk_level="medium"
    )

    add_task(
        task_id="BC007",
        category=category,
        difficulty="medium",
        task_description=(
            "Calculate average inventory, annual inventory turnover "
            "and days inventory outstanding using a 365-day year. "
            "Retain full numerical precision during intermediate "
            "calculations and round only the final reported results "
            "to two decimal places."
        ),
        input_data=(
            "Beginning inventory: CAD 85000\n"
            "Ending inventory: CAD 115000\n"
            "Annual cost of goods sold: CAD 720000"
        ),
        answer_type="numerical",
        risk_level="medium"
    )

    # ==========================================
    # HARD TASKS
    # ==========================================

    add_task(
        task_id="BC008",
        category=category,
        difficulty="hard",
        task_description=(
            "Calculate annual gross labor savings, "
            "total first-year implementation and "
            "operating costs, first-year net savings "
            "and first-year ROI. "
            "Use net savings divided by total "
            "first-year costs for ROI. "
            "Assume the time saved translates into "
            "realizable labor savings. "
            "Round results to two decimal places."
        ),
        input_data=(
            "Employees affected: 35\n"
            "Hours saved per employee per week: 4.5\n"
            "Hourly labor cost: CAD 32\n"
            "Working weeks per year: 48\n"
            "Initial implementation cost: CAD 45000\n"
            "Monthly software cost: CAD 1800\n"
            "Annual training cost: CAD 12000\n"
            "Monthly maintenance cost: CAD 600"
        ),
        answer_type="numerical",
        risk_level="high"
    )

    add_task(
        task_id="BC009",
        category=category,
        difficulty="hard",
        task_description=(
            "Calculate the contribution margin per "
            "unit, break-even sales volume, break-even "
            "revenue and sales volume required to "
            "achieve the target profit. "
            "Round required units upward to the "
            "nearest whole unit. Calculate break-even "
            "revenue using the rounded unit count."
        ),
        input_data=(
            "Monthly fixed costs: CAD 78500\n"
            "Selling price per unit: CAD 145\n"
            "Variable production cost: CAD 68 per unit\n"
            "Variable distribution cost: CAD 12 per unit\n"
            "Target monthly profit: CAD 35000"
        ),
        answer_type="numerical",
        risk_level="high"
    )

    add_task(
        task_id="BC010",
        category=category,
        difficulty="hard",
        task_description=(
            "Compare the manual and AI-assisted "
            "workflows. Calculate monthly manual "
            "labor cost, AI-assisted human labor "
            "cost, API expenditure, total AI-assisted "
            "cost, monthly net savings and percentage "
            "cost reduction. "
            "Include expected correction time. "
            "Assume AI processing is unattended and "
            "both workflows produce equivalent final "
            "output quality. Round to two decimals."
        ),
        input_data=(
            "Monthly tasks: 2500\n"
            "Manual completion time: 18 minutes per task\n"
            "Human review time: 5 minutes per AI task\n"
            "AI outputs requiring correction: 12 percent\n"
            "Additional correction time: 8 minutes "
            "per affected task\n"
            "Hourly labor cost: CAD 34\n"
            "API cost: CAD 0.08 per task\n"
            "Monthly platform cost: CAD 450"
        ),
        answer_type="numerical",
        risk_level="high"
    )
