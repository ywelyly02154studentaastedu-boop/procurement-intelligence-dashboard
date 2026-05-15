# 📦 Procurement Intelligence Dashboard - Quick Start Guide

## How to Run the Dashboard

```bash
streamlit run dashboard/app.py
```

This will open the dashboard in your default browser at `http://localhost:8501`

---

## Dashboard Overview

### **Professional Features Included:**

✅ **Executive Overview Tab (📊)**
- KPI Cards: Total Orders, Delay Risk %, On-Time %, Supplier Reliability
- Secondary KPIs: Processing Time, Shipping Distance, Inventory Level
- Delay Risk Distribution chart
- Delay Risk by Urgency Level (with business interpretation)
- Order Risk Level Distribution (pie chart)

✅ **Supplier Evaluation Tab (🏢)**
- Supplier performance table by reliability level
- Delay Risk chart by supplier reliability
- Supplier reliability score distribution
- Business insights on why supplier reliability matters

✅ **Order Risk Analysis Tab (⚠️)**
- Processing Time impact on delay risk (box plot)
- Shipping Distance impact on delay risk (box plot)
- Inventory Level impact on delay risk (box plot)
- Risk Factor Analysis by order risk level
- Business context for each factor

✅ **Machine Learning Tab (🤖)**
- Model Performance Comparison chart
- Model Comparison data table
- Classification Report metrics
- Metric explanations: Accuracy, Precision, Recall, F1-Score
- **Why Recall matters**: Emphasis on not missing delays
- Usage recommendations for deployment

✅ **Recommendations Tab (💡)**
- **5 Strategic Areas:**
  1. Supplier Management & Selection
  2. Inventory Planning & Optimization
  3. Processing Time Reduction
  4. Logistics & Shipping Optimization
  5. Urgent Order Prioritization
  6. Machine Learning-Driven Decision Support
- Actionable insights with business rationale
- Professional color-coded recommendations (info, success, warning)

---

## Dashboard Capabilities

### **Interactive Filters (Sidebar)**
- 🏭 Supplier Reliability Level (multi-select)
- ⚠️ Order Risk Level (multi-select)
- 📅 Delay Risk Status (All/Delayed/On-Time)
- 🚀 Order Urgency / Priority (multi-select, if available)
- Real-time order count display

### **Responsive Design**
- Professional 2-row KPI layout
- Wide page layout for better visualization
- Plotly interactive charts (hover for details)
- Mobile-friendly responsive design
- Clean dividers between sections

### **Data Quality**
- Gracefully handles missing columns
- Safe numeric calculations
- Robust error handling
- Clear "N/A" for unavailable metrics

### **Business Context**
- Business interpretation after each chart
- Why each metric matters for procurement decisions
- Actionable insights, not just raw data
- Professional language for portfolio presentation

---

## Data Connection

The dashboard connects to:
```
data/processed/cleaned_procurement_data.csv
```

Required columns:
- `delay_risk` - Target variable (0/1)
- `supplier_reliability_level` - Supplier classification
- `order_risk_level` - Order risk classification
- Additional: `warehouse_inventory_level`, `shipping_distance_km`, `processing_time_hours`, `order_priority`

---

## For Your Portfolio/Interview

**How to Explain This Dashboard:**

1. **What it does**: Decision-support system for procurement teams to reduce order fulfillment delays
2. **Who uses it**: Procurement, supply chain, and logistics managers
3. **Key insight**: Combines historical analysis with ML predictions to identify delay risk factors
4. **Impact**: Data-driven supplier selection, inventory planning, and process optimization
5. **Technology**: Python, Streamlit, Plotly, Pandas, scikit-learn

**Portfolio talking points:**
- Professional UI/UX design (not just basic charts)
- Business context and actionable insights
- Risk assessment and mitigation strategies
- Machine learning model interpretation
- Real-world supply chain use case

---

## Customization Tips

### **Add More Filters:**
Edit the sidebar section to add filters for:
- Product category / Order category
- Shipping method
- Weather conditions
- Date range (if order_date column exists)

### **Modify Recommendations:**
Update the Recommendations tab to reflect your specific business rules or improvements you've tested.

### **Enhance Visualizations:**
All charts use Plotly and can be customized:
- Change color schemes
- Add trend lines
- Create custom aggregations
- Export charts as images

---

## Troubleshooting

**Dashboard won't load?**
```bash
# Verify data file exists
ls data/processed/cleaned_procurement_data.csv

# Check Python environment
python --version

# Install missing packages
pip install streamlit plotly pandas
```

**Some metrics showing "N/A"?**
- This is normal if columns don't exist in your data
- The dashboard safely handles missing columns
- All core functionality works with available data

**Charts not updating after filter changes?**
- Streamlit caches by default
- Clear cache: Ctrl+Shift+R in browser
- Or restart the dashboard: Ctrl+C in terminal, then rerun

---

## Performance Notes

- Dashboard loads data once at startup
- All filtering is in-memory (fast for datasets < 1M rows)
- Visualizations render in < 1 second
- Suitable for notebooks and presentations

---

## Version History

**v1.0** (Current)
- Complete professional redesign
- Added KPI cards, improved tabs, business recommendations
- Enhanced explanations and business context
- Portfolio-ready presentation

---

**Ready to present?** 🚀
- Save dashboard URL for easy sharing
- Export screenshots for presentations
- Use filters to demonstrate interactivity
- Explain recommendations as strategic insights
