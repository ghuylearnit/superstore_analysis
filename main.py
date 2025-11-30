from src.load_data import load_superstore
from src.clean_data import clean_superstore
from src.analysis import (
    describe_data,
    profit_by_category,
    loss_subcategories
)
from src.sensitivity import sensitivity_table
from src.report_generator import generate_pdf_report

# Import đầy đủ từ visualization
from src.visualization import (
    plot_discount_vs_profit,
    plot_profit_by_discount_bins,
    export_discount_vs_profit,
    export_profit_by_discount_bins
)
from src.ppt_report import generate_ppt_report


print("🔄 Starting Superstore Analysis...")

# =========================
# 1. LOAD DATA
# =========================
df = load_superstore()
if df is None:
    exit()

# =========================
# 2. CLEAN DATA
# =========================
df = clean_superstore(df)

# =========================
# 3. ANALYSIS OUTPUT TO TERMINAL
# =========================
describe_data(df)
profit_by_category(df)
loss_subcategories(df)

# =========================
# 4. SHOW PLOTS (CHO MÀN HÌNH)
# =========================
plot_discount_vs_profit(df)
plot_profit_by_discount_bins(df)

# =========================
# 5. SENSITIVITY (TÍNH 1 LẦN)
# =========================
sens_table = sensitivity_table(df)

# =========================
# 6. EXPORT IMAGES CHO PDF
# =========================
export_discount_vs_profit(df)
export_profit_by_discount_bins(df)

# =========================
# 7. EXPORT PDF
# =========================
print("\n📄 Generating PDF report...")
output = generate_pdf_report(df, sens_table)
print(f"✅ PDF report created: {output}")

print("\n🎞 Generating PowerPoint report...")
ppt_output = generate_ppt_report(df, sens_table)
print(f"✅ PPT report created: {ppt_output}")


from src.ppt_report import generate_ppt_report

from src.optimization import optimize_discount_by_subcategory

opt_table = optimize_discount_by_subcategory(df)
print("\n📈 OPTIMIZED DISCOUNT BY SUB-CATEGORY (TOP 10):")
print(opt_table.head(10))

from src.forecasting import prepare_monthly_series, fit_arima

monthly = prepare_monthly_series(df)
model, forecast_sales = fit_arima(monthly["Sales"], periods=6)
print("\n🔮 6-month Sales Forecast:")
print(forecast_sales)
