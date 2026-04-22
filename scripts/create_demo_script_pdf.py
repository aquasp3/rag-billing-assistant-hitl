from __future__ import annotations

from pathlib import Path

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle


def build_demo_script_pdf(output_path: Path) -> None:
    output_path.parent.mkdir(parents=True, exist_ok=True)

    doc = SimpleDocTemplate(
        str(output_path),
        pagesize=landscape(A4),
        leftMargin=10 * mm,
        rightMargin=10 * mm,
        topMargin=10 * mm,
        bottomMargin=10 * mm,
        title="Capstone Demo Screen Recording Script",
        author="SaaS Billing and Refund Assistant",
    )

    styles = getSampleStyleSheet()
    title_style = styles["Title"]
    subtitle_style = styles["Heading2"]
    normal_style = styles["BodyText"]
    normal_style.fontSize = 9
    normal_style.leading = 11

    header_style = ParagraphStyle(
        name="HeaderStyle",
        parent=styles["BodyText"],
        fontSize=9,
        leading=11,
        textColor=colors.white,
    )

    flow = []
    flow.append(Paragraph("Screen Recording Script (Silent Demo)", title_style))
    flow.append(Paragraph("Project: SaaS Billing and Refund Assistant (RAG + LangGraph + HITL)", subtitle_style))
    flow.append(Spacer(1, 6))
    flow.append(
        Paragraph(
            "Execution model: terminal + CLI input only, no voice-over. Keep 2 to 3 second pauses after key outputs.",
            normal_style,
        )
    )
    flow.append(Spacer(1, 8))

    headers = [
        Paragraph("<b>Step</b>", header_style),
        Paragraph("<b>Time (seconds)</b>", header_style),
        Paragraph("<b>What to show on screen</b>", header_style),
        Paragraph("<b>Exact command or input to type (where to type)</b>", header_style),
        Paragraph("<b>Expected output behavior</b>", header_style),
        Paragraph("<b>Exact on-screen text overlay</b>", header_style),
    ]

    rows = [
        [
            "1. Setup",
            "12",
            "Terminal opened in project root. Show files.",
            "Type in terminal: ls",
            "Project folders and files are listed, confirming setup is ready.",
            "Local-first AI demo\n100% on-device and private",
        ],
        [
            "2. Start Program",
            "10",
            "Run app entry point and wait for input prompt.",
            "Type in terminal: python main.py",
            "CLI starts and shows input-ready prompt.",
            "Assistant started\nReady for user input",
        ],
        [
            "3. Billing Query (RAG)",
            "22",
            "Ask pricing question inside running CLI.",
            "Type inside CLI after program starts: How much for the Pro plan?",
            "Intent routes to billing path; retrieval-backed answer is shown.",
            "RAG path selected\nAnswer grounded in policy",
        ],
        [
            "4. Refund Query (HITL)",
            "25",
            "Ask refund request that requires manager approval.",
            "Type inside CLI: I want a refund for my $200 Enterprise plan",
            "Classifier marks refund; graph pauses at human checkpoint and shows approval prompt.",
            "Refund detected\nPaused for manager decision",
        ],
        [
            "5. Manager Approval",
            "12",
            "Approve at prompt and show resumed execution.",
            "Type inside CLI prompt: A",
            "Workflow resumes and prints final decision message.",
            "Human approved\nExecution resumed",
        ],
        [
            "6. Out-of-Scope Query",
            "16",
            "Ask non-billing question in the same CLI session.",
            "Type inside CLI: What is the weather today?",
            "Router sends OUT_OF_SCOPE; assistant returns safe billing-only response.",
            "Out-of-scope handled\nBilling-only assistant",
        ],
        [
            "7. Final Screen",
            "10",
            "Clear terminal and display summary lines.",
            "Type in terminal or CLI shell: cls\nThen type: echo Demo Complete - RAG + LangGraph + HITL\nThen type: echo Local Phi-3 + Chroma + HITL checkpoint",
            "Clean final frame with concise system summary for evaluators.",
            "Demo complete\nRAG + Routing + HITL validated",
        ],
    ]

    table_data = [headers]
    for row in rows:
        table_data.append([Paragraph(str(cell).replace("\n", "<br/>"), normal_style) for cell in row])

    table = Table(
        table_data,
        colWidths=[22 * mm, 20 * mm, 50 * mm, 95 * mm, 62 * mm, 42 * mm],
        repeatRows=1,
    )

    table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#1F4E78")),
                ("TEXTCOLOR", (0, 0), (-1, 0), colors.white),
                ("GRID", (0, 0), (-1, -1), 0.5, colors.grey),
                ("VALIGN", (0, 0), (-1, -1), "TOP"),
                ("LEFTPADDING", (0, 0), (-1, -1), 5),
                ("RIGHTPADDING", (0, 0), (-1, -1), 5),
                ("TOPPADDING", (0, 0), (-1, -1), 4),
                ("BOTTOMPADDING", (0, 0), (-1, -1), 4),
                ("ROWBACKGROUNDS", (0, 1), (-1, -1), [colors.whitesmoke, colors.lightgrey]),
            ]
        )
    )

    flow.append(table)
    flow.append(Spacer(1, 8))
    flow.append(
        Paragraph(
            "Tip: Keep each overlay visible for 3 seconds and avoid fast scrolling so evaluators can read outputs clearly.",
            normal_style,
        )
    )

    doc.build(flow)


def main() -> None:
    root = Path(__file__).resolve().parents[1]
    output = root / "Capstone_Demo_Screen_Recording_Script.pdf"
    build_demo_script_pdf(output)
    print(f"Created PDF at: {output}")


if __name__ == "__main__":
    main()
