import os
from pptx import Presentation
from pptx.util import Inches, Pt

def generate_ppt_report(df, sensitivity_df, ppt_path="report/Superstore_Report.pptx"):
    os.makedirs("report", exist_ok=True)
    prs = Presentation()

    # Slide 1 – Title
    slide = prs.slides.add_slide(prs.slide_layouts[0])
    title = slide.shapes.title
    subtitle = slide.placeholders[1]
    title.text = "Superstore Business Analysis"
    subtitle.text = "Auto-generated PowerPoint report"

    # Slide 2 – Summary
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    slide.shapes.title.text = "Summary Statistics"
    body = slide.placeholders[1].text_frame
    desc = df[["Sales", "Profit", "Discount"]].describe().round(2)
    body.text = str(desc)

    # Slide 3 – Profit by Category
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    slide.shapes.title.text = "Profit by Category"
    body = slide.placeholders[1].text_frame
    cat_profit = df.groupby("Category")["Profit"].sum().round(2)
    body.text = str(cat_profit)

    # Slide 4 – Top Loss Subcategories
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    slide.shapes.title.text = "Top Loss-Making Subcategories"
    body = slide.placeholders[1].text_frame
    loss_sub = df.groupby("Sub-Category")["Profit"].sum().sort_values().head(10).round(2)
    body.text = str(loss_sub)

    # Slide 5 – Charts
    slide = prs.slides.add_slide(prs.slide_layouts[5])  # title only
    slide.shapes.title.text = "Key Visualizations"
    left = Inches(0.5)
    top = Inches(1.5)
    img1 = "report/images/discount_vs_profit.png"
    img2 = "report/images/profit_by_discount_bin.png"
    if os.path.exists(img1):
        slide.shapes.add_picture(img1, left, top, width=Inches(4))
    if os.path.exists(img2):
        slide.shapes.add_picture(img2, left + Inches(4.2), top, width=Inches(4))

    # Slide 6 – Discount Sensitivity
    slide = prs.slides.add_slide(prs.slide_layouts[1])
    slide.shapes.title.text = "Discount Sensitivity Analysis"
    body = slide.placeholders[1].text_frame
    body.text = str(sensitivity_df.round(2))

    prs.save(ppt_path)
    return ppt_path
