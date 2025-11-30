import os
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_RIGHT, TA_LEFT
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Image,
    PageBreak,
    Table,
    TableStyle,
)
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont


# ============================================================
# 1. REGISTER ROBOTO FONT FOR UNICODE (VIETNAMESE SUPPORT)
# ============================================================

FONT_PATH = "fonts/Roboto-Regular.ttf"

if not os.path.exists(FONT_PATH):
    raise FileNotFoundError(
        f"⚠️ Font file not found: {FONT_PATH}\n"
        f"Please place Roboto-Regular.ttf inside the fonts/ folder."
    )

pdfmetrics.registerFont(TTFont("Roboto", FONT_PATH))


# ============================================================
# 2. HELPER: CONVERT DATAFRAME TO REPORTLAB TABLE
# ============================================================

def df_to_table(df):
    df = df.copy()
    df.reset_index(inplace=True)
    data = [df.columns.tolist()] + df.values.tolist()
    return data


# ============================================================
# 3. MAIN FUNCTION: GENERATE PDF REPORT
# ============================================================

def generate_pdf_report(df, sensitivity_df, export_path="report/Superstore_Report.pdf"):
    os.makedirs("report", exist_ok=True)

    # Create PDF doc
    doc = SimpleDocTemplate(
        export_path,
        pagesize=A4,
        rightMargin=36,
        leftMargin=36,
        topMargin=36,
        bottomMargin=36
    )

    styles = getSampleStyleSheet()

    # Apply Roboto font to all built-in styles
    for style_name in styles.byName:
        styles[style_name].fontName = "Roboto"

    # Custom styles
    title_style = ParagraphStyle(
        "TitleStyle",
        parent=styles["Title"],
        alignment=TA_CENTER,
        textColor=colors.HexColor("#1f4e79"),
        fontSize=22,
        leading=26,
        fontName="Roboto",
    )

    section_style = ParagraphStyle(
        "SectionStyle",
        parent=styles["Heading2"],
        textColor=colors.HexColor("#2f5597"),
        fontSize=16,
        leading=20,
        spaceBefore=12,
        fontName="Roboto",
    )

    body_style = ParagraphStyle(
        "BodyVN",
        parent=styles["BodyText"],
        fontSize=11,
        leading=15,
        fontName="Roboto",
        alignment=TA_LEFT
    )

    story = []

    # ============================================================
    # TITLE
    # ============================================================
    story.append(Paragraph("Superstore Business Analysis Report", title_style))
    story.append(Spacer(1, 12))
    story.append(Paragraph("Generated automatically using Python", styles["Italic"]))
    story.append(Spacer(1, 20))

    # ============================================================
    # I. SUMMARY STATISTICS
    # ============================================================
    story.append(Paragraph("I. Summary Statistics", section_style))

    desc = df[["Sales", "Profit", "Discount"]].describe().round(2)
    tbl = Table(df_to_table(desc))

    tbl.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#d9e1f2")),
        ("TEXTCOLOR", (0, 0), (-1, 0), colors.black),
        ("GRID", (0, 0), (-1, -1), 0.4, colors.grey),
        ("ALIGN", (1, 1), (-1, -1), "RIGHT"),
        ("FONTNAME", (0, 0), (-1, -1), "Roboto"),
    ]))

    story.append(tbl)
    story.append(Spacer(1, 16))

    # ============================================================
    # II. PROFIT BY CATEGORY
    # ============================================================
    story.append(Paragraph("II. Profit by Category", section_style))

    cat_profit = df.groupby("Category")["Profit"].sum().round(2).to_frame()
    tbl2 = Table(df_to_table(cat_profit))
    tbl2.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#fce4d6")),
        ("GRID", (0, 0), (-1, -1), 0.4, colors.grey),
        ("ALIGN", (1, 1), (-1, -1), "RIGHT"),
        ("FONTNAME", (0, 0), (-1, -1), "Roboto"),
    ]))

    story.append(tbl2)
    story.append(Spacer(1, 20))

    # ============================================================
    # III. TOP LOSS SUBCATEGORIES
    # ============================================================
    story.append(Paragraph("III. Top Loss-Making Sub-Categories", section_style))

    loss_df = (
        df.groupby("Sub-Category")["Profit"]
        .sum()
        .sort_values()
        .head(10)
        .round(2)
        .to_frame()
    )

    tbl3 = Table(df_to_table(loss_df))
    tbl3.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#f8cbad")),
        ("GRID", (0, 0), (-1, -1), 0.4, colors.grey),
        ("ALIGN", (1, 1), (-1, -1), "RIGHT"),
        ("FONTNAME", (0, 0), (-1, -1), "Roboto"),
    ]))

    story.append(tbl3)
    story.append(PageBreak())

    # ============================================================
    # IV. VISUALIZATIONS
    # ============================================================
    story.append(Paragraph("IV. Visualizations", section_style))

    img_paths = [
        "report/images/discount_vs_profit.png",
        "report/images/profit_by_discount_bin.png",
    ]

    for p in img_paths:
        if os.path.exists(p):
            story.append(Image(p, width=5.8 * inch, height=3.4 * inch))
            story.append(Spacer(1, 16))

    # ============================================================
    # V. DISCOUNT SENSITIVITY
    # ============================================================
    story.append(Paragraph("V. Discount Sensitivity Analysis", section_style))

    sens_tbl = Table(df_to_table(sensitivity_df.round(2)))
    sens_tbl.setStyle(TableStyle([
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#ddebf7")),
        ("GRID", (0, 0), (-1, -1), 0.4, colors.grey),
        ("ALIGN", (1, 1), (-1, -1), "RIGHT"),
        ("FONTNAME", (0, 0), (-1, -1), "Roboto"),
    ]))

    story.append(sens_tbl)
    story.append(Spacer(1, 20))

    # ============================================================
    # VI. CONCLUSION (TIẾNG VIỆT ĐẦY ĐỦ)
    # ============================================================
    story.append(Paragraph("VI. Conclusion & Recommendations", section_style))

    conclusion_text = """
    • Công nghệ và Văn phòng phẩm là hai nhóm mang lại lợi nhuận lớn nhất.<br/>
    • Tables và Bookcases là hai nhóm tạo ra khoản lỗ đáng kể → cần xem lại chính sách giá và chiết khấu.<br/>
    • Mô phỏng độ nhạy cho thấy việc giảm mức chiết khấu trung bình 5–10% giúp cải thiện lợi nhuận rất mạnh,<br/>
       trong khi tăng chiết khấu có thể làm giảm lợi nhuận gần như về 0.<br/>
    • Đề xuất: rà soát và điều chỉnh chính sách discount theo từng Sub-Category, ưu tiên giảm discount ở các nhóm đang lỗ.
    """

    story.append(Paragraph(conclusion_text, body_style))

    # ============================================================
    # Build PDF
    # ============================================================

    doc.build(story)
    return export_path
