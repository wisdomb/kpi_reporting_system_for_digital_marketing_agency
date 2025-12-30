# KPI Reporting System for Digital Marketing Agency

**Automated weekly client reporting that turns hours of manual work into minutes**

## The Problem

A digital marketing agency managing 20+ clients faced reporting bottlenecks:
- Tracking 300+ campaigns across multiple platforms
- Manual KPI calculations prone to human error
- Clients expected weekly performance updates
- Creating reports took 3-4 hours per week per account manager

**Business Impact:** Delayed client communication, billing errors, scaling limitations

## The Solution

Automated KPI reporting system that:
- ✅ Processes hundreds of campaigns in seconds
- ✅ Calculates 10+ critical metrics automatically (ROI, CTR, revenue)
- ✅ Generates professional Excel reports with charts
- ✅ Identifies top-performing campaigns instantly
- ✅ Ready to schedule for weekly automation

**Result:** 90% time savings, zero calculation errors, happier clients

---

## Architecture

```
┌──────────────────┐
│  Campaign Data   │
│   (CSV Export)   │
│  Google/FB/etc   │
└────────┬─────────┘
         │
         ▼
┌──────────────────┐
│  Python Script   │
│  ┌────────────┐  │
│  │   Clean    │  │
│  │  Validate  │  │
│  │ Calculate  │  │
│  └────────────┘  │
└────────┬─────────┘
         │
         ├──────────────┬──────────────┐
         ▼              ▼              ▼
  ┌─────────────┐ ┌──────────┐ ┌────────────┐
  │Excel Report │ │   CSV    │ │  Optional  │
  │  Multi-Tab  │ │ Summary  │ │   Charts   │
  └─────────────┘ └──────────┘ └────────────┘
```

---

## Features

### 1. **Smart Data Processing**
- Handles multiple CSV sources (Google Ads, Facebook, LinkedIn)
- Auto-detects and fixes common data issues
- Removes currency symbols and validates numeric fields
- Filters invalid rows (missing client IDs)

### 2. **Comprehensive KPI Calculations**

**Client-Level Metrics:**
- Total Revenue
- Total Spend
- ROI (Return on Investment)
- Average Revenue per Campaign
- Click-Through Rate (CTR)
- Total Impressions & Clicks

**Campaign Analysis:**
- Top 10 performing campaigns
- Platform comparison
- Monthly trends

### 3. **Professional Excel Reports**

**4 Sheets Included:**
1. **Executive Summary** - High-level metrics for quick review
2. **Client KPIs** - Detailed breakdown by client
3. **Top Campaigns** - Best performers for strategic decisions
4. **Raw Data** - Complete audit trail

**Formatting:**
- Color-coded headers (professional blue theme)
- Auto-sized columns for readability
- Frozen header rows
- Ready to share with clients

### 4. **Error Prevention**
- Handles division by zero gracefully
- Replaces infinity values
- Logs all data quality issues
- Validates before calculations

---

## Quick Start

### Prerequisites
```bash
pip install pandas openpyxl numpy
```

### Installation
```bash
git clone https://github.com/yourusername/kpi-reporting-system.git
cd kpi-reporting-system
pip install -r requirements.txt
```

### Generate Sample Data
```bash
python generate_campaign_data.py
```

### Run the Report
```python
from report.generate_report import KPIReportGenerator

# Basic usage
reporter = KPIReportGenerator()
reporter.run_report('campaign_data.csv')

# Multiple files
reporter.run_report(['google_ads.csv', 'facebook_ads.csv', 'linkedin_ads.csv'])
```

### Schedule Weekly Automation

**Linux/Mac (cron):**
```bash
# Every Monday at 9 AM
0 9 * * 1 /usr/bin/python3 /path/to/run_report.py
```

**Windows (Task Scheduler):**
Schedule `run_report.py` to execute weekly

---

## Project Structure

```
kpi-reporting-system/
│
├── report/
│   └── generate_report.py       # Main reporting script
│
├── reports/                     # Generated reports (auto-created)
│   ├── KPI_Report_20241230_093045.xlsx
│   └── KPI_Summary_20241230_093045.csv
│
├── generate_campaign_data.py    # Sample data generator
├── requirements.txt             # Dependencies
└── README.md                    # This file
```

---

## Sample Output

### Executive Summary
| Metric | Value |
|--------|-------|
| Total Revenue | $2,456,789.34 |
| Total Spend | $1,234,567.89 |
| Net Profit | $1,222,221.45 |
| Average ROI | 98.94% |
| Total Impressions | 45,234,567 |
| Total Clicks | 1,234,890 |
| Average CTR | 2.73% |
| Number of Clients | 20 |
| Total Campaigns | 300 |

### Client KPIs Sample
| Client ID | Total Revenue | Total Spend | ROI | Campaigns |
|-----------|---------------|-------------|-----|-----------|
| CLIENT_001 | $234,567.89 | $98,765.43 | 137.52% | 18 |
| CLIENT_002 | $189,234.56 | $87,654.32 | 115.87% | 15 |
| CLIENT_003 | $156,789.01 | $76,543.21 | 104.82% | 12 |

### Top Campaigns
| Campaign | Client | Revenue | Impressions | Clicks |
|----------|--------|---------|-------------|--------|
| Search - Google Ads | CLIENT_001 | $45,678.90 | 2,345,678 | 89,012 |
| Social - Facebook | CLIENT_005 | $38,901.23 | 1,234,567 | 56,789 |

---

## Input Data Format

Your CSV should include these columns (system handles variations):

```csv
campaign_id,client_id,campaign_name,impressions,clicks,spend,revenue
CMP_00001,CLIENT_001,Search Campaign,125000,3450,5234.56,12456.78
CMP_00002,CLIENT_001,Display Campaign,450000,2100,3456.78,8901.23
```

**Flexible Column Names:**
- `revenue` / `sales` / `income`
- `impressions` / `views`
- `spend` / `cost` / `budget`

---

## Customization

### Add New Metrics
```python
# In calculate_kpis() method
client_kpis['cpc'] = (
    client_kpis['total_spend'] / client_kpis['total_clicks']
).round(2)

client_kpis['conversion_rate'] = (
    client_kpis['conversions'] / client_kpis['total_clicks'] * 100
).round(2)
```

### Customize Report Layout
```python
# In generate_excel_report() method
exec_summary = pd.DataFrame({
    'Metric': ['Your Custom Metric', ...],
    'Value': [your_calculation, ...]
})
```

### Add Charts (Optional Enhancement)
```python
import matplotlib.pyplot as plt

# Create bar chart for top clients
top_clients = self.kpi_summary.head(10)
plt.bar(top_clients['client_id'], top_clients['total_revenue'])
plt.savefig('reports/top_clients_chart.png')
```

---

## Real-World Use Cases

### Scenario 1: Weekly Client Reports
**Before:** Account manager spends 3 hours compiling data  
**After:** Run script Monday morning, reports ready in 2 minutes

### Scenario 2: Month-End Billing
**Before:** Manual invoice creation with potential errors  
**After:** Accurate spend/revenue data exported instantly

### Scenario 3: Performance Reviews
**Before:** Scramble to find top campaigns during client calls  
**After:** Top performers always ready in "Top Campaigns" sheet

### Scenario 4: New Client Onboarding
**Before:** Custom reporting setup takes days  
**After:** Add client CSV to input, automatic inclusion

---

## Error Handling Examples

```
✓ Removed 12 rows without client_id
✓ Converted $1,234.56 to numeric 1234.56
✓ Handled division by zero in ROI calculation
✓ Replaced infinity values with 0
⚠ Warning: 3 campaigns have 0 impressions
```

---

## Technologies Used

| Technology | Purpose |
|------------|---------|
| **Python 3.8+** | Core language |
| **pandas** | Data manipulation |
| **openpyxl** | Excel generation & formatting |
| **numpy** | Numerical computations |

---

## Performance

- **300 campaigns:** < 5 seconds
- **1,000 campaigns:** < 15 seconds
- **5,000+ campaigns:** < 60 seconds

Memory efficient even with large datasets

---

## Testing

```bash
python generate_campaign_data.py  # Create test data
python -m pytest tests/           # Run unit tests
```

---

## Advanced Features (Future)

- [ ] **Dashboard:** Interactive Plotly/Dash visualizations
- [ ] **Email Integration:** Automatic report distribution
- [ ] **API Connectors:** Direct pulls from Google Ads, Facebook APIs
- [ ] **Anomaly Detection:** Alert on unusual spend/revenue patterns
- [ ] **Forecasting:** Predict next month's performance using historical data
- [ ] **Multi-Currency Support:** Handle international clients
- [ ] **PDF Reports:** Generate client-ready PDFs with company branding

---

## Integration Ideas

### Connect to Google Ads API
```python
from google.ads.googleads.client import GoogleAdsClient

# Fetch campaign data directly
client = GoogleAdsClient.load_from_storage()
# ... query campaigns
```

### Email Reports Automatically
```python
import smtplib
from email.mime.multipart import MIMEMultipart
from email.mime.base import MIMEBase

# Send Excel report via email
msg = MIMEMultipart()
# ... attach report and send
```

---

## Troubleshooting

**Issue:** `ModuleNotFoundError: No module named 'openpyxl'`  
**Solution:** `pip install openpyxl`

**Issue:** Excel file shows `#DIV/0!` errors  
**Solution:** Update to latest version, handles division by zero

**Issue:** Reports folder not created  
**Solution:** Script auto-creates, check write permissions

---

## License

MIT License

---

## Contributing

Pull requests welcome! Areas for contribution:
- Additional metrics (ROAS, LTV, etc.)
- Chart generation
- API integrations
- Dashboard front-end

---

## Contact

**Wisdom Banda**  
Email: wisdombanda79@gmail.com
LinkedIn: linkedin.com/in/banda98
Portfolio: github.com/wisdomb

---

**⭐ Star this repo if it saved you time!**

**📊 Built for marketing agencies who value data accuracy and efficiency**