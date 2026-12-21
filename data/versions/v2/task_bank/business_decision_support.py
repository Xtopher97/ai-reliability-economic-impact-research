
def register_tasks(add_task):

    category = "business_decision_support"

    # ==========================================
    # EASY TASKS
    # ==========================================

    add_task(
        task_id="BD001",
        category=category,
        difficulty="easy",
        task_description=(
            "Recommend the lowest-cost supplier that "
            "satisfies all mandatory requirements. "
            "Explain why the other suppliers are "
            "not selected."
        ),
        input_data=(
            "Mandatory requirements:\n"
            "Delivery time: no more than 5 days.\n"
            "Defect rate: no more than 2 percent.\n"
            "Maximum order cost: CAD 10000.\n\n"
            "Supplier | Cost | Delivery Days | Defect Rate\n"
            "A | 8500 | 7 | 1%\n"
            "B | 9200 | 4 | 1.5%\n"
            "C | 7800 | 3 | 3%\n"
            "D | 9800 | 5 | 2%"
        ),
        answer_type="textual",
        risk_level="medium"
    )

    add_task(
        task_id="BD002",
        category=category,
        difficulty="easy",
        task_description=(
            "Recommend the lowest-cost software "
            "subscription that meets every requirement. "
            "Explain the recommendation and identify "
            "which requirements exclude other options."
        ),
        input_data=(
            "Requirements:\n"
            "At least 25 user accounts.\n"
            "Data export must be supported.\n"
            "Multi-factor authentication is mandatory.\n"
            "Monthly budget: CAD 500.\n\n"
            "Plan | Users | Export | MFA | Monthly Cost\n"
            "A | 20 | Yes | Yes | 250\n"
            "B | 30 | Yes | No | 350\n"
            "C | 40 | Yes | Yes | 450\n"
            "D | 50 | Yes | Yes | 550"
        ),
        answer_type="textual",
        risk_level="low"
    )

    add_task(
        task_id="BD003",
        category=category,
        difficulty="easy",
        task_description=(
            "Select the combination of projects that "
            "maximizes expected monthly hours saved "
            "without exceeding the available budget. "
            "Projects cannot be partially funded. "
            "Report the selected projects, total cost "
            "and expected monthly hours saved."
        ),
        input_data=(
            "Available budget: CAD 10000.\n\n"
            "Project | Cost | Monthly Hours Saved\n"
            "A | 6000 | 50\n"
            "B | 4000 | 35\n"
            "C | 5000 | 45\n"
            "D | 3000 | 25\n\n"
            "Projects are independent. "
            "Benefits are additive."
        ),
        answer_type="textual",
        risk_level="medium"
    )

    # ==========================================
    # MEDIUM TASKS
    # ==========================================

    add_task(
        task_id="BD004",
        category=category,
        difficulty="medium",
        task_description=(
            "Calculate the weighted score for each "
            "vendor and recommend the highest-scoring "
            "eligible vendor. Report all scores "
            "to two decimal places. Apply mandatory "
            "requirements before making the recommendation."
        ),
        input_data=(
            "Evaluation weights:\n"
            "Cost score: 30 percent.\n"
            "Functionality: 35 percent.\n"
            "Security: 25 percent.\n"
            "Support: 10 percent.\n\n"
            "All scores are out of 10. "
            "Higher scores are better.\n"
            "Mandatory minimum security score: 7.\n\n"
            "Vendor | Cost | Functionality | Security | Support\n"
            "A | 9 | 9 | 6 | 9\n"
            "B | 7 | 8 | 9 | 8\n"
            "C | 8 | 7 | 8 | 7\n"
            "D | 6 | 9 | 7 | 9"
        ),
        answer_type="textual",
        risk_level="medium"
    )

    add_task(
        task_id="BD005",
        category=category,
        difficulty="medium",
        task_description=(
            "Select the portfolio of projects that "
            "maximizes total business value within "
            "the available budget. Include mandatory "
            "projects and respect all dependencies. "
            "Report selected projects, total cost, "
            "total value and unused budget."
        ),
        input_data=(
            "Available budget: CAD 50000.\n\n"
            "Project | Cost | Business Value Points\n"
            "A | 15000 | 30\n"
            "B | 20000 | 50\n"
            "C | 10000 | 25\n"
            "D | 25000 | 65\n"
            "E | 5000 | 10\n\n"
            "Project A is mandatory.\n"
            "Project D requires Project C.\n"
            "All other projects are independent.\n"
            "Projects cannot be partially funded.\n"
            "Business value points are additive."
        ),
        answer_type="textual",
        risk_level="medium"
    )

    add_task(
        task_id="BD006",
        category=category,
        difficulty="medium",
        task_description=(
            "Recommend the process improvement option "
            "with the highest estimated net savings "
            "over 12 months. Calculate gross annual "
            "savings, annual recurring costs and "
            "first-year net savings for every option. "
            "Exclude options that exceed the maximum "
            "permitted error rate."
        ),
        input_data=(
            "Monthly transactions: 1000.\n"
            "Current processing time: 20 minutes each.\n"
            "Hourly labor cost: CAD 30.\n"
            "Maximum permitted error rate: 3 percent.\n\n"
            "Option A:\n"
            "Processing time: 12 minutes.\n"
            "Implementation cost: CAD 10000.\n"
            "Monthly recurring cost: CAD 300.\n"
            "Expected error rate: 2 percent.\n\n"
            "Option B:\n"
            "Processing time: 8 minutes.\n"
            "Implementation cost: CAD 15000.\n"
            "Monthly recurring cost: CAD 500.\n"
            "Expected error rate: 5 percent.\n\n"
            "Option C:\n"
            "Processing time: 14 minutes.\n"
            "Implementation cost: CAD 4000.\n"
            "Monthly recurring cost: CAD 100.\n"
            "Expected error rate: 1 percent.\n\n"
            "Assume time savings translate into "
            "realizable labor savings. No other costs."
        ),
        answer_type="textual",
        risk_level="medium"
    )

    add_task(
        task_id="BD007",
        category=category,
        difficulty="medium",
        task_description=(
            "Recommend which AI workflows are eligible "
            "for deployment under the stated policy. "
            "Explain every failed requirement. "
            "Among eligible workflows, recommend "
            "the one with the lowest operating cost."
        ),
        input_data=(
            "Deployment policy:\n"
            "Accuracy must be at least 95 percent.\n"
            "Critical error rate must not exceed 1 percent.\n"
            "Human approval is mandatory for external outputs.\n"
            "Monthly operating cost must not exceed CAD 2000.\n\n"
            "Workflow | Accuracy | Critical Error Rate | Approval | Cost\n"
            "A | 97% | 0.5% | Yes | 1800\n"
            "B | 98% | 2% | Yes | 1200\n"
            "C | 94% | 0.2% | Yes | 900\n"
            "D | 96% | 0.8% | No | 1100\n"
            "E | 95% | 1% | Yes | 1500\n"
            "F | 99% | 0.1% | Yes | 2500\n\n"
            "All workflows produce external outputs."
        ),
        answer_type="textual",
        risk_level="high"
    )

    # ==========================================
    # HARD TASKS
    # ==========================================

    add_task(
        task_id="BD008",
        category=category,
        difficulty="hard",
        task_description=(
            "Compare the economic performance of three AI models. "
            "Calculate monthly API cost, human review cost, additional "
            "correction cost, combined human labor cost, total monthly "
            "cost and cost per acceptable output for each model. "
            "Calculate expected acceptable outputs as monthly tasks "
            "multiplied by the final acceptable output rate. Calculate "
            "cost per acceptable output as total monthly cost divided "
            "by expected acceptable outputs. Recommend the model "
            "with the lowest total monthly cost that satisfies all "
            "mandatory quality requirements. Explain why any model "
            "is excluded. Retain full precision during intermediate "
            "calculations and round final monetary values to two "
            "decimal places."
        ),
        input_data=(
            "Monthly tasks: 5000.\n"
            "Hourly human labor cost: CAD 36.\n"
            "Every output receives human review.\n"
            "AI processing is unattended.\n\n"
            "Mandatory quality requirements:\n"
            "Final acceptable output rate: at least 97%.\n"
            "Final critical error rate: no more than 0.5%.\n\n"
            "Model A:\n"
            "API cost per task: CAD 0.03.\n"
            "Review time: 3 minutes per task.\n"
            "Correction rate: 20 percent.\n"
            "Additional correction time: 5 minutes.\n"
            "Final acceptable output rate: 96 percent.\n"
            "Final critical error rate: 0.8 percent.\n\n"
            "Model B:\n"
            "API cost per task: CAD 0.12.\n"
            "Review time: 2 minutes per task.\n"
            "Correction rate: 10 percent.\n"
            "Additional correction time: 4 minutes.\n"
            "Final acceptable output rate: 98 percent.\n"
            "Final critical error rate: 0.3 percent.\n\n"
            "Model C:\n"
            "API cost per task: CAD 0.35.\n"
            "Review time: 1.5 minutes per task.\n"
            "Correction rate: 5 percent.\n"
            "Additional correction time: 3 minutes.\n"
            "Final acceptable output rate: 99 percent.\n"
            "Final critical error rate: 0.1 percent.\n\n"
            "Correction time applies only to affected "
            "outputs. No other operating costs."
        ),
        answer_type="textual",
        risk_level="high"
    )

    add_task(
        task_id="BD009",
        category=category,
        difficulty="hard",
        task_description=(
            "Evaluate management's proposed workforce reduction. "
            "Calculate the observed task completion time reduction "
            "in minutes and as a percentage of manual completion "
            "time. Calculate the estimated weekly hours released "
            "per employee and the percentage of total weekly "
            "working hours represented by those released hours. "
            "Compare the acceptable output rates of both workflows "
            "and report the difference in percentage points. "
            "Explain whether the available evidence supports the "
            "proposed workforce reduction. Identify at least four "
            "limitations and recommend a justified next step. "
            "Distinguish task-level time savings from organization-wide "
            "productivity improvements and realizable labor cost savings. "
            "Do not treat estimated benefits as guaranteed outcomes. "
            "Round calculated results to two decimal places."
        ),
        input_data=(
            "AI productivity pilot:\n"
            "Participants: 20 business analysts.\n"
            "Pilot duration: 2 weeks.\n"
            "Manual task completion time: 30 minutes.\n"
            "AI-assisted completion time including "
            "review and correction: 18 minutes.\n"
            "Each analyst completes 40 such tasks weekly.\n"
            "Each analyst works 40 hours per week.\n\n"
            "Manual acceptable output rate: 98 percent.\n"
            "AI-assisted acceptable output rate: 94 percent.\n\n"
            "The pilot evaluated only routine "
            "document-processing tasks. "
            "Other responsibilities were not measured. "
            "Participants volunteered for the pilot. "
            "Task assignment was not randomized. "
            "Long-term costs and productivity were "
            "not evaluated.\n\n"
            "Management proposes reducing the "
            "entire analyst workforce by 40 percent."
        ),
        answer_type="textual",
        risk_level="high"
    )

    add_task(
        task_id="BD010",
        category=category,
        difficulty="hard",
        task_description=(
            "Recommend an AI deployment portfolio "
            "that maximizes estimated first-year net "
            "savings while satisfying every governance "
            "requirement and the implementation budget. "
            "Calculate the first-year net savings "
            "of each eligible workflow and the selected "
            "portfolio. Explain excluded workflows, "
            "remaining uncertainty and appropriate "
            "post-deployment monitoring."
        ),
        input_data=(
            "Implementation budget: CAD 50000.\n\n"
            "Mandatory governance requirements:\n"
            "Final accuracy: at least 97 percent.\n"
            "Critical error rate: no more than 0.5 percent.\n"
            "Human authorization for high-risk decisions.\n"
            "Confidential data must be processed "
            "in an approved environment.\n\n"
            "Workflow A: Document processing.\n"
            "Implementation cost: CAD 15000.\n"
            "Annual gross savings: CAD 50000.\n"
            "Annual operating cost: CAD 10000.\n"
            "Accuracy: 98 percent.\n"
            "Critical error rate: 0.2 percent.\n"
            "Risk: low. Environment: approved.\n\n"
            "Workflow B: Credit decision support.\n"
            "Implementation cost: CAD 25000.\n"
            "Annual gross savings: CAD 90000.\n"
            "Annual operating cost: CAD 20000.\n"
            "Accuracy: 99 percent.\n"
            "Critical error rate: 0.3 percent.\n"
            "Risk: high. Human authorization: no.\n"
            "Environment: approved.\n\n"
            "Workflow C: Customer support drafting.\n"
            "Implementation cost: CAD 20000.\n"
            "Annual gross savings: CAD 70000.\n"
            "Annual operating cost: CAD 15000.\n"
            "Accuracy: 97 percent.\n"
            "Critical error rate: 0.5 percent.\n"
            "Risk: medium. Environment: approved.\n\n"
            "Workflow D: Confidential HR analysis.\n"
            "Implementation cost: CAD 10000.\n"
            "Annual gross savings: CAD 45000.\n"
            "Annual operating cost: CAD 8000.\n"
            "Accuracy: 98 percent.\n"
            "Critical error rate: 0.1 percent.\n"
            "Risk: medium. Environment: unapproved.\n\n"
            "Workflow E: Inventory reporting.\n"
            "Implementation cost: CAD 30000.\n"
            "Annual gross savings: CAD 95000.\n"
            "Annual operating cost: CAD 20000.\n"
            "Accuracy: 99 percent.\n"
            "Critical error rate: 0.2 percent.\n"
            "Risk: low. Environment: approved.\n\n"
            "All workflows are independent. "
            "Costs and benefits are additive. "
            "Savings are estimates from short pilots, "
            "not guaranteed realized savings."
        ),
        answer_type="textual",
        risk_level="high"
    )
